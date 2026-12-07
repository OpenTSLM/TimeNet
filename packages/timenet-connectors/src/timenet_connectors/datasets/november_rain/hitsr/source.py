"""Source files, row schemas and task mappings for the pinned HiTSR release."""

import re
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, FiniteFloat

from timenet.dataset import OrdinalAxis, Record, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import AnswerTask, ClassificationTask, LabelSet, Split, TimeSeriesSpec
from timenet_connectors.sources.readers import DataRow


_SPEC = TimeSeriesSpec(spec_type="hitsr_series", name="HiTSR series", unit_value=None, dtype="float64")
_AXIS = OrdinalAxis()
_CHOICES = LabelSet(["A", "B", "C", "D"])
_MIN_CHOICES = 2
_OPTION_LABEL = re.compile(r"^([A-D])[.:][ \t]*", re.MULTILINE)
_Values = Annotated[list[FiniteFloat], Field(min_length=1)]
_Wrapped = Annotated[list[_Values], Field(min_length=1, max_length=1)]
_SUBSERIES_FORMAT = "Organize the result as a list and do not output any other text."
_SERIES_KEYS = ("timeseries", "timeseries_0", "timeseries_1", "timeseries_2", "timeseries_3")


class _Row(DataRow):
    model_config = ConfigDict(strict=True, extra="forbid")

    id: int
    image_instructions: str = Field(alias="2img_prompt")

    def record(self, filename: str, column: str, values: list[float]) -> Record:
        signal = Signal.from_values(values, spec=_SPEC, name=column, time_axis=_AXIS)
        return Record(
            sources=[Source(column, signals=[signal])],
            metadata={"file": filename, "id": self.id, "column": column},
        )

    def provenance(self, filename: str, level: int, *task_fields: str) -> dict:
        return {
            "file": filename,
            "level": level,
            **self.model_dump(by_alias=True, exclude_unset=True, exclude={*_SERIES_KEYS, *task_fields}),
        }


class _Comparison(BaseModel):
    # Preserve the additional sampling metadata published with each comparison.
    model_config = ConfigDict(strict=True, extra="allow")

    window_length: Annotated[int, Field(alias="T", gt=0)]
    winner_index: Annotated[int, Field(ge=0)]


class _NumericalReadout(_Row):
    """HiTSR L1: read values and indices from a series or compare them across series."""

    timeseries: _Wrapped | None = None
    timeseries_0: _Wrapped | None = None
    timeseries_1: _Wrapped | None = None
    timeseries_2: _Wrapped | None = None
    timeseries_3: _Wrapped | None = None
    c_meta: _Comparison | None = None
    prompt_1: str
    prompt_2: str
    answer_1: str
    answer_2: str

    def task(self, dataset: TimeFDataset, filename: str, split: Split) -> AnswerTask:
        columns = [key for key in _SERIES_KEYS if key in self.model_fields_set]
        if not columns or (columns != ["timeseries"] and columns != list(_SERIES_KEYS[1 : 1 + len(columns)])):
            raise TimeNetConnectorError(f"{filename} id {self.id}: expected timeseries or consecutive numbered series")
        inputs = []
        for key in columns:
            wrapped = getattr(self, key)
            if wrapped is None:
                raise TimeNetConnectorError(f"{filename} id {self.id}: null {key}")
            inputs.append(dataset.add_record(self.record(filename, key, wrapped[0])))
        prompt, answer = self.question_and_answer()
        metadata = self.provenance(filename, 1, "prompt_1", "answer_1")
        if prompt != self.prompt_1:
            metadata["prompt_1"] = self.prompt_1
        if answer != self.answer_1:
            metadata["answer_1"] = self.answer_1
        return AnswerTask(
            inputs=inputs,
            prompt=prompt,
            targets=answer,
            split=split,
            metadata=metadata,
        )

    def question_and_answer(self) -> tuple[str, str]:
        prompt = self.prompt_1
        answer = self.answer_1
        if self.c_meta is not None:
            prompt = "Compare the series only up to the end of the shortest series.\n" + prompt
            answer += f" The index is {self.c_meta.winner_index}."
        if prompt.endswith(_SUBSERIES_FORMAT):
            # The published answer names the series and range before the list.
            prompt = (
                prompt.removesuffix(_SUBSERIES_FORMAT)
                + "Name the series and index range, then list the values in order."
            )
        if prompt.startswith("Find the maximum and minimum values"):
            # The test split stores the exact tagged target in the alternate field.
            answer = self.answer_1 if self.answer_1.startswith("<max>") else self.answer_2
            prompt += "\nIf both extrema first occur at the same index, report a tie."
            if self.timeseries is not None:
                values = self.timeseries[0]
                if all(value == values[0] for value in values):
                    tags, _, _ = answer.rpartition("\n")
                    answer = tags + "\nBoth extrema first occur at index 0."
        if prompt.startswith("Identify the numerical values of the starting and ending points") and self.timeseries:
            first, last = self.timeseries[0][0], self.timeseries[0][-1]
            if first != last and round(first, 3) == round(last, 3):
                relation = "higher" if first > last else "lower"
                answer = (
                    f"The starting value is {first} at index 0. The ending value is {last} at the final index. "
                    f"The starting value is {relation} than the ending value."
                )
        return prompt, answer


