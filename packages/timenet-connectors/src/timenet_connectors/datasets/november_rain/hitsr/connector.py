"""Read the three HiTSR levels from the authors' numerical JSON release.

The difficulty levels describe questions. Each row supplies its own complete signals,
including unequal-length series in comparisons. No external signal lookup is needed.
"""

from collections.abc import Iterator, Mapping
from pathlib import Path
from typing import Annotated, Literal

from pydantic import ConfigDict, Field, FiniteFloat, JsonValue

from timenet.dataset import OrdinalAxis, Record, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import AnswerTask, ClassificationTask, LabelSet, Split, Task, TimeSeriesSpec
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.sources.readers import DataRow, JsonArrayDataReader


_SPEC = TimeSeriesSpec(spec_type="hitsr_series", name="HiTSR series", unit_value=None, dtype="float64")
_AXIS = OrdinalAxis()
_CHOICES = LabelSet(["A", "B", "C", "D"])
_Values = Annotated[list[FiniteFloat], Field(min_length=1)]
_Wrapped = Annotated[list[_Values], Field(min_length=1, max_length=1)]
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


class _LevelOne(_Row):
    timeseries: _Wrapped | None = None
    timeseries_0: _Wrapped | None = None
    timeseries_1: _Wrapped | None = None
    timeseries_2: _Wrapped | None = None
    timeseries_3: _Wrapped | None = None
    c_meta: dict[str, JsonValue] | None = None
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
        return AnswerTask(
            inputs=inputs,
            prompt=self.prompt_1,
            targets=self.answer_1,
            split=split,
            metadata=self.provenance(filename, 1, "prompt_1", "answer_1"),
        )


class _MultipleChoice(_Row):
    truth: Literal["A", "B", "C", "D"]
    truth_1: str
    option: str


class _LevelTwo(_MultipleChoice):
    timeseries: _Wrapped
    prompt_1: str
    prompt_2: str
    prompt_3: str
    answer_1: str
    answer_2: str

    def task(self, dataset: TimeFDataset, filename: str, split: Split) -> ClassificationTask:
        record = dataset.add_record(self.record(filename, "timeseries", self.timeseries[0]))
        return ClassificationTask(
            inputs=[record],
            prompt=self.prompt_3 + "\n" + self.option,
            label_set=_CHOICES,
            targets=self.truth,
            split=split,
            metadata=self.provenance(filename, 2, "truth", "option"),
        )


class _LevelThree(_MultipleChoice):
    timeseries: _Values
    prompt: str
    answer: str
    source: str

    def task(self, dataset: TimeFDataset, filename: str, split: Split) -> ClassificationTask:
        record = dataset.add_record(self.record(filename, "timeseries", self.timeseries))
        return ClassificationTask(
            inputs=[record],
            prompt=self.prompt + self.option,
            label_set=_CHOICES,
            targets=self.truth,
            rationale=self.answer,
            split=split,
            metadata=self.provenance(filename, 3, "truth", "option", "answer"),
        )


_FILES = (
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
_ROW_TYPES: dict[str, type[_LevelOne] | type[_LevelTwo] | type[_LevelThree]] = {
    "l1": _LevelOne,
    "l2": _LevelTwo,
    "l3": _LevelThree,
}


class HiTSRConnector(
    BaseHuggingFaceConnector,
    hf_repo="November-Rain/HiTSR",
    source_revision="566be99bf403051df326eeb883d4e3888cbe508b",
    source_files={name: name for name in _FILES},
):
    """Build one numerical-input task per row of the pinned HiTSR release."""

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Read the released train and test files in order.

        Returns:
            The dataset with original sample values, question variants and split membership.

        Raises:
            TimeNetConnectorError: If the supplied file set differs from the pinned release.
        """
        if files.keys() != self.SOURCE_FILES.keys():
            raise TimeNetConnectorError(
                f"HiTSR source file mismatch: {sorted(files.keys() ^ self.SOURCE_FILES.keys())}"
            )
        dataset = TimeFDataset(metadata=self.metadata())

        def tasks() -> Iterator[Task]:
            for filename in self.SOURCE_FILES:
                partition, name = filename.split("/")
                row_type = _ROW_TYPES[name.split("_")[0]]
                split = Split.from_name(partition.lower())
                for row in JsonArrayDataReader(files[filename], row_type).iter_rows():
                    yield row.task(dataset, filename, split)

        dataset.add_tasks(tasks())
        return dataset


CONNECTOR = HiTSRConnector
