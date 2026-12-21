"""The TemporalBench connector: questions and forecasts about real time series, from the HuggingFace Hub.

The source repository is ``Melady/TemporalBench``. The connector pins one commit and reads the labeled file
``task_merged_dev_with_labels_tiers.jsonl``, the authors' primary benchmark set. It holds 144 windows from three
sources (PSML, Causal Chambers and FreshRetailNet) and one row per window and tier:

- T1 asks about the history: trend, volatility, seasonality and outliers.
- T2 forecasts the main series from the history and the future covariates, and asks how the horizon differs.
- T3 asks about the history in the context of its domain.
- T4 is T2 with an event that the prompt describes.

The authors ask all questions of a row in one prompt. Here each question is one
:class:`~timenet.types.ClassificationTask`, and each T2 and T4 row also gives one
:class:`~timenet.types.ForecastingTask`. All tasks belong to the test split. A task's metadata names its tier, its
source and its kind (``mcq`` or ``forecast``).

A task selects the context that its prompt gives as ``input_annotations``: the background and definitions (dataset
annotations), the event or the forecasting context (annotations of the future covariates), the field meanings
(``description`` annotations of the Signals), a ``description`` of the main series' history Signal, and a
``description`` of each input Record that says whether it is the history or the future covariates. Each task also
keeps its prompt, with the data replaced by ``<input data>``, as its ``source_prompt`` annotation.
"""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import (
    Annotation,
    ClassificationTask,
    ForecastingTask,
    LabelSet,
    Split,
    SupportsAnnotate,
    TimeInterval,
    read_value,
)
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.datasets.melady.temporalbench.prompts import (
    PromptContext,
    SplitPrompt,
    read_context,
    read_t1_instructions,
    read_t1_questions,
    split_prompt,
)
from timenet_connectors.datasets.melady.temporalbench.records import WindowRecords, add_window_records
from timenet_connectors.datasets.melady.temporalbench.rows import TIERS, SourceRow, Tier, Window, read_windows
from timenet_connectors.datasets.melady.temporalbench.series import (
    MAIN_SERIES,
    check_data_blocks,
    read_window_series,
    shown_history_channels,
)


_FIELD_MEANINGS_WITHOUT_DATA = {("freshretailnet", "stock_flag"), ("causal_chambers", "timestamps")}
"""Field meanings that name no stored series. FreshRetailNet's ``stock_flag`` is null in every window, and Causal
Chambers' timestamps are the Signals' time offsets. The connector drops these meanings."""

_MAIN_SERIES_DESCRIPTION = "The main series."
"""Marks the history Signal of the series that the authors' prompts call the main series."""

_HISTORY_DESCRIPTION = "The history."
"""Describes the history Record, and the Causal Chambers median-filtered target, which its T3 prompt shows in the
history."""

_FUTURE_COVARIATES_DESCRIPTION = "The future covariates for the next {n_horizon} steps."
"""Describes the future covariates Record in the authors' words, with the horizon length. A renderer shows no time for
an ordinal FreshRetailNet Signal, so this tells a model that the Record follows the history."""


class TemporalBenchConnector(
    BaseHuggingFaceConnector,
    hf_repo="Melady/TemporalBench",
    source_revision="933abb30da02117480c78bf70e9a30d6c05ab93e",
    source_files={"labeled": "task_merged_dev_with_labels_tiers.jsonl"},
):
    """Build TemporalBench from the pinned labeled file of its Hugging Face release."""

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Build the Records of each window and the tasks of its four rows.

        Args:
            files: The downloaded labeled file.

        Returns:
            The populated :class:`~timenet.dataset.TimeFDataset`.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        for window in read_windows(files["labeled"]):
            _add_window(dataset, window)
        return dataset


