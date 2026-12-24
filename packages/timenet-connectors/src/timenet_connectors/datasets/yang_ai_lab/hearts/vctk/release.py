"""Task definitions and prompt templates for HEARTS VCTK."""

from pathlib import Path

from timenet.types import ClassificationTask
from timenet_connectors.datasets.yang_ai_lab.hearts.release import AudioTaskDef, Waveform, load_prompts, vocabularies


# The reference harness reads these waveforms at 16 kHz.
TARGET_RATE = 16_000
_VCTK = Waveform(("waveform",), rate=TARGET_RATE)

TASKS: dict[str, AudioTaskDef] = {
    "vctk/waveform_temporal_direction_detection": AudioTaskDef(
        ClassificationTask, waveform=_VCTK, options=("forward", "reversed"), target_name="direction"
    ),
}

PROMPTS = load_prompts(Path(__file__).with_name("prompts.yaml"))
VOCABULARIES = vocabularies(TASKS)
