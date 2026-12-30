"""Basic prompts with task questions and signal data."""

from collections.abc import Iterable
import dataclasses
from typing import Literal

from pydantic import StrictBool
from typing_extensions import override

from timenet.prompts.formatting import (
    add_no_label_instruction,
    as_separate_lines,
    describe_candidate,
    render_annotation_line,
    scalar_question,
    shuffle_label_set,
    target_prompt,
    validate_label_set,
)
from timenet.prompts.render import PromptBuilder, PromptRenderer, RenderContext
from timenet.prompts.views import (
    AnnotationView,
    ClassificationInputView,
    RecordView,
    ScalarPredictionInputView,
    TaskInputView,
    TaskTargetView,
    TSCorrespondenceInputView,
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
    """Write the options, one per line, and the number of labels to answer with after the question. Turn it off
    for a dataset whose prompts list the options and say how to answer."""

    def __repr__(self) -> str:
        return f"{type(self).__name__}(shuffle_options={self.shuffle_options}, show_options={self.show_options})"

    @override
    def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
        """Reference implementation for building an input prompt."""
        if self.shuffle_options and isinstance(task, ClassificationInputView):
            task = dataclasses.replace(task, label_set=shuffle_label_set(task.label_set, ctx.rng("options")))
        prompt = PromptBuilder()
        for record in task.input_records:
            prompt += record_prompt(record)
        prompt += annotations_prompt(task.dataset_annotations)
        if isinstance(task, TSCorrespondenceInputView):
            for number, candidate in enumerate(task.candidates, start=1):
                prompt += candidate_prompt(number, candidate)
        prompt += question_prompt(task, show_options=self.show_options)
        return prompt

    @override
    def render_target_prompt(self, task: TaskTargetView, ctx: RenderContext) -> PromptBuilder:
        """Targets are rendered in task order."""
        return target_prompt(task)


def record_prompt(record: RecordView) -> PromptBuilder:
    """Signals are shown before annotations on records and sources."""
    prompt = signals_prompt(record)
    prompt += annotations_prompt(record.annotations)
    prompt += annotations_prompt(source_annotations(record))
    return prompt


def candidate_prompt(number: int, candidate: RecordView) -> PromptBuilder:
    """Each Signal of a candidate has the candidate's number and its channel in its caption.

    Annotations on the Record and its Sources follow the Signals, below a line with the candidate's number.

    Returns:
        A builder with the Signals and annotations of the candidate.
    """
    prompt = signals_prompt(candidate, candidate_number=number)
    annotations = [*candidate.annotations, *source_annotations(candidate)]
    if annotations:
        prompt.add_text(f"{describe_candidate(number)}:")
        prompt += annotations_prompt(annotations)
    return prompt


def signals_prompt(record: RecordView, *, candidate_number: int | None = None) -> PromptBuilder:
    """Add each Signal of the Record, with its annotations as its caption.

    Args:
        record: The Record.
        candidate_number: The number of the Record in the list of candidates. The caption then starts with a line
            such as ``Candidate 2, channel x``.

    Returns:
        A builder with the Signals.
    """
    prompt = PromptBuilder()
    for signal in record.signals:
        lines = [render_annotation_line(annotation) for annotation in signal.annotations]
        if candidate_number is not None:
            lines.insert(0, describe_candidate(candidate_number, signal.name))
        prompt.add_signal(signal, caption=as_separate_lines(lines) or None)
    return prompt


def annotations_prompt(items: Iterable[AnnotationView]) -> PromptBuilder:
    """Add each annotation as a line."""
    return PromptBuilder().add_text(*map(render_annotation_line, items))


def source_annotations(record: RecordView) -> list[AnnotationView]:
    """Return the annotations of the Record's Sources, including those of child Sources."""
    return [item for top in record.sources for source in top.walk_sources() for item in source.annotations]


def question_prompt(task: TaskInputView, *, show_options: bool = True) -> PromptBuilder:
    """Task questions are rendered with classification options on separate lines.

    If no prompt is set, classification questions are supplied by default.
    Scalar questions are built from the quantity and unit where available.

    Returns:
        The question and any classification options.
    """
    if isinstance(task, ScalarPredictionInputView) and task.prompt is None:
        return scalar_question(task)
    if not isinstance(task, ClassificationInputView):
        return PromptBuilder() if task.prompt is None else PromptBuilder().add_text(task.prompt)
    question = task.prompt or "Which label matches the input?"
    if not show_options:
        return PromptBuilder().add_text(question)
    validate_label_set(task.label_set)
    options = [f"- {label.name}" for label in task.label_set.labels]
    if task.label_set.multi_label:
        answer_instructions = add_no_label_instruction(
            "Answer with every label that applies, one per line.", task.label_set
        )
    else:
        answer_instructions = "Answer with one label."
    return PromptBuilder().add_text(question, "Options:", *options, answer_instructions)
