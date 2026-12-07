"""The basic prompt renderer for classification and answer tasks."""

from collections.abc import Iterable
import random

from typing_extensions import override

from timenet.errors import TimeFValidationError
from timenet.prompts.formatting import (
    as_separate_lines,
    ordered_labels,
    render_annotation_line,
    target_prompt,
    validate_label_set,
)
from timenet.prompts.render import PromptBuilder, PromptRenderer, RenderContext
from timenet.prompts.views import (
    AnnotationView,
    ClassificationInputView,
    LabelSetView,
    RecordView,
    TaskInputView,
    TaskTargetView,
)


class BasicPromptRenderer(PromptRenderer):
    """Baseline prompt renderer."""

    def __init__(self, *, shuffle_options: bool = False) -> None:
        """Configure what varies with the seed.

        Args:
            shuffle_options: List the options of a label set in an order that the seed and the task's ID fix. A
                task's own prompt keeps its text.
        """
        self.shuffle_options = shuffle_options

    def __repr__(self) -> str:
        return f"{type(self).__name__}(shuffle_options={self.shuffle_options})"

    @override
    def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
        """Reference implementation for building an input prompt."""
        options_rng = ctx.rng("options") if self.shuffle_options else None
        prompt = PromptBuilder()
        for record in task.input_records:
            prompt += signals_prompt(record)
            prompt += annotations_prompt(record.annotations)
            prompt += annotations_prompt(source_annotations(record))
        prompt += annotations_prompt(task.dataset_annotations)
        prompt += question_prompt(task, options_rng)
        return prompt

    @override
    def render_target_prompt(self, task: TaskTargetView, ctx: RenderContext) -> PromptBuilder:
        """Build the expected reply: the rationale and an empty line, then one label or answer per line."""
        return target_prompt(task)


def signals_prompt(record: RecordView) -> PromptBuilder:
    """Add each Signal of the Record, with its annotations as its caption."""
    prompt = PromptBuilder()
    for signal in record.signals:
        caption = as_separate_lines(map(render_annotation_line, signal.annotations))
        prompt.add_signal(signal, caption=caption or None)
    return prompt


def annotations_prompt(items: Iterable[AnnotationView]) -> PromptBuilder:
    """Add each annotation as a line."""
    return PromptBuilder().add_text(*map(render_annotation_line, items))


def source_annotations(record: RecordView) -> list[AnnotationView]:
    """Return the annotations of the Record's Sources, including those of child Sources."""
    return [item for top in record.sources for source in top.walk_sources() for item in source.annotations]


def question_prompt(task: TaskInputView, rng: random.Random | None = None) -> PromptBuilder:
    """Ask the task's own prompt as it is. Without one, ask which label matches, with the options.

    Args:
        task: The input view.
        rng: Shuffle the options with it, or keep the label set's order with ``None``.

    Returns:
        The question, or an empty builder for an answer task without a prompt, which asks nothing beyond its input.
    """
    if task.prompt is not None:
        return PromptBuilder().add_text(task.prompt)
    if not isinstance(task, ClassificationInputView):
        return PromptBuilder()
    if task.label_set.multi_label:
        answer_instructions = "Answer with every label that applies, one per line."
    else:
        answer_instructions = "Answer with one label."
    return PromptBuilder().add_text(
        f"Which label matches the input? Options: {render_options_line(task.label_set, rng)}. {answer_instructions}"
    )


def render_options_line(label_set: LabelSetView, rng: random.Random | None = None) -> str:
    """Return the label names on one line, separated by commas.

    Args:
        label_set: The label set.
        rng: Shuffle the labels with it, or keep the label set's order with ``None``.

    Returns:
        The line.

    Raises:
        TimeFValidationError: If a name holds a comma.
    """
    validate_label_set(label_set)
    names = [label.name for label in ordered_labels(label_set, rng)]
    for name in names:
        if "," in name:
            raise TimeFValidationError(f"label {name!r} holds a comma, so one line would list it as several options")
    return ", ".join(names)
