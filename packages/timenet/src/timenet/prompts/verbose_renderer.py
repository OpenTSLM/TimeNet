"""The verbose prompt renderer for classification and answer tasks."""

from collections.abc import Iterable, Sequence

from typing_extensions import override

from timenet.prompts.formatting import render_annotation_line, render_unit_symbol, target_prompt, validate_label_set
from timenet.prompts.render import PromptBuilder, PromptRenderer
from timenet.prompts.views import (
    AnnotationView,
    ClassificationInputView,
    LabelSetView,
    RecordView,
    SignalView,
    SourceView,
    StepIntervalView,
    TaskInputView,
    TaskTargetView,
    TimeIntervalView,
    TimePointView,
)


class VerbosePromptRenderer(PromptRenderer):
    """A more verbose prompt renderer, compared to the BasicPromptRenderer.

    Includes the selected annotations, indented below the object they describe, and the times of the Signals
    and of the annotation spans, in seconds since the Record's origin.
    """

    def __init__(self, *, render_options: bool = True, render_answer_instructions: bool = True) -> None:
        """Configure what comes after the question.

        Args:
            render_options: Write the options after the question. Many prompts hold only the question, and the
                options are only in the label set. Turn it off for a dataset whose prompts list the options,
                such as TSAQA.
            render_answer_instructions: Write the sentence that says how many labels to answer with after the
                question. Turn it off for a dataset whose prompts say how to answer, such as TSAQA.
        """
        self.render_options = render_options
        self.render_answer_instructions = render_answer_instructions

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(render_options={self.render_options}, "
            f"render_answer_instructions={self.render_answer_instructions})"
        )

    @override
    def render_input_prompt(self, task: TaskInputView) -> PromptBuilder:
        """Build the scope, each Record with its Sources and Signals, the other annotations, then the question.

        Each line is indented below what it belongs to: a Record's annotations and Sources below the Record,
        a Source's annotations, Signals and child Sources below the Source, and a Signal's annotations below the
        Signal, before its values. The annotations of the dataset come under ``Context:``.

        Returns:
            The builder with the input prompt.
        """
        prompt = scope_prompt(task.scope)
        for number, record in enumerate(task.input_records, start=1):
            prompt += record_prompt(number, record)
        prompt += context_prompt(task.dataset_annotations)
        prompt += self.question_prompt(task)
        return prompt

    @override
    def render_target_prompt(self, task: TaskTargetView) -> PromptBuilder:
        """Build the expected reply: the rationale and an empty line, then one label or answer per line."""
        return target_prompt(task)

    def question_prompt(self, task: TaskInputView) -> PromptBuilder:
        """Ask the task's own prompt, or else the question from the label set.

        For a classification task, the options and the answer instruction follow with ``render_options`` and
        ``render_answer_instructions``. An answer task has no options, and without a prompt it asks nothing
        beyond its input.

        Returns:
            The question, or an empty builder for an answer task without a prompt.
        """
        prompt = PromptBuilder()
        if not isinstance(task, ClassificationInputView):
            return prompt if task.prompt is None else prompt.add_text(task.prompt)
        prompt.add_text(task.prompt if task.prompt is not None else "Question: Which label matches the input?")
        if self.render_options:
            prompt.add_text(*options(task.label_set))
        if self.render_answer_instructions:
            prompt.add_text(answer_instructions(task.label_set))
        return prompt


def indented(text: str, level: int) -> str:
    """Indent a block of text by ``level``, and each line after its first one level more.

    The further lines of an annotation, such as the items of a text list, then read as part of it.

    Returns:
        The indented text.
    """
    indent = "  "

    first, *rest = text.split("\n")
    return "\n".join([indent * level + first, *(indent * (level + 1) + line for line in rest)])


