"""HEARTS tasks that ask whether VCTK speech is played forward or backward."""

from collections.abc import Mapping
import math
from pathlib import Path
from typing import Literal

import numpy as np
import pyarrow as pa
from pydantic import TypeAdapter
from typing_extensions import override

from timenet.dataset import Record, RegularAxis, Signal, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts.corpus import HeartsCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.derived import (
    ParentRecords,
    benchmark_signal_checked_against_original,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.records import waveform_record
from timenet_connectors.datasets.yang_ai_lab.hearts.release import ANSWER_KEY, AudioTaskDef
from timenet_connectors.datasets.yang_ai_lab.hearts.tasks import classification_task
from timenet_connectors.datasets.yang_ai_lab.hearts.vctk.release import PROMPTS, TARGET_RATE, TASKS, VOCABULARIES


_DIRECTION = TypeAdapter(Literal[0, 1])
# HEARTS omits the microphone. Every entry was verified against both original recordings at
# the pinned release; the lazy loader checks the selected waveform again during each build.
MICROPHONES = TypeAdapter(dict[int, Literal["mic1", "mic2"]]).validate_json(
    Path(__file__).with_name("microphones.json").read_text()
)


class VctkCorpus(HeartsCorpus[AudioTaskDef]):
    """Speech is resampled to 16 kHz for the HEARTS direction task.

    Recordings are selected by microphone and reversed for selected cases. The resulting
    waveforms are checked against the published waveforms within float32 rounding tolerance.
    """

    parent_alias = ParentAlias("vctk")

    def __init__(self, tasks: Mapping[str, AudioTaskDef] = TASKS) -> None:
        super().__init__(tasks)

    @override
    def parent_record_ids_of_case(self, case: Case[AudioTaskDef]) -> tuple[str]:
        """The recording of the benchmark microphone is requested."""
        return (_recording_key(case),)

    @override
    def add_case_to_dataset(self, dataset: TimeFDataset, case: Case[AudioTaskDef], parent: ParentRecords) -> None:
        """The benchmark microphone is selected. The recording is resampled and reversed as specified."""
        original = parent.record_with_source_id(_recording_key(case))
        direction = _DIRECTION.validate_python(case.payload[ANSWER_KEY])
        record = _derive_record(case, original, parent, reverse=direction == 1)
        dataset.add_record(record=record)
        prompt = PROMPTS[case.directory].substitute(speaker=case.subject("speaker_id"), accent=_accent(case, original))
        task = classification_task(
            case, (record,), prompt, VOCABULARIES[case.directory], label=case.definition.options[direction]
        )
        dataset.add_tasks(tasks=[task])


def _accent(case: Case[AudioTaskDef], original: Record) -> str:
    """The accent of the speaker is read from the original recording.

    Returns:
        The accent as given in the speaker table of VCTK.

    Raises:
        TimeNetConnectorError: If the original recording gives no accent.
    """
    speaker = original.metadata.get("speaker")
    accent = speaker.get("accent") if isinstance(speaker, Mapping) else None
    if not isinstance(accent, str) or not accent.strip():
        raise TimeNetConnectorError(f"{case.id}: the original VCTK recording gives no accent for the speaker")
    return accent


def _recording_key(case: Case[AudioTaskDef]) -> str:
    speaker = case.subject("speaker_id")
    recording = case.payload["recording_id"]
    # The speaker prefix is repeated in the released IDs, for example p225_p225_001.
    if not isinstance(recording, str) or not recording.startswith(f"{speaker}_{speaker}_"):
        raise TimeNetConnectorError(f"{case.id}: VCTK recording {recording!r} does not match speaker {speaker}")
    if case.index not in MICROPHONES:
        raise TimeNetConnectorError(f"{case.id}: missing VCTK microphone selection")
    utterance = recording.removeprefix(f"{speaker}_")
    return f"vctk-{utterance}_{MICROPHONES[case.index]}"


def _derive_record(case: Case[AudioTaskDef], original: Record, parent: ParentRecords, *, reverse: bool) -> Record:
    """A transformed recording is stored with its source microphone identified in metadata.

    Returns:
        The speech record used by the benchmark.

    Raises:
        TimeNetConnectorError: If the source record has no audio.
    """
    if not original.signals:
        raise TimeNetConnectorError(f"{case.id}: original VCTK recording has no audio")
    record = waveform_record(case, case.definition.waveform, subject=case.subject("speaker_id"))
    record.sources[0].signals = (_audio(record.signals[0], original.signals[0], parent, reverse=reverse),)
    record.metadata.update({**parent.lineage_of_copy(original), "recording_id": str(case.payload["recording_id"])})
    return record


def _audio(expected: Signal, original: Signal, parent: ParentRecords, *, reverse: bool) -> Signal:
    if not isinstance(original.time_axis, RegularAxis) or original.spec.value_shape:
        raise TimeNetConnectorError(f"{original.id}: VCTK microphone must contain regularly sampled mono audio")
    source_rate = float(1_000_000 / original.time_axis.period_us)

    def load() -> pa.Array:
        import soxr  # ruff: ignore[import-outside-top-level] - connector dependency  # ty: ignore[unresolved-import] - connector dependency

        values = original.to_numpy()
        length = math.ceil(len(values) * TARGET_RATE / source_rate)
        resampled = soxr.resample(values, source_rate, TARGET_RATE, quality="HQ")
        # Match librosa's ceil-length convention used by the released benchmark.
        resampled = np.pad(resampled[:length], (0, max(0, length - len(resampled))))
        return pa.array(resampled[::-1] if reverse else resampled, type=pa.float32())

    # Float32 resampler implementations can differ by a few units of machine precision.
    signal = benchmark_signal_checked_against_original(
        expected, original, load, parent=parent.release, atol=4 * float(np.finfo(np.float32).eps)
    )
    signal.metadata.update(resampler="soxr HQ", sample_rate=TARGET_RATE, reversed=reverse)
    return signal
