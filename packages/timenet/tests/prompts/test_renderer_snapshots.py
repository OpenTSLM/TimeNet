"""Snapshots of the built-in renderers on a classification task and an answer task.

Run ``pytest --update-prompt-snapshots`` to rewrite them after a renderer change.
"""

from pathlib import Path

from _prompt_capture import Capture
import pytest

from timenet.prompts import SNAPSHOT_RENDERERS, assert_prompt_snapshot
from timenet.types import AnswerTask, Task, TimeInterval


SNAPSHOTS = Path(__file__).parent / "snapshots"


def _answer_task(capture: Capture) -> Task:
    return capture.add(
        AnswerTask(
            inputs=[capture.record],
            scope=TimeInterval.seconds(10, 20),
            prompt="What is the subject doing?",
            targets=["Sleeping.", "Lying still."],
            rationale="No movement for 10 s.",
            input_annotations=[capture.age_band],
        )
    )


@pytest.mark.parametrize("key", sorted(SNAPSHOT_RENDERERS))
@pytest.mark.parametrize("kind", ["classification", "answer"])
def test_renderer_snapshot(capture: Capture, key: str, kind: str, update_prompt_snapshots: bool):
    task = capture.task if kind == "classification" else _answer_task(capture)

    assert_prompt_snapshot(task, SNAPSHOT_RENDERERS[key], SNAPSHOTS / key / kind, update=update_prompt_snapshots)
