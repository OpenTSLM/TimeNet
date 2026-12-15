"""The basic prompt renderer for classification and answer tasks."""

from collections.abc import Iterable
import dataclasses
from typing import Literal

from pydantic import StrictBool
from typing_extensions import override

from timenet.errors import TimeFValidationError
from timenet.prompts.formatting import (
    as_separate_lines,
    render_annotation_line,
    shuffle_label_set,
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
from timenet.types._model import TimeFModel


class BasicPromptRenderer(TimeFModel, PromptRenderer):
    """Baseline prompt renderer.

    Raises:
        ValidationError: If a setting is unknown or has the wrong type.
    """

    type: Literal["basic"] = "basic"
    """The name of the renderer in its settings."""
    shuffle_options: StrictBool = False
    """List the options of a label set in an order that the seed and the task's ID fix. A task's own prompt keeps
    its text."""
    show_options: StrictBool = True
    """Write the line with the options and the number of labels to answer with after the question. Turn it off for
    a dataset whose prompts list the options and say how to answer, such as TSAQA."""

    def __repr__(self) -> str:
        return f"{type(self).__name__}(shuffle_options={self.shuffle_options}, show_options={self.show_options})"

    @override
    def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
        """Reference implementation for building an input prompt."""
        if self.shuffle_options and isinstance(task, ClassificationInputView):
            task = dataclasses.replace(task, label_set=shuffle_label_set(task.label_set, ctx.rng("options")))
        prompt = PromptBuilder()
        for record in task.input_records:
            prompt += signals_prompt(record)
            prompt += annotations_prompt(record.annotations)
            prompt += annotations_prompt(source_annotations(record))
        prompt += annotations_prompt(task.dataset_annotations)
        prompt += question_prompt(task, show_options=self.show_options)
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


def question_prompt(task: TaskInputView, *, show_options: bool = True) -> PromptBuilder:
    """Ask the task's own prompt as it is, then list the options of a classification task on their own line.

    Returns:
        The question. A classification task without a prompt asks which label matches, and an answer task without
        one asks nothing beyond its input.
    """
    if not isinstance(task, ClassificationInputView):
        return PromptBuilder() if task.prompt is None else PromptBuilder().add_text(task.prompt)
    if not show_options:
        return PromptBuilder().add_text(task.prompt or "Which label matches the input?")
    if task.label_set.multi_label:
        answer_instructions = "Answer with every label that applies, one per line."
    else:
        answer_instructions = "Answer with one label."
    options = f"Options: {render_options_line(task.label_set)}. {answer_instructions}"
    if task.prompt is None:
        return PromptBuilder().add_text(f"Which label matches the input? {options}")
    return PromptBuilder().add_text(task.prompt, options)


def render_options_line(label_set: LabelSetView) -> str:
    """Return the label names on one line, separated by commas.

    Raises:
        TimeFValidationError: If a name holds a comma.
    """
    validate_label_set(label_set)
    names = [label.name for label in label_set.labels]
    for name in names:
        if "," in name:
            raise TimeFValidationError(f"label {name!r} holds a comma, so one line would list it as several options")
    return ", ".join(names)
