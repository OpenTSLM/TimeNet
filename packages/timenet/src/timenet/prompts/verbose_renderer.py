"""A verbose prompt renderer for classification and answer tasks."""

from collections.abc import Iterable, Sequence
import dataclasses

from typing_extensions import override

from timenet.errors import TimeFValidationError
from timenet.prompts.formatting import (
    render_annotation_line,
    render_seconds,
    render_unit_symbol,
    shuffle_label_set,
    target_prompt,
    validate_label_set,
)
from timenet.prompts.option_settings import (
    OptionMarker,
    OptionReplyFormat,
    OptionSettings,
    bullet_prefix,
    marker_with_separator,
    option_markers,
    resolve_option_settings,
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

    def __init__(self, *, options: OptionSettings | None = None, render_answer_instructions: bool = True) -> None:
        """Configure the renderer.

        Args:
            options: How to list the options of a label set and how the reply gives them. The default lists them
                with a dash, without markers, in the label set's order, and the reply gives the names.
            render_answer_instructions: Write the sentence that says how many labels to answer with after the
                question. Turn it off for a dataset whose prompts say how to answer, such as TSAQA.

        Raises:
            TimeFValidationError: If the reply format is ``RANDOM`` without ``render_answer_instructions``.
        """
        self.options = options if options is not None else OptionSettings()
        self.render_answer_instructions = render_answer_instructions
        if self.options.reply_format is OptionReplyFormat.RANDOM and not render_answer_instructions:
            raise TimeFValidationError(
                "a random reply format needs the answer instruction, which names the form of the reply, but "
                "render_answer_instructions is False"
            )

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(options={self.options!r}, "
            f"render_answer_instructions={self.render_answer_instructions})"
        )

    def _prepare(
        self, task: ClassificationInputView, ctx: RenderContext
    ) -> tuple[ClassificationInputView, OptionSettings]:
        """Shuffle the label set if set to, and resolve the option settings, the same way for the input and reply."""
        if self.options.shuffle:
            task = dataclasses.replace(task, label_set=shuffle_label_set(task.label_set, ctx.rng("options")))
        return task, resolve_option_settings(self.options, len(task.label_set.labels), ctx)

    @override
    def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
        """Render the Records, Sources and Signals with their annotations and scope as context, then the question."""
        settings = self.options
        if isinstance(task, ClassificationInputView):
            task, settings = self._prepare(task, ctx)
        prompt = render_scope(task.scope)
        for record_number, record in enumerate(task.input_records, start=1):
            prompt += render_record(record_number, record)
        prompt += render_dataset_annotations(task.dataset_annotations)
        prompt += self.render_question(task, settings)
        return prompt

    @override
    def render_target_prompt(self, task: TaskTargetView, ctx: RenderContext) -> PromptBuilder:
        """Render the expected reply, including rationale.

        With a marker reply format, each line gives the marker of the label, or its marker and name, in the listed
        order.

        Returns:
            The builder with the reply.
        """
        if not isinstance(task.input_view, ClassificationInputView):
            return target_prompt(task)
        view, settings = self._prepare(task.input_view, ctx)
        if settings.reply_format is OptionReplyFormat.NAME:
            return target_prompt(task)
        validate_label_set(view.label_set)
        names = [label.name for label in view.label_set.labels]
        markers = dict(zip(names, option_markers(settings.marker, len(names)), strict=True))
        prompt = PromptBuilder()
        if task.rationale is not None:
            prompt.add_text(task.rationale, "")
        return prompt.add_text(*(reply_line(target, markers, settings) for target in task.targets))

    def render_question(self, task: TaskInputView, settings: OptionSettings) -> PromptBuilder:
        """Render the question: either the task's own prompt, or else the question from the label set.

        Args:
            task: The input view, with the label set in the order to list.
            settings: The resolved option settings, without ``RANDOM``.

        Returns:
            The question, or an empty builder for an answer task without a prompt.
        """
        prompt = PromptBuilder()
        if not isinstance(task, ClassificationInputView):
            return prompt.add_text(task.prompt) if task.prompt else prompt
        prompt.add_text(task.prompt or "Question: Which label matches the input?")
        if line := label_set_line(task.label_set):
            prompt.add_text(line)
        if settings.show:
            prompt.add_text(*render_options_lines(task.label_set, settings))
        if self.render_answer_instructions:
            prompt.add_text(render_answer_instructions(task.label_set, settings))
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
    """Write the annotations of the dataset under ``Context:``, if any."""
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


def render_options_lines(label_set: LabelSetView, settings: OptionSettings) -> list[str]:
    """Return ``Options:`` and one indented line per label, with its bullet, marker and description.

    Args:
        label_set: The label set, in the order to list.
        settings: The resolved option settings, without ``RANDOM``.

    Returns:
        The lines, such as ``Options:`` and ``  - A) sleep: Non-waking behavior.``.
    """
    validate_label_set(label_set)
    labels = label_set.labels
    markers: list[str | None] = [None] * len(labels)
    if settings.marker is not OptionMarker.NONE:
        markers = [
            marker_with_separator(marker, settings.marker_separator)
            for marker in option_markers(settings.marker, len(labels))
        ]
    bullet = bullet_prefix(settings.bullet)
    return [
        "Options:",
        *(
            indented(
                bullet
                + (f"{marker} " if marker else "")
                + label.name
                + (f": {label.description}" if label.description else ""),
                1,
            )
            for label, marker in zip(labels, markers, strict=True)
        ),
    ]


_MARKER_NOUNS = {
    OptionMarker.NUMBERS: "number",
    OptionMarker.UPPER_LETTERS: "letter",
    OptionMarker.LOWER_LETTERS: "letter",
    OptionMarker.UPPER_ROMAN: "numeral",
    OptionMarker.LOWER_ROMAN: "numeral",
}


def render_answer_instructions(label_set: LabelSetView, settings: OptionSettings) -> str:
    """Return the sentence that says how many labels to answer with, and in which form."""
    if settings.reply_format is OptionReplyFormat.NAME:
        if label_set.multi_label:
            return "Answer with every label that applies, one per line."
        return "Answer with one label."
    noun = _MARKER_NOUNS[settings.marker]
    what = noun if settings.reply_format is OptionReplyFormat.MARKER else f"{noun} and the name"
    if label_set.multi_label:
        return f"Answer with the {what} of every option that applies, one per line."
    return f"Answer with the {what} of one option."


def reply_line(target: str, markers: dict[str, str], settings: OptionSettings) -> str:
    """Return the reply for one target label: its marker, or its marker with the separator and its name.

    Raises:
        TimeFValidationError: If the target is not a label of the label set.
    """
    if target not in markers:
        raise TimeFValidationError(f"target {target!r} is not a label of the label set")
    if settings.reply_format is OptionReplyFormat.MARKER:
        return markers[target]
    return f"{marker_with_separator(markers[target], settings.marker_separator)} {target}"
