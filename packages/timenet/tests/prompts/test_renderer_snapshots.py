"""Snapshots of the built-in renderers on a classification task and an answer task.

Run ``pytest --update-prompt-snapshots`` to rewrite them after a renderer change.
"""

from pathlib import Path

from _prompt_capture import ACCELERATION, Capture
import numpy as np
import pytest

from timenet.dataset import Record, Signal, Source
from timenet.dataset.axis import RegularAxis
from timenet.prompts import BasicPromptRenderer, PromptRenderer, VerbosePromptRenderer
from timenet.testing import assert_prompt_snapshot
from timenet.types import AnswerTask, Task


SNAPSHOTS = Path(__file__).parent / "snapshots"

BUILT_IN_RENDERERS: dict[str, PromptRenderer] = {"basic": BasicPromptRenderer(), "verbose": VerbosePromptRenderer()}
"""The built-in renderers, by the name of their snapshot folder. Connectors use ``SNAPSHOT_RENDERERS`` instead."""


def _long_record() -> Record:
    """600 s of wrist acceleration at 50 Hz: a slow wave, a fast ripple and two spikes.

    Its 30,000 values are more than a plot draws one by one, so the snapshot shows the band and the median. Each
    bucket spans 0.6 s, so it holds several periods of the ripple.
    """
    seconds = np.arange(30_000) / 50
    values = np.sin(2 * np.pi * seconds / 300) + 0.3 * np.sin(2 * np.pi * 7.3 * seconds)
    values[[7_500, 21_000]] = 3
    signal = Signal(spec=ACCELERATION, time_axis=RegularAxis.from_rate_hz(50), name="x", data=values.astype(np.float32))
    return Record(sources=[Source("Axivity AX3", signals=[signal])])


def _answer_task(capture: Capture) -> Task:
    return capture.add(
        AnswerTask(
            inputs=[_long_record()],
            prompt="What is the subject doing?",
            targets=["Walking.", "Stopping twice."],
            rationale="A slow sway, with two short peaks.",
        )
    )


@pytest.mark.parametrize("renderer_name", sorted(BUILT_IN_RENDERERS))
@pytest.mark.parametrize("kind", ["classification", "answer"])
def test_renderer_snapshot(capture: Capture, renderer_name: str, kind: str, update_prompt_snapshots: bool):
    task = capture.task if kind == "classification" else _answer_task(capture)

    assert_prompt_snapshot(
        task, BUILT_IN_RENDERERS[renderer_name], SNAPSHOTS / renderer_name / kind, update=update_prompt_snapshots
    )
