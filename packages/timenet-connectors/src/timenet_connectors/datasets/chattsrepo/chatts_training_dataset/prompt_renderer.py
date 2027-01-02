"""ChatTS questions are rendered with each signal in its original position."""

from typing_extensions import override

from timenet.errors import TimeFValidationError
from timenet.prompts.formatting import target_prompt
from timenet.prompts.render import PromptBuilder, PromptRenderer, RenderContext
from timenet.prompts.views import AnswerInputView, TaskInputView, TaskTargetView
from timenet_connectors.datasets.chattsrepo.chatts_training_dataset.signal_references import (
    split_question_at_signal_references,
)


class ChatTSPromptRenderer(PromptRenderer):
    """The numbered references in a ChatTS question are replaced with signal inputs."""

    @override
    def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
        """Each series is placed next to its description.

        Returns:
            The question with inline signals.

        Raises:
            TimeFValidationError: If the references do not match one recording in order.
        """
        if not isinstance(task, AnswerInputView) or len(task.input_records) != 1 or not task.prompt:
            raise TimeFValidationError(
                "ChatTS requires an answer task with a question and one input recording, "
                f"got {type(task).__name__} with {len(task.input_records)} recordings"
            )
        signals = task.input_records[0].signals
        texts, referenced_names = split_question_at_signal_references(task.prompt)
        signal_names = [signal.name for signal in signals]
        if not signals or referenced_names != signal_names:
            raise TimeFValidationError(
                f"The ChatTS question refers to {referenced_names}, but its recording holds {signal_names}"
            )
        builder = PromptBuilder().add_text(texts[0])
        for signal, text in zip(signals, texts[1:], strict=True):
            builder.add_signal(signal).add_text(text)
        return builder

    @override
    def render_target_prompt(self, task: TaskTargetView, ctx: RenderContext) -> PromptBuilder:
        """The retained source answer is used as the target."""
        return target_prompt(task)