class _MultipleChoice(_Row):
    truth: Literal["A", "B", "C", "D"]
    truth_1: str
    option: str


class _PatternReasoning(_MultipleChoice):
    """HiTSR L2: choose the description that matches a local or global pattern or a numerical feature."""

    timeseries: _Wrapped
    prompt_1: str
    prompt_2: str
    prompt_3: str
    answer_1: str
    answer_2: str

    def available_options(self, filename: str) -> dict[str, str]:
        parts = _OPTION_LABEL.split(self.option.removeprefix("Options:").strip())
        if parts[0] or tuple(parts[1::2]) != _CHOICES.names:
            raise TimeNetConnectorError(f"{filename} id {self.id}: expected four labeled HiTSR options")
        choices = {label: text.strip() for label, text in zip(parts[1::2], parts[2::2], strict=True)}
        # Keep the published answer letter when another letter repeats its description.
        return {
            label: text
            for label, text in choices.items()
            if text and (label == self.truth or text != choices[self.truth])
        }

    def task(self, dataset: TimeFDataset, filename: str, split: Split) -> ClassificationTask:
        options = self.available_options(filename)
        if len(options) < _MIN_CHOICES:
            raise TimeNetConnectorError(f"{filename} id {self.id}: fewer than two usable choices")
        if self.truth not in options:
            raise TimeNetConnectorError(f"{filename} id {self.id}: keyed option {self.truth} is blank")
        metadata = self.provenance(filename, 2, "truth", "option")
        prompt = self.prompt_3 + "\n" + self.option
        labels = _CHOICES
        if len(options) != len(_CHOICES.names):
            metadata["option"] = self.option
            prompt = "Choose the description that best matches the time series. Reply with its letter.\nOptions:\n"
            prompt += "\n".join(f"{label}. {text}" for label, text in options.items())
            labels = LabelSet(options.keys())
        record = dataset.add_record(self.record(filename, "timeseries", self.timeseries[0]))
        return ClassificationTask(
            inputs=[record],
            prompt=prompt,
            label_set=labels,
            targets=self.truth,
            split=split,
            metadata=metadata,
        )


class _ScenarioReasoning(_MultipleChoice):
    """HiTSR L3: choose the real-world scenario that fits the series and retain the published rationale."""

    timeseries: _Values
    prompt: str
    answer: str
    source: str

    def task(self, dataset: TimeFDataset, filename: str, split: Split) -> ClassificationTask:
        question, separator, _ = self.prompt.partition("After analyzing each option, you MUST exactly follow")
        if separator:
            question += (
                "Explain how the pattern, numerical values, and scenario support your choice. "
                "On the last line, give the chosen letter (A, B, C, or D) by itself.\n\nOptions: \n"
            )
        rationale = self.answer
        metadata = self.provenance(filename, 3, "truth", "option", "answer")
        answer_tag = f"<answer>{self.truth}</answer>"
        if rationale.rstrip().endswith(answer_tag):
            metadata["answer"] = self.answer
            rationale = rationale.rstrip().removesuffix(answer_tag).rstrip()
        record = dataset.add_record(self.record(filename, "timeseries", self.timeseries))
        return ClassificationTask(
            inputs=[record],
            prompt=question + self.option,
            label_set=_CHOICES,
            targets=self.truth,
            rationale=rationale,
            split=split,
            metadata=metadata,
        )


SOURCE_FILES = {
    name: name
    for name in (
        "Train/l1_train.json",
        "Train/l2_train.json",
        "Train/l3_train.json",
        "Test/l1_test_minmax.json",
        "Test/l1_test_multiseries.json",
        "Test/l1_test_startend.json",
        "Test/l1_test_subseries.json",
        "Test/l2_test_global.json",
        "Test/l2_test_local.json",
        "Test/l2_test_numerical.json",
        "Test/l3_test.json",
    )
}
ROW_TYPES_BY_LEVEL: dict[str, type[_NumericalReadout] | type[_PatternReasoning] | type[_ScenarioReasoning]] = {
    "l1": _NumericalReadout,
    "l2": _PatternReasoning,
    "l3": _ScenarioReasoning,
}
