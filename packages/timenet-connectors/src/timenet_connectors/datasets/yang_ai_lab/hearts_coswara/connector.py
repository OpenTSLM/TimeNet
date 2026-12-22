"""HEARTS cases built from Coswara audio and participant metadata."""

from pathlib import Path
from typing import cast

import pyarrow as pa

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import Record, RegularAxis, Signal, TimeFDataset
from timenet.errors import TimeFFormatError
from timenet.types import Annotation
from timenet_connectors.datasets.yang_ai_lab.hearts_core.cases import Case, iter_cases
from timenet_connectors.datasets.yang_ai_lab.hearts_core.derived import derived_signal, parent_records
from timenet_connectors.datasets.yang_ai_lab.hearts_core.records import waveform_record
from timenet_connectors.datasets.yang_ai_lab.hearts_core.release import REPO, REVISION, Waveform
from timenet_connectors.datasets.yang_ai_lab.hearts_coswara.release import (
    AUDIO_QUALITY_DESCRIPTION,
    TASKS,
)
from timenet_connectors.datasets.yang_ai_lab.hearts_coswara.tasks import convert_case
from timenet_connectors.sources.huggingface_hub import hub_snapshot


class HeartsCoswaraConnector(BaseConnector[list[Path]]):
    """Coswara audio and survey responses are selected for the HEARTS classification tasks."""

    async def download_async(self, cache_dir: Path) -> list[Path]:  # ruff: ignore[no-self-use]
        """The Coswara cases are downloaded from the fixed HEARTS revision.

        Returns:
            Paths to the downloaded release roots.
        """
        return [await hub_snapshot(REPO, REVISION, cache_dir, ("coswara/*/*.pkl",))]

    def compose(self, raw_refs: list[Path], context: BuildContext) -> TimeFDataset:
        """Coswara inputs are built with mono audio or symptom data, according to task type.

        Returns:
            The HEARTS Coswara task dataset with references to its sources.
        """
        root = raw_refs[0]
        requested = set()
        for case in iter_cases(root, TASKS):
            participant = f"coswara-{case.subject()}"
            requested.add(participant)
            if case.definition.inputs:
                requested.add(f"{participant}-{case.payload['audio_type']}")
        parents = parent_records(context, requested)
        dataset = TimeFDataset(metadata=self.metadata())
        for case in iter_cases(root, TASKS):
            participant = parents[f"coswara-{case.subject()}"]
            inputs = ()
            if case.definition.inputs:
                original = parents[f"{participant.metadata['source_record_id']}-{case.payload['audio_type']}"]
                record = _audio_record(case, original)
                dataset.add_record(record=record)
                inputs = (record,)
            task = convert_case(case, inputs, participant)
            task.metadata.update(
                {
                    "parent_dataset": "iiscleap/coswara@1.0.0",
                    "parent_participant": participant.metadata["source_record_id"],
                }
            )
            dataset.add_tasks(tasks=[task])
        return dataset


def _audio_record(case: Case, original: Record) -> Record:
    """A mono recording is built with its audio quality annotation.

    Returns:
        The audio record used by the benchmark.

    Raises:
        TimeFFormatError: If the source record has no audio.
    """
    if not original.signals:
        raise TimeFFormatError(f"{case.id}: original Coswara recording has no audio")
    waveform = cast("Waveform", case.definition.inputs[0])
    record = waveform_record(case, waveform, subject=case.subject())
    record.annotate(
        Annotation(
            key="audio_quality",
            value=int(case.at(("data", "quality"))),
            description=AUDIO_QUALITY_DESCRIPTION,
        )
    )
    record.sources[0].signals = (_audio(record.signals[0], original.signals[0]),)
    record.metadata.update(
        {"parent_dataset": "iiscleap/coswara@1.0.0", "parent_record": original.metadata["source_record_id"]}
    )
    return record


def _audio(expected: Signal, original: Signal) -> Signal:
    if (
        not isinstance(expected.time_axis, RegularAxis)
        or not isinstance(original.time_axis, RegularAxis)
        or expected.time_axis.period_us != original.time_axis.period_us
    ):
        raise TimeFFormatError(f"{expected.name}: HEARTS audio rate differs from the original Coswara recording")

    def load() -> pa.Array:
        values = original.to_numpy()
        return pa.array(values.mean(axis=1) if original.spec.value_shape else values)

    return derived_signal(expected, original, load, parent="iiscleap/coswara@1.0.0")


CONNECTOR = HeartsCoswaraConnector