def _add_window(dataset: TimeFDataset, window: Window) -> None:
    """Check a window's series against its prompts, then add its Records and the tasks of its rows."""
    prompts = {tier: split_prompt(row) for tier, row in window.rows.items()}
    series = read_window_series(window, prompts)
    check_data_blocks(window, prompts, series)
    records = add_window_records(dataset, window, series)
    main_series = _attach_once(
        records.history_signal(MAIN_SERIES[window.source_dataset]), "description", _MAIN_SERIES_DESCRIPTION
    )
    for tier in TIERS:
        row, prompt = window.rows[tier], prompts[tier]
        inputs = _input_records_of_tier(records, tier)
        task_inputs = _TaskInputs(
            inputs=inputs,
            scope=_scope_of(records, window, tier),
            input_annotations=[
                *_describe_input_records(inputs, records),
                main_series,
                *_attach_prompt_context(dataset, read_context(prompt), inputs, records, window),
            ],
        )
        _add_row_tasks(dataset, row, prompt, task_inputs, records)


def _input_records_of_tier(records: WindowRecords, tier: Tier) -> tuple[Record, ...]:
    """Return the Records that the prompt of a tier shows."""
    if tier in {"T2", "T4"}:
        return (records.history, records.future_covariates)
    if tier == "T3" and records.median_filter is not None:
        return (records.history, records.median_filter)
    return (records.history,)


def _scope_of(records: WindowRecords, window: Window, tier: Tier) -> TimeInterval | None:
    """Return a scope that limits the history to the channels that the prompt of a tier shows.

    Returns:
        The scope over the whole history window, or ``None`` when the prompt shows every channel.
    """
    channels = shown_history_channels(window.source_dataset, tier)
    if channels is None:
        return None
    signals = tuple(records.history_signal(channel) for channel in channels)
    # Only PSML and Causal Chambers prompts show part of the history, and their Signals sit on a timeline.
    spans = [span for signal in signals if (span := signal.span_us) is not None]
    return TimeInterval(
        start_us=min(span[0] for span in spans), end_us=max(span[1] for span in spans), time_series=signals
    )


def _attach_once(owner: SupportsAnnotate, key: str, text: str) -> Annotation:
    """Return the owner's occurrence of this text under this key, attaching it on first use.

    Returns:
        The occurrence, shared by every task that selects it.
    """
    for occurrence in owner.annotations:
        if occurrence.key == key and read_value(occurrence.value) == text:
            return occurrence
    return owner.annotate(Annotation(key, value=text))


def _describe_input_records(inputs: Sequence[Record], records: WindowRecords) -> list[Annotation]:
    """Attach a ``description`` to each input Record that says whether it is the history or the future covariates.

    Returns:
        The occurrences, in input order.
    """
    (future_main,) = records.future.walk_signals()
    n_horizon = future_main.n_values
    return [
        _attach_once(
            record,
            "description",
            _FUTURE_COVARIATES_DESCRIPTION.format(n_horizon=n_horizon)
            if record is records.future_covariates
            else _HISTORY_DESCRIPTION,
        )
        for record in inputs
    ]


def _attach_prompt_context(
    dataset: TimeFDataset, context: PromptContext, inputs: Sequence[Record], records: WindowRecords, window: Window
) -> list[Annotation]:
    """Attach the context of a prompt to its owners and return the occurrences that its tasks select.

    Returns:
        The occurrences of the background, definitions, event and field meanings that the prompt gives.

    Raises:
        TimeNetConnectorError: If a field meaning names a field that no input Signal holds.
    """
    selected = [
        _attach_once(dataset, key, text)
        for key, text in (("background", context.background), ("definitions", context.definitions))
        if text is not None
    ]
    selected += [
        _attach_once(records.future_covariates, key, text)
        for key, text in (("event", context.event), ("forecasting_context", context.forecasting_context))
        if text is not None
    ]
    for field_key, meaning in context.field_meanings.items():
        if (window.source_dataset, field_key) in _FIELD_MEANINGS_WITHOUT_DATA:
            continue
        signals = [signal for record in inputs for signal in record.walk_signals() if signal.name == field_key]
        if not signals:
            raise TimeNetConnectorError(f"window {window.sample_id}: no input Signal holds the field {field_key!r}")
        selected += [_attach_once(signal, "description", meaning) for signal in signals]
    return selected


