"""The published rows of TemporalBench, validated and grouped into windows.

The labeled file holds one row per window and tier (T1 to T4). A window is one stretch of one source series. Its four
rows share the series, so :func:`read_windows` groups them by ``sample_id``.
"""

from collections.abc import Iterable
from dataclasses import dataclass
import math
from pathlib import Path
from typing import Annotated, Any, Literal, Self, cast

from pydantic import AfterValidator, BaseModel, ConfigDict, model_validator

from timenet.errors import TimeNetConnectorError
from timenet_connectors.sources.readers import DataRow, JsonlDataReader


Tier = Literal["T1", "T2", "T3", "T4"]
SourceDataset = Literal["PSML", "causal_chambers", "freshretailnet"]
TIERS: tuple[Tier, ...] = ("T1", "T2", "T3", "T4")


def _nan_as_missing(values: list[float | None]) -> list[float | None]:
    """Return the values with each NaN replaced by ``None``.

    The release writes a missing timestep as NaN in some series and as null in others. The authors' prompts say to
    treat NaN as missing, and TimeF marks a missing timestep with a null.
    """
    return [None if value is not None and math.isnan(value) else value for value in values]


SeriesValues = Annotated[list[float | None], AfterValidator(_nan_as_missing)]
"""One published series. ``None`` is a missing timestep."""


class HorizonQuestion(DataRow):
    """A T2 or T4 multiple-choice question about the forecast horizon."""

    question: str
    options: list[str]
    label: str
    stats: dict[str, Any]


class HistoryQuestion(DataRow):
    """A T3 multiple-choice question about the history. Each source names its fields a little differently."""

    name: str
    question: str
    label_space: list[str]
    label: str
    task_id: str | None = None
    sub_id: str | None = None
    family: str | None = None
    task_code: str | None = None
    capabilities: list[str] | None = None
    evidence: dict[str, Any] | None = None
    stats: dict[str, Any] | None = None
    meta: dict[str, Any] | None = None

    @model_validator(mode="after")
    def _require_question_id(self) -> Self:
        if self.task_id is None and self.sub_id is None:
            raise ValueError(f"T3 question {self.name!r} has neither a task_id nor a sub_id")
        return self

    @property
    def question_key(self) -> str:
        """The authors' id of the question, such as ``S4:D``."""
        return cast(str, self.task_id or self.sub_id)


class SourceRow(DataRow):
    """One published row: one tier of one window."""

    id: str
    tier: Tier
    sample_id: str
    source_dataset: SourceDataset
    source_sample_id: str
    meta: dict[str, Any]
    prompt: str
    task: str | None = None
    input: dict[str, Any] | None = None
    labels: dict[str, str] | None = None
    ground_truth: dict[str, SeriesValues] | None = None
    mcq: dict[str, HorizonQuestion] | None = None
    pack: list[HistoryQuestion] | None = None
    # The release keeps these fields from the authors' generator. They are empty in every labeled row.
    evidence: None = None
    per_family: None = None
    per_class: None = None
    ok: None = None
    failure: None = None
    skip_reasons: None = None


class TableInput(BaseModel):
    """The structured input of a PSML or FreshRetailNet T2 or T4 row: one array per channel."""

    model_config = ConfigDict(extra="forbid")

    history: dict[str, SeriesValues]
    future_covariates: dict[str, SeriesValues]


class ChamberHistory(BaseModel):
    """The history of a Causal Chambers window: the target, the covariates, and their timestamps."""

    model_config = ConfigDict(extra="forbid")

    timestamps: list[str]
    target: SeriesValues
    covariates: dict[str, SeriesValues]


class ChamberFuture(BaseModel):
    """The future covariates of a Causal Chambers window and their timestamps."""

    model_config = ConfigDict(extra="forbid")

    timestamps: list[str]
    covariates: dict[str, SeriesValues]


class ChamberInput(BaseModel):
    """The structured input of a Causal Chambers T2 or T4 row."""

    model_config = ConfigDict(extra="forbid")

    history: ChamberHistory
    future_covariates: ChamberFuture


@dataclass(frozen=True)
class Window:
    """The four rows of one window, by tier."""

    sample_id: str
    source_dataset: SourceDataset
    rows: dict[Tier, SourceRow]


def read_windows(path: Path) -> list[Window]:
    """Read the labeled file and group its rows into windows, in the order of their first row.

    Args:
        path: The downloaded ``task_merged_dev_with_labels_tiers.jsonl``.

    Returns:
        One window per ``sample_id``.
    """
    return _group_rows_into_windows(JsonlDataReader(path, SourceRow).iter_rows())


def _group_rows_into_windows(rows: Iterable[SourceRow]) -> list[Window]:
    """Group rows by ``sample_id`` and check that each window has one row per tier from one source.

    Returns:
        One window per ``sample_id``, in the order of its first row.

    Raises:
        TimeNetConnectorError: If a window repeats or lacks a tier, mixes sources, or its rows disagree on ``meta``.
    """
    grouped: dict[str, list[SourceRow]] = {}
    for row in rows:
        grouped.setdefault(row.sample_id, []).append(row)
    windows = []
    for sample_id, window_rows in grouped.items():
        tiers = sorted(row.tier for row in window_rows)
        if tiers != list(TIERS):
            raise TimeNetConnectorError(f"window {sample_id}: expected one row for each of {TIERS}, found {tiers}")
        sources = {row.source_dataset for row in window_rows}
        if len(sources) != 1:
            raise TimeNetConnectorError(f"window {sample_id}: rows come from several sources {sorted(sources)}")
        if any(row.meta != window_rows[0].meta for row in window_rows):
            raise TimeNetConnectorError(f"window {sample_id}: the rows of its tiers disagree on meta")
        windows.append(
            Window(sample_id=sample_id, source_dataset=sources.pop(), rows={row.tier: row for row in window_rows})
        )
    return windows
