"""A verbose prompt renderer for classification and answer tasks."""

from collections.abc import Iterable, Sequence
import dataclasses

from typing_extensions import override

from timenet.prompts.formatting import (
    render_annotation_line,
    render_seconds,
    render_unit_symbol,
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

    Passes all available information to the rendered prompt, useful for checking for information leakage in
    connector tests.
    """

    def __init__(
        self, *, render_options: bool = True, render_answer_instructions: bool = True, shuffle_options: bool = False
    ) -> None:
        """Configure the renderer.

        Args:
            render_options: Write the options after the question. Many prompts hold only the question, and the
                options are only in the label set. Turn it off for a dataset whose prompts list the options,
                such as TSAQA.
            render_answer_instructions: Write the sentence that says how many labels to answer with after the
                question. Turn it off for a dataset whose prompts say how to answer, such as TSAQA.
            shuffle_options: List the options in an order that the seed and the task's ID fix. A task's own prompt
                keeps its text.
        """
        self.render_options = render_options
        self.render_answer_instructions = render_answer_instructions
        self.shuffle_options = shuffle_options

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(render_options={self.render_options}, "
            f"render_answer_instructions={self.render_answer_instructions}, shuffle_options={self.shuffle_options})"
        )

    @override
    def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
        """Render the Records, Sources and Signals with their annotations and scope as context, then the question."""
        if self.shuffle_options and isinstance(task, ClassificationInputView):
            task = dataclasses.replace(task, label_set=shuffle_label_set(task.label_set, ctx.rng("options")))
        prompt = render_scope(task.scope)
        for record_number, record in enumerate(task.input_records, start=1):
            prompt += render_record(record_number, record)
        prompt += render_dataset_annotations(task.dataset_annotations)
        prompt += self.render_question(task)
        return prompt

    @override
    def render_target_prompt(self, task: TaskTargetView, ctx: RenderContext) -> PromptBuilder:
        """Render the expected reply, including rationale."""
        return target_prompt(task)

    def render_question(self, task: TaskInputView) -> PromptBuilder:
        """Render the question: either the task's own prompt, or else the question from the label set."""
        prompt = PromptBuilder()
        if not isinstance(task, ClassificationInputView):
            return prompt.add_text(task.prompt) if task.prompt else prompt
        prompt.add_text(task.prompt or "Question: Which label matches the input?")
        if line := label_set_line(task.label_set):
            prompt.add_text(line)
        if self.render_options:
            prompt.add_text(*render_options_lines(task.label_set))
        if self.render_answer_instructions:
            prompt.add_text(render_answer_instructions(task.label_set))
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


def render_scope(scope: TimeIntervalView | StepIntervalView | None) -> PromptBuilder:
    """Write the length of the scope, such as ``Input: 10 s window.``, or nothing without a scope."""
    prompt = PromptBuilder()
    if isinstance(scope, TimeIntervalView):
        prompt.add_text(f"Input: {render_seconds(scope.end_us - scope.start_us)} s window.")
    elif isinstance(scope, StepIntervalView):
        prompt.add_text(f"Input: {scope.n_steps} steps.")
    return prompt


def render_record(number: int, record: RecordView) -> PromptBuilder:
    """Write ``Record <number>:``, then its annotations and its Sources one level deeper."""
    prompt = PromptBuilder().add_text(f"Record {number}:")
    prompt += render_annotations(record.annotations, 1)
    for source in record.sources:
        prompt += render_source(source, 1)
    return prompt


def render_source(source: SourceView, level: int) -> PromptBuilder:
    """Write a Source at ``level``, then its annotations, its Signals and its child Sources one level deeper."""
    prompt = PromptBuilder().add_text(indented(f"Source: {source.name}", level))
    prompt += render_annotations(source.annotations, level + 1)
    for signal in source.signals:
        prompt += render_signal(signal, level + 1)
    for child in source.child_sources:
        prompt += render_source(child, level + 1)
    return prompt


def render_signal(signal: SignalView, level: int) -> PromptBuilder:
    """Write a Signal's channel line at ``level`` and its annotations one level deeper, then add the Signal."""
    prompt = PromptBuilder().add_text(indented(describe_signal(signal), level))
    prompt += render_annotations(signal.annotations, level + 1)
    return prompt.add_signal(signal)


def render_dataset_annotations(annotations: Sequence[AnnotationView]) -> PromptBuilder:
    """Write the annotations of the dataset under ``Context:``, or nothing without any."""
    if not annotations:
        return PromptBuilder()
    prompt = PromptBuilder().add_text("Context:")
    prompt += render_annotations(annotations, 1)
    return prompt


def render_annotations(annotations: Iterable[AnnotationView], level: int) -> PromptBuilder:
    """Write each annotation at ``level``, with its span."""
    prompt = PromptBuilder()
    for annotation in annotations:
        prompt.add_text(indented(describe_annotation(annotation), level))
    return prompt


def describe_signal(signal: SignalView) -> str:
    """Describe a Signal as a channel, such as ``Channel x: Wrist acceleration, unit g, 100 Hz, 0-10 s.``."""
    details = [signal.spec.name or signal.spec.spec_type]
    if symbol := render_unit_symbol(signal.spec.unit_value):
        details.append(f"unit {symbol}")
    if signal.spec.categories:
        details.append(f"categories {'/'.join(signal.spec.categories)}")
    if signal.sampling_rate_hz:
        details.append(f"{signal.sampling_rate_hz:g} Hz")
    if (span := signal.span) is not None:
        details.append(describe_span(span))
    return f"Channel {signal.name}: {', '.join(details)}."


def describe_span(span: TimePointView | TimeIntervalView) -> str:
    """Write a span in seconds since the Record's origin, such as ``1-2 s`` or ``at 5 s``."""
    if isinstance(span, TimePointView):
        return f"at {render_seconds(span.at_us)} s"
    return f"{render_seconds(span.start_us)}-{render_seconds(span.end_us)} s"


def describe_annotation(item: AnnotationView) -> str:
    """Write an annotation with its description and span after the key.

    Examples: ``spike (1-2 s): big``, ``stimulus (at 5 s)``, and ``placement (Where it was worn.):`` with the value on
    the next line. A description moves the value to the next line, as a text list's items already are.

    Returns:
        The annotation as text.
    """
    head = item.key
    if item.description:
        head += f" ({item.description})"
    if item.span is not None:
        head += f" ({describe_span(item.span)})"
    # render_annotation_line starts with the key: nothing more for a marker, ": value", or ":" and a text list.
    rest = render_annotation_line(item).removeprefix(item.key)
    if item.description and rest.startswith(": "):
        rest = ":\n" + rest.removeprefix(": ")
    return head + rest


def label_set_line(label_set: LabelSetView) -> str | None:
    """Write the label set's name and description, such as ``Label set: sleeping: Whether the subject is asleep.``.

    Returns:
        The line, or ``None`` if the label set has neither.
    """
    parts = [part for part in (label_set.name, label_set.description) if part]
    return indented(f"Label set: {': '.join(parts)}", 0) if parts else None


def render_options_lines(label_set: LabelSetView) -> list[str]:
    """Return ``Options:`` and one indented line per label, with its description."""
    validate_label_set(label_set)
    return [
        "Options:",
        *(
            indented(f"- {label.name}" + (f": {label.description}" if label.description else ""), 1)
            for label in label_set.labels
        ),
    ]


def render_answer_instructions(label_set: LabelSetView) -> str:
    """Return the sentence that says how many labels to answer with."""
    if label_set.multi_label:
        return "Answer with every label that applies, one per line."
    return "Answer with one label."