@dataclass(frozen=True)
class _TaskInputs:
    """What every task of a row gets as input."""

    inputs: tuple[Record, ...]
    scope: TimeInterval | None
    input_annotations: list[Annotation]


def _add_row_tasks(
    dataset: TimeFDataset, row: SourceRow, prompt: SplitPrompt, task_inputs: _TaskInputs, records: WindowRecords
) -> None:
    """Add one classification task per question of a row, and its forecasting task for T2 and T4."""
    source_prompt = Annotation("source_prompt", value=prompt.text)
    row_metadata = {
        "tier": row.tier,
        "source_dataset": row.source_dataset,
        "sample_id": row.sample_id,
        "source_row_id": row.id,
        **({"source_task": row.task} if row.task is not None else {}),
    }
    history_length = records.history_signal(MAIN_SERIES[row.source_dataset]).n_values
    for question in _questions_of(row, prompt, history_length):
        dataset.add_task(
            ClassificationTask(
                prompt=question.prompt,
                label_set=LabelSet(question.options, ordered=True),
                targets=question.label,
                inputs=task_inputs.inputs,
                scope=task_inputs.scope,
                split=Split.TEST,
                input_annotations=task_inputs.input_annotations,
                annotations=[source_prompt],
                metadata={**row_metadata, "kind": "mcq", **question.metadata},
            )
        )
    if row.tier in {"T2", "T4"}:
        dataset.add_task(
            ForecastingTask(
                targets=records.future,
                inputs=task_inputs.inputs,
                scope=task_inputs.scope,
                split=Split.TEST,
                input_annotations=task_inputs.input_annotations,
                annotations=[source_prompt],
                metadata={**row_metadata, "kind": "forecast"},
            )
        )


@dataclass(frozen=True)
class _Question:
    """One multiple-choice question of a row."""

    prompt: str
    options: Sequence[str]
    label: str
    metadata: Mapping[str, Any]


def _questions_of(row: SourceRow, prompt: SplitPrompt, history_length: int) -> list[_Question]:
    """Return the multiple-choice questions of a row, in the authors' order.

    A T1 question gets the instructions of its prompt's task section before its name. The other tiers' questions are
    the authors' question texts.

    Returns:
        The questions.

    Raises:
        TimeNetConnectorError: If the row lacks the field that holds its questions, or a T1 prompt and its labels
            name different questions.
    """
    if row.tier == "T1":
        if row.labels is None:
            raise TimeNetConnectorError(f"row {row.id}: a T1 row without labels")
        questions = read_t1_questions(prompt)
        if sorted(question.label_key for question in questions) != sorted(row.labels):
            raise TimeNetConnectorError(f"row {row.id}: the prompt's questions and the labels differ")
        instructions = read_t1_instructions(prompt, history_length)
        return [
            _Question(
                f"{instructions}\n\n{question.name}",
                question.options,
                row.labels[question.label_key],
                {"question_key": question.label_key},
            )
            for question in questions
        ]
    if row.tier == "T3":
        if row.pack is None:
            raise TimeNetConnectorError(f"row {row.id}: a T3 row without its questions")
        return [
            _Question(
                item.question,
                item.label_space,
                item.label,
                {
                    "question_key": item.question_key,
                    "question_name": item.name,
                    **{
                        key: value
                        for key, value in (
                            ("family", item.family),
                            ("task_code", item.task_code),
                            ("capabilities", item.capabilities),
                        )
                        if value is not None
                    },
                },
            )
            for item in row.pack
        ]
    if row.mcq is None:
        raise TimeNetConnectorError(f"row {row.id}: a {row.tier} row without its questions")
    return [_Question(item.question, item.options, item.label, {"question_key": key}) for key, item in row.mcq.items()]


CONNECTOR = TemporalBenchConnector
