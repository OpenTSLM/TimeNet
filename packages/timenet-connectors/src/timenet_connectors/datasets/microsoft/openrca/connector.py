"""The OpenRCA questions are attached to recordings from the pinned telemetry parent."""

from collections.abc import Mapping
from dataclasses import dataclass, field
import hashlib
import json
from pathlib import Path
from typing import ClassVar
from zipfile import BadZipFile

from pydantic import TypeAdapter
import yaml

from timenet.connectors.context import BuildContext
from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError, TimeNetDownloadError
from timenet.types import US_PER_S, Annotation, AnswerTask, Split, TimeInterval
from timenet.types.clock import unix_us
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.datasets.microsoft.openrca.questions import Candidates, Question, questions


_DIGESTS: dict[str, str] = json.loads(Path(__file__).with_name("checksums.json").read_text())
_CANDIDATES = TypeAdapter(dict[str, Candidates]).validate_python(
    yaml.safe_load(Path(__file__).with_name("candidates.yaml").read_text())
)
_SYSTEMS = ("Bank", "Market/cloudbed-1", "Market/cloudbed-2", "Telecom")
_WORKBOOK = "AppTelecomDeploymentList.xlsx"


def _deployment(path: Path) -> list[str]:
    try:
        import openpyxl  # ruff: ignore[import-outside-top-level] - this dependency is installed with the connector
    except ImportError as exc:
        raise TimeNetConnectorError("OpenRCA requires openpyxl to read the Telecom deployment map") from exc
    try:
        book = openpyxl.load_workbook(path, data_only=True)
    except (OSError, BadZipFile) as exc:
        raise TimeNetConnectorError(f"Cannot read {path}: {exc}") from exc
    try:
        if "Sheet1" not in book.sheetnames:
            raise TimeNetConnectorError(f"{path}: missing deployment sheet Sheet1")
        sheet = book["Sheet1"]
        # One Excel value is shared by every cell in a merged range.
        cells = {
            (row, col): sheet.cell(span.min_row, span.min_col).value
            for span in sheet.merged_cells.ranges
            for row, col in span.cells
        }
        if tuple(c.value for c in sheet[1][:5]) != ("Type", "Number", "Host", "Name", "From (containers)"):
            raise TimeNetConnectorError(f"{path}: unexpected deployment columns")
        result = ["Type | Number | Host | Name | From (containers)"]
        for row in range(2, sheet.max_row + 1):
            values = [cells.get((row, col), sheet.cell(row, col).value) for col in range(1, 6)]
            if any(value is not None for value in values):
                result.append(" | ".join("" if value is None else str(value) for value in values).rstrip())
        if len(result) == 1:
            raise TimeNetConnectorError(f"{path}: empty deployment map")
        return result
    finally:
        book.close()


@dataclass(frozen=True)
class _Day:
    system: str
    date: str


@dataclass
class _Recording:
    record: Record
    context: tuple[Annotation, ...]
    windows: dict[int, Annotation] = field(default_factory=dict)

    def task(self, system: str, query: Question) -> AnswerTask:
        if query.start not in self.windows:
            stamp = self.record.start_time.timestamp
            span = self.record.time_span
            if stamp is None or span is None:
                raise TimeNetConnectorError(f"{system} row {query.row}: missing recording clock")
            start = query.start * US_PER_S - unix_us(stamp)
            # Times are rounded down to seconds and the end second is included by the official sampler.
            end = min(start + 1801 * US_PER_S, span.end_us)
            if start < span.start_us or end - start < 1800 * US_PER_S:
                raise TimeNetConnectorError(f"{system} row {query.row}: incident outside the recording")
            self.windows[query.start] = self.record.annotate(
                Annotation("incident_window", span=TimeInterval.micros(start, end))
            )
        return AnswerTask(
            inputs=(self.record,),
            input_annotations=(*self.context, self.windows[query.start]),
            prompt=query.prompt,
            targets=query.target,
            split=Split.TEST,
            metadata={
                "system": system,
                "source_row": query.row,
                "upstream_task_index": query.task_index,
                "requested_fields": list(query.fields),
                **({"time_tolerance_seconds": 60} if query.asks_time else {}),
            },
        )


def _recordings(dataset: TimeFDataset, context: BuildContext, deployment: list[str]) -> dict[_Day, _Recording]:
    parent = context.parents[ParentAlias("telemetry")]
    imported = dataset.import_from(parent, records=parent.record_ids())
    days: dict[_Day, _Recording] = {}
    for record in imported.records.values():
        system = record.metadata.get("system")
        date = record.metadata.get("date")
        if not isinstance(system, str) or system not in _SYSTEMS or not isinstance(date, str):
            raise TimeNetConnectorError(f"Unknown OpenRCA recording {record.id}: {record.metadata}")
        key = _Day(system, date)
        if key in days:
            raise TimeNetConnectorError(f"Duplicate recording for {key}")
        vocab = _CANDIDATES[system.split("/")[0]]
        facts = [
            Annotation("deployment", value=system),
            Annotation("timezone", value="Asia/Shanghai"),
            Annotation("components", value=list(vocab.components)),
            Annotation("reasons", value=list(vocab.reasons)),
        ]
        if system == "Telecom":
            facts.append(Annotation("topology", value=deployment))
        days[key] = _Recording(record, record.add_annotations(facts))
    return days


class OpenRCAConnector(
    BaseHuggingFaceConnector,
    hf_repo="tracer-cloud/opensre",
    source_revision="07714872ea2cec77c13f9dec17a688e9df9621d1",
    source_files={member: member for member in _DIGESTS},
):
    """Daily telemetry is imported once and questions are kept in source order."""

    DIGESTS: ClassVar[Mapping[str, str]] = _DIGESTS

    def compose(self, files: Mapping[str, Path], context: BuildContext) -> TimeFDataset:
        """The original test questions are joined by deployment and local calendar date.

        Returns:
            The benchmark with shared daily recordings.

        Raises:
            TimeNetConnectorError: If a question or recording cannot be matched.
            TimeNetDownloadError: If a source file does not match the pinned release.
        """
        for member, digest in self.DIGESTS.items():
            try:
                with files[member].open("rb") as stream:
                    actual = hashlib.file_digest(stream, "sha256").hexdigest()
            except (KeyError, OSError) as exc:
                raise TimeNetDownloadError(f"Cannot read OpenRCA file {member}: {exc}") from exc
            if actual != digest:
                raise TimeNetDownloadError(f"{member}: checksum mismatch")
        dataset = TimeFDataset(metadata=self.metadata())
        days = _recordings(dataset, context, _deployment(files[_WORKBOOK]))
        for system in _SYSTEMS:
            vocab = _CANDIDATES[system.split("/")[0]]
            for query in questions(files[f"{system}/query.csv"], files[f"{system}/record.csv"], vocab):
                key = _Day(system, query.day)
                if key not in days:
                    raise TimeNetConnectorError(f"Missing telemetry for {key} at row {query.row}")
                dataset.add_task(days[key].task(system, query))
        unused = [day for day, recording in days.items() if not recording.windows]
        if unused:
            raise TimeNetConnectorError(f"No OpenRCA questions for {unused}")
        return dataset


CONNECTOR = OpenRCAConnector
