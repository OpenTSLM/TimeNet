"""HEARTS tasks that ask whether VCTK speech is played forward or backward."""

import math
from pathlib import Path
from typing import Literal, cast

import numpy as np
import pyarrow as pa
from pydantic import TypeAdapter

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import Record, RegularAxis, Signal, TimeFDataset
from timenet.errors import TimeFFormatError
from timenet_connectors.datasets.yang_ai_lab.hearts_core.cases import Case, iter_cases
from timenet_connectors.datasets.yang_ai_lab.hearts_core.derived import derived_signal, parent_records
from timenet_connectors.datasets.yang_ai_lab.hearts_core.records import waveform_record
from timenet_connectors.datasets.yang_ai_lab.hearts_core.release import ANSWER_KEY, REPO, REVISION, Waveform
from timenet_connectors.datasets.yang_ai_lab.hearts_core.tasks import classification_task
from timenet_connectors.datasets.yang_ai_lab.hearts_vctk.release import PROMPTS, TARGET_RATE, TASKS, VOCABULARIES
from timenet_connectors.sources.huggingface_hub import hub_snapshot


_DIRECTION = TypeAdapter(Literal[0, 1])
# HEARTS omits the microphone. Every entry was verified against both original recordings at
# the pinned release; the lazy loader checks the selected waveform again during each build.
MICROPHONES = TypeAdapter(dict[int, Literal["mic1", "mic2"]]).validate_json(
    Path(__file__).with_name("microphones.json").read_text()
)


class HeartsVctkConnector(BaseConnector[list[Path]]):
    """Speech is resampled to 16 kHz for the HEARTS direction task."""

    async def download_async(self, cache_dir: Path) -> list[Path]:  # ruff: ignore[no-self-use]
        """The VCTK cases are downloaded from the fixed HEARTS revision.

        Returns:
            Paths to the downloaded release roots.
        """
        return [await hub_snapshot(REPO, REVISION, cache_dir, ("vctk/*/*.pkl",))]

    def compose(self, raw_refs: list[Path], context: BuildContext) -> TimeFDataset:
        """The benchmark microphone is selected for each case. Recordings are resampled and reversed as specified.

        Returns:
            The HEARTS VCTK task dataset with the direction labels.
        """
        root = raw_refs[0]
        selected = {case.id: _recording_key(case) for case in iter_cases(root, TASKS)}
        parents = parent_records(context, set(selected.values()))
        dataset = TimeFDataset(metadata=self.metadata())
        for case in iter_cases(root, TASKS):
            original = parents[selected[case.id]]
            direction = _DIRECTION.validate_python(case.payload[ANSWER_KEY])
            record = _derive_record(case, original, reverse=direction == 1)
            dataset.add_record(record=record)
            prompt = PROMPTS[case.directory].substitute(speaker=case.subject("speaker_id"))
            task = classification_task(
                case, (record,), prompt, VOCABULARIES[case.directory], label=case.definition.options[direction]
            )
            dataset.add_tasks(tasks=[task])
        return dataset


def _recording_key(case: Case) -> str:
    speaker = case.subject("speaker_id")
    recording = case.payload["recording_id"]
    # The speaker prefix is repeated in the released IDs, for example p225_p225_001.
    if not isinstance(recording, str) or not recording.startswith(f"{speaker}_{speaker}_"):
        raise TimeFFormatError(f"{case.id}: VCTK recording {recording!r} does not match speaker {speaker}")
    if case.index not in MICROPHONES:
        raise TimeFFormatError(f"{case.id}: missing VCTK microphone selection")
    utterance = recording.removeprefix(f"{speaker}_")
    return f"vctk-{utterance}_{MICROPHONES[case.index]}"


def _derive_record(case: Case, original: Record, *, reverse: bool) -> Record:
    """A transformed recording is stored with its source microphone identified in metadata.

    Returns:
        The speech record used by the benchmark.

    Raises:
        TimeFFormatError: If the source record has no audio.
    """
    if not original.signals:
        raise TimeFFormatError(f"{case.id}: original VCTK recording has no audio")
    waveform = cast("Waveform", case.definition.inputs[0])
    record = waveform_record(case, waveform, subject=case.subject("speaker_id"))
    record.sources[0].signals = (_audio(record.signals[0], original.signals[0], reverse=reverse),)
    record.metadata.update(
        {
            "parent_dataset": "cstr/vctk@1.0.0",
            "parent_record": original.metadata["source_record_id"],
            "recording_id": str(case.payload["recording_id"]),
        }
    )
    return record


def _audio(expected: Signal, original: Signal, *, reverse: bool) -> Signal:
    if not isinstance(original.time_axis, RegularAxis) or original.spec.value_shape:
        raise TimeFFormatError(f"{original.id}: VCTK microphone must contain regularly sampled mono audio")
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
    signal = derived_signal(
        expected, original, load, parent="cstr/vctk@1.0.0", atol=4 * float(np.finfo(np.float32).eps)
    )
    signal.metadata.update(resampler="soxr HQ", sample_rate=TARGET_RATE, reversed=reverse)
    return signal


CONNECTOR = HeartsVctkConnector