def scope_prompt(scope: TimeIntervalView | StepIntervalView | None) -> PromptBuilder:
    """Write the length of the scope, such as ``Input: 10 s window.``, or nothing without a scope."""
    prompt = PromptBuilder()
    if isinstance(scope, TimeIntervalView):
        prompt.add_text(f"Input: {scope.duration_s:g} s window.")
    elif isinstance(scope, StepIntervalView):
        prompt.add_text(f"Input: {scope.n_steps} steps.")
    return prompt


def record_prompt(number: int, record: RecordView) -> PromptBuilder:
    """Write ``Record <number>:``, then its annotations and its Sources one level deeper."""
    prompt = PromptBuilder().add_text(f"Record {number}:")
    prompt += annotations_prompt(record.annotations, 1)
    for source in record.sources:
        prompt += source_prompt(source, 1)
    return prompt


def source_prompt(source: SourceView, level: int) -> PromptBuilder:
    """Write a Source at ``level``, then its annotations, its Signals and its child Sources one level deeper."""
    prompt = PromptBuilder().add_text(indented(f"Source: {source.name}", level))
    prompt += annotations_prompt(source.annotations, level + 1)
    for signal in source.signals:
        prompt += signal_prompt(signal, level + 1)
    for child in source.child_sources:
        prompt += source_prompt(child, level + 1)
    return prompt


def signal_prompt(signal: SignalView, level: int) -> PromptBuilder:
    """Write a Signal's channel line at ``level`` and its annotations one level deeper, then add the Signal."""
    prompt = PromptBuilder().add_text(indented(describe_signal(signal), level))
    prompt += annotations_prompt(signal.annotations, level + 1)
    return prompt.add_signal(signal)


def context_prompt(items: Sequence[AnnotationView]) -> PromptBuilder:
    """Write the annotations of the dataset under ``Context:``, or nothing without any."""
    if not items:
        return PromptBuilder()
    prompt = PromptBuilder().add_text("Context:")
    prompt += annotations_prompt(items, 1)
    return prompt


def annotations_prompt(items: Iterable[AnnotationView], level: int) -> PromptBuilder:
    """Write each annotation at ``level``, with its span."""
    return PromptBuilder().add_text(*(indented(describe_annotation(item), level) for item in items))


def describe_signal(signal: SignalView) -> str:
    """Describe a Signal as a channel, such as ``Channel x: Wrist acceleration, unit g, 100 Hz, 0-10 s.``."""
    details = [signal.spec.name or signal.spec.spec_type]
    if symbol := render_unit_symbol(signal.spec.unit_value):
        details.append(f"unit {symbol}")
    if signal.sampling_rate_hz:
        details.append(f"{signal.sampling_rate_hz:g} Hz")
    if (span := signal.span) is not None:
        details.append(f"{span.start_s:g}-{span.end_s:g} s")
    return f"Channel {signal.name}: {', '.join(details)}."


def describe_annotation(item: AnnotationView) -> str:
    """Write an annotation with its span, such as ``spike: big (1-2 s)`` or ``stimulus (at 5 s)``.

    The span goes at the end of the first line, before the colon of a text list.

    Returns:
        The annotation as text.
    """
    text = render_annotation_line(item)
    if item.span is None:
        return text
    if isinstance(item.span, TimePointView):
        span = f"at {item.span.at_s:g} s"
    else:
        span = f"{item.span.start_s:g}-{item.span.end_s:g} s"
    first, newline, rest = text.partition("\n")
    if newline:
        return f"{first.removesuffix(':')} ({span}):\n{rest}"
    return f"{first} ({span})"


def options(label_set: LabelSetView) -> list[str]:
    """Return ``Options:`` and one indented line per label, with its description."""
    validate_label_set(label_set)
    return [
        "Options:",
        *(
            indented(f"- {label.name}" + (f": {label.description}" if label.description else ""), 1)
            for label in label_set.labels
        ),
    ]


def answer_instructions(label_set: LabelSetView) -> str:
    """Return the sentence that says how many labels to answer with."""
    if label_set.multi_label:
        return "Answer with every label that applies, one per line."
    return "Answer with one label."
