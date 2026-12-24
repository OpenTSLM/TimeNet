"""HEARTS cases built from Coswara audio and participant metadata."""

from collections.abc import Mapping

import pyarrow as pa
from typing_extensions import override

from timenet.dataset import Record, RegularAxis, Signal, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts.corpus import HeartsCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.coswara.release import (
    AUDIO_QUALITY_DESCRIPTION,
    TASKS,
    CoswaraTaskDef,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.coswara.tasks import convert_case
from timenet_connectors.datasets.yang_ai_lab.hearts.derived import (
    ParentRecords,
    benchmark_signal_checked_against_original,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.records import waveform_record
from timenet_connectors.datasets.yang_ai_lab.hearts.release import Waveform


class CoswaraCorpus(HeartsCorpus[CoswaraTaskDef]):
    """Coswara audio and survey responses are selected for the HEARTS classification tasks.

    The selected audio is converted to mono. Symptoms listed in the cases are checked against
    the Coswara surveys.
    """

    parent_alias = ParentAlias("coswara")

    def __init__(self, tasks: Mapping[str, CoswaraTaskDef] = TASKS) -> None:
        super().__init__(tasks)

    @override
    def parent_record_ids_of_case(self, case: Case[CoswaraTaskDef]) -> tuple[str, ...]:
        """The participant record is requested, and the recording for cases with audio."""
        participant = _participant_record_id(case)
        if case.definition.waveform is None:
            return (participant,)
        return (participant, _recording_record_id(case))

    @override
    def add_case_to_dataset(self, dataset: TimeFDataset, case: Case[CoswaraTaskDef], parent: ParentRecords) -> None:
        """Coswara inputs are built with mono audio or symptom data, according to task type."""
        participant = parent.record_with_source_id(_participant_record_id(case))
        inputs: tuple[Record, ...] = ()
        if case.definition.waveform is not None:
            original = parent.record_with_source_id(_recording_record_id(case))
            record = _audio_record(case, case.definition.waveform, original, parent)
            dataset.add_record(record=record)
            inputs = (record,)
        task = convert_case(case, inputs, participant)
        task.metadata.update(
            {
                "parent_dataset": str(parent.release),
                "parent_participant": participant.metadata["source_record_id"],
            }
        )
        dataset.add_tasks(tasks=[task])


def _participant_record_id(case: Case[CoswaraTaskDef]) -> str:
    return f"coswara-{case.subject()}"


def _recording_record_id(case: Case[CoswaraTaskDef]) -> str:
    return f"{_participant_record_id(case)}-{case.payload['audio_type']}"


def _audio_record(case: Case[CoswaraTaskDef], waveform: Waveform, original: Record, parent: ParentRecords) -> Record:
    """A mono recording is built with its audio quality annotation.

    Returns:
        The audio record used by the benchmark.

    Raises:
        TimeNetConnectorError: If the source record has no audio.
    """
    if not original.signals:
        raise TimeNetConnectorError(f"{case.id}: original Coswara recording has no audio")
    record = waveform_record(case, waveform, subject=case.subject())
    record.annotate(
        Annotation(
            key="audio_quality",
            value=int(case.at(("data", "quality"))),
            description=AUDIO_QUALITY_DESCRIPTION,
        )
    )
    record.sources[0].signals = (_audio(record.signals[0], original.signals[0], parent),)
    record.metadata.update(parent.lineage_of_copy(original))
    return record


def _audio(expected: Signal, original: Signal, parent: ParentRecords) -> Signal:
    if (
        not isinstance(expected.time_axis, RegularAxis)
        or not isinstance(original.time_axis, RegularAxis)
        or expected.time_axis.period_us != original.time_axis.period_us
    ):
        raise TimeNetConnectorError(f"{expected.name}: HEARTS audio rate differs from the original Coswara recording")

    def load() -> pa.Array:
        values = original.to_numpy()
        return pa.array(values.mean(axis=1) if original.spec.value_shape else values)

    return benchmark_signal_checked_against_original(expected, original, load, parent=parent.release)
