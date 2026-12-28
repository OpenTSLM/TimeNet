"""The task made from VCTK speech: whether a recording is played forward or backward."""

from timenet.errors import TimeNetConnectorError
from timenet.types import ClassificationTask
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts.corpus import HeartsCorpus, OriginalDataset, named_label_set
from timenet_connectors.datasets.yang_ai_lab.hearts.records import audio_record


# The benchmark reads the waveforms at 16 kHz. The release does not state the rate.
_RATE_HZ = 16_000

_DIRECTION = named_label_set("direction", "forward", "reversed")

# VCTK recorded each utterance with two microphones, and the release does not say which recording it used. Resampled
# to 16 kHz, the second recording has the same samples as these cases. The first one has the samples of the others.
_CASES_FROM_MIC2 = frozenset(
    {1, 4, 5, 6, 9, 12, 13, 15, 16, 17, 25, 27, 30, 31, 34, 35, 37, 39, 40, 41, 42, 45, 47, 49}
)


def _detect_direction(case: Case, original: OriginalDataset) -> ClassificationTask:
    """Asks whether the speech is reversed. The question names the speaker and the accent of the speaker."""
    speaker = case.subject("speaker_id")
    source_id = _source_id(case, speaker)
    record = audio_record(case, ("waveform",), rate_hz=_RATE_HZ, subject=speaker)
    record.metadata.update(original.lineage(source_id), recording_id=case.payload["recording_id"])
    return ClassificationTask(
        targets=(("forward", "reversed")[case.answer],),
        label_set=_DIRECTION,
        **case.task_fields(record, speaker=speaker, accent=_accent(original, source_id)),
    )


def _accent(original: OriginalDataset, source_id: str) -> str:
    """Reads the accent of the speaker, which only the original dataset gives.

    Returns:
        The accent, such as ``English``.

    Raises:
        TimeNetConnectorError: If the original recording has no accent.
    """
    match original.metadata_of(source_id):
        case {"speaker": {"accent": str(accent)}} if accent:
            return accent
    raise TimeNetConnectorError(f"{original.release}: record {source_id!r} gives no accent for the speaker")


def _source_id(case: Case, speaker: str) -> str:
    """Names the original recording of a case.

    Returns:
        The source ID of the recording in the original dataset.

    Raises:
        TimeNetConnectorError: If the recording belongs to another speaker.
    """
    # The release repeats the speaker in the recording ID, for example p225_p225_001.
    recording = case.payload["recording_id"]
    if not recording.startswith(f"{speaker}_{speaker}_"):
        raise TimeNetConnectorError(f"{case.id}: recording {recording!r} does not belong to speaker {speaker}")
    microphone = "mic2" if case.index in _CASES_FROM_MIC2 else "mic1"
    return f"vctk-{recording.removeprefix(f'{speaker}_')}_{microphone}"


VCTK = HeartsCorpus(ParentAlias("vctk"), {"vctk/waveform_temporal_direction_detection": _detect_direction})
