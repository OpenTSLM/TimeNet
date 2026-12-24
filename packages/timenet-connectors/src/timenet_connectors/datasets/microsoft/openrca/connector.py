"""Connector for the OpenRCA questions, built on the recordings of ``microsoft/openrca-telemetry``."""

from collections.abc import Mapping
from dataclasses import dataclass, field
import hashlib
import json
from pathlib import Path
from typing import ClassVar, TypeAlias
from zipfile import BadZipFile

from timenet.connectors.context import BuildContext
from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError, TimeNetDownloadError
from timenet.types import Annotation, AnswerTask, Split
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.datasets.microsoft.openrca.questions import CANDIDATES, IncidentWindow, Question, questions
from timenet_connectors.datasets.microsoft.openrca_telemetry import Deployment, RecordingDay


_DIGESTS: dict[str, str] = json.loads(Path(__file__).with_name("checksums.json").read_text())
_WindowAnnotations: TypeAlias = dict[IncidentWindow, Annotation]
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


@dataclass
class _Recording:
    record: Record
    context: tuple[Annotation, ...]
    windows: _WindowAnnotations = field(default_factory=dict)

    def annotation_for(self, window: IncidentWindow) -> Annotation:
        if window not in self.windows:
            span = window.relative_to(self.record)
            self.windows[window] = self.record.annotate(Annotation("incident_window", span=span))
        return self.windows[window]

    def task(self, query: Question) -> AnswerTask:
        return AnswerTask(
            inputs=(self.record,),
            input_annotations=(*self.context, self.annotation_for(query.window)),
            prompt=query.prompt,
            targets=query.target,
            split=Split.TEST,
            metadata=query.metadata.to_metadata(),
        )


def _recordings(dataset: TimeFDataset, context: BuildContext, deployment: list[str]) -> dict[RecordingDay, _Recording]:
    parent = context.parents[ParentAlias("telemetry")]
    imported = dataset.import_from(parent, records=parent.record_ids())
    days: dict[RecordingDay, _Recording] = {}
    for record in imported.records.values():
        key = RecordingDay.from_record(record)
        if key in days:
            raise TimeNetConnectorError(f"Duplicate recording for {key}")
        vocab = CANDIDATES.for_deployment(key.system)
        facts = [
            Annotation("deployment", value=key.system.value),
            Annotation("timezone", value=key.timezone),
            Annotation("system_notes", value=list(vocab.notes)),
            Annotation("components", value=list(vocab.components)),
            Annotation("reasons", value=list(vocab.reasons)),
        ]
        if key.system == Deployment.TELECOM:
            facts.append(Annotation("topology", value=deployment))
        days[key] = _Recording(record, record.add_annotations(facts))
    return days


class OpenRCAConnector(
    BaseHuggingFaceConnector,
    hf_repo="tracer-cloud/opensre",
    source_revision="07714872ea2cec77c13f9dec17a688e9df9621d1",
    source_files={member: member for member in _DIGESTS},
):
    """Builds one answer task per OpenRCA question and links it to its daily recording."""

    DIGESTS: ClassVar[Mapping[str, str]] = _DIGESTS

    def compose(self, files: Mapping[str, Path], context: BuildContext) -> TimeFDataset:
        """Imports the daily recordings and adds each question to the one for its deployment and date.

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
        for system in Deployment:
            for query in questions(files[f"{system}/query.csv"], files[f"{system}/record.csv"], system):
                key = query.day
                if key not in days:
                    raise TimeNetConnectorError(f"Missing telemetry for {key} at row {query.metadata.source_row}")
                dataset.add_task(days[key].task(query))
        unused = [day for day, recording in days.items() if not recording.windows]
        if unused:
            raise TimeNetConnectorError(f"No OpenRCA questions for {unused}")
        return dataset


CONNECTOR = OpenRCAConnector
