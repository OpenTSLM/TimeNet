"""Check the prompt fixture and the prompt snapshots of TimeSeriesExam. See "Prompt snapshots" in docs/connectors.md."""

from timenet.prompts import (
    BasicPromptRenderer,
    OptionBullet,
    OptionMarker,
    OptionReplyFormat,
    OptionSettings,
    VerbosePromptRenderer,
)
from timenet_connectors.datasets.autonlab.timeseriesexam1 import TimeSeriesExamPromptRenderer
from timenet_connectors.prompt_snapshots import PromptSnapshot


_EXAM_RENDERER = TimeSeriesExamPromptRenderer(signal_renderer=BasicPromptRenderer())


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        [
            PromptSnapshot(
                task_id=2,
                description=(
                    "Pattern recognition: a multiple-choice question about one series, how the amplitude of a sine "
                    "wave changes. The verbose renderer shows every field of the task."
                ),
            ),
            PromptSnapshot(
                task_id=2,
                description="The same question with the basic renderer, which lists the options after the question.",
                renderer=BasicPromptRenderer(),
            ),
            PromptSnapshot(
                task_id=2,
                description=(
                    "The same question in the prompt of the TimeSeriesExam authors, with their worked example. "
                    "The target is empty, because only the benchmark scorer reads the answer."
                ),
                renderer=_EXAM_RENDERER,
            ),
            PromptSnapshot(
                task_id=1,
                description=(
                    "Similarity analysis: a yes-or-no question that compares two series. The options have letters "
                    "and the reply gives only the letter, because both options are long."
                ),
                renderer=VerbosePromptRenderer(
                    options=OptionSettings(
                        bullet=OptionBullet.NONE,
                        marker=OptionMarker.UPPER_LETTERS,
                        reply_format=OptionReplyFormat.MARKER,
                    )
                ),
            ),
            PromptSnapshot(
                task_id=1,
                description="The same comparison in the prompt of the TimeSeriesExam authors, with both series.",
                renderer=_EXAM_RENDERER,
            ),
        ]
    )
