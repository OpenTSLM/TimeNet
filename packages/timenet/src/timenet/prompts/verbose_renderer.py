"""Detailed prompts with signal descriptions and selected annotations."""

from collections.abc import Iterable, Sequence
import dataclasses
from typing import Literal, Self

from pydantic import StrictBool, model_validator
from typing_extensions import override

from timenet.prompts.formatting import (
    NO_EVENTS,
    add_no_label_instruction,
    as_separate_lines,
    describe_annotation,
    describe_span,
    has_several_channels,
    render_seconds,
    render_unit_symbol,
    scalar_question,
    shuffle_label_set,
    target_prompt,
    validate_label_set,
)
from timenet.prompts.option_settings import (
    OptionMarker,
    OptionReplyFormat,
    OptionSettings,
    _marker_with_separator,
    _option_markers,
    _option_prefixes,
    resolve_option_settings,
)
from timenet.prompts.render import PromptBuilder, PromptRenderer, RenderContext
from timenet.prompts.views import (
    AnnotationView,
    ClassificationInputView,
    LabelSetView,
    RecordView,
    ScalarPredictionInputView,
    SignalView,
    SourceView,
    StepIntervalView,
    TaskInputView,
    TaskTargetView,
    TemporalLocalizationInputView,
    TimeIntervalView,
    TSCorrespondenceInputView,
)
from timenet.types._model import TimeFModel


class VerbosePromptRenderer(TimeFModel, PromptRenderer):
    """A more verbose prompt renderer, compared to the BasicPromptRenderer.

    Passes all available information to the rendered prompt, useful for checking for information leakage in
    connector tests.

    Raises:
        ValidationError: If a setting is unknown or has the wrong type, or if the reply format is ``RANDOM`` without
            ``render_answer_instructions``.
    """

    type: Literal["verbose"] = "verbose"
    """The name of the renderer in its settings."""
    options: OptionSettings = OptionSettings()
    """How to list the options of a label set and how the reply gives them. The default lists them with a dash,
    without markers, in the label set's order, and the reply gives the names."""
    render_answer_instructions: StrictBool = True
    """Write the sentence that says how to answer after the question of a classification or localization task. Turn
    it off for a dataset whose prompts say how to answer, such as TSAQA."""

    @model_validator(mode="after")
    def _check_that_a_random_reply_is_explained(self) -> Self:
        if self.options.reply_format is OptionReplyFormat.RANDOM and not self.render_answer_instructions:
            raise ValueError(
                "a random reply format needs the answer instruction, which names the form of the reply, but "
                "render_answer_instructions is False"
            )
        return self

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(options={self.options!r}, "
            f"render_answer_instructions={self.render_answer_instructions})"
        )

    def _resolve_option_settings(self, task: ClassificationInputView, ctx: RenderContext) -> OptionSettings:
        """Prepare the option settings, resolving any random draw."""
        return resolve_option_settings(self.options, len(task.label_set.labels), ctx)

    def _resolve_task(self, task: ClassificationInputView, ctx: RenderContext) -> ClassificationInputView:
        """Shuffle the label set if set to."""
        if self.options.shuffle:
            task = dataclasses.replace(task, label_set=shuffle_label_set(task.label_set, ctx.rng("options")))
        return task

    @override
    def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
        """Render the Records, Sources and Signals with their annotations and scope as context, then the question."""
        settings = self.options
        if isinstance(task, ClassificationInputView):
            task = self._resolve_task(task, ctx)
            settings = self._resolve_option_settings(task, ctx)
        prompt = render_scope(task.scope)
        for record_number, record in enumerate(task.input_records, start=1):
            prompt += render_record(record_number, record)
        prompt += render_dataset_annotations(task.dataset_annotations)
        if isinstance(task, TSCorrespondenceInputView):
            for number, candidate in enumerate(task.candidates, start=1):
                prompt += render_record(number, candidate, label="Candidate")
        if isinstance(task, ScalarPredictionInputView):
            prompt += scalar_question(task)
        prompt += self._render_question(task, settings, ctx)
        return prompt

    @override
    def render_target_prompt(self, task: TaskTargetView, ctx: RenderContext) -> PromptBuilder:
        """Render the expected reply, including rationale."""
        if not isinstance(task.input_view, ClassificationInputView):
            return target_prompt(task, render_record, render_signal)
        view = self._resolve_task(task.input_view, ctx)
        settings = self._resolve_option_settings(task.input_view, ctx)
        if settings.reply_format is OptionReplyFormat.NAME or not task.targets:
            return target_prompt(task, render_record, render_signal)
        validate_label_set(view.label_set)
        names = [label.name for label in view.label_set.labels]
        markers = dict(zip(names, _option_markers(settings.marker, len(names)), strict=True))
        prompt = PromptBuilder()
        if task.rationale is not None:
            prompt.add_text(task.rationale, "")
        return prompt.add_text(*(reply_line(target, markers, settings) for target in task.text_targets_or_raise()))

    def _render_question(
        self, task: TaskInputView, option_settings: OptionSettings, ctx: RenderContext
    ) -> PromptBuilder:
        """Render the question: either the task's own prompt, or else the question from the label set."""
        prompt = PromptBuilder()
        if not isinstance(task, ClassificationInputView):
            if task.prompt:
                prompt.add_text(task.prompt)
            if isinstance(task, TemporalLocalizationInputView) and self.render_answer_instructions:
                prompt.add_text(render_localization_instructions(task))
            return prompt
        prompt.add_text(task.prompt or "Question: Which label matches the input?")
        if line := label_set_line(task.label_set):
            prompt.add_text(line)
        if option_settings.show:
            prompt.add_text(*render_options_lines(task.label_set, option_settings))
        if self.render_answer_instructions:
            prompt.add_text(render_answer_instructions(task.label_set, option_settings, ctx))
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


def render_record(number: int, record: RecordView, *, label: str = "Record") -> PromptBuilder:
    """Write ``Record <number>:``, then its annotations and its Sources one level deeper."""
    prompt = PromptBuilder().add_text(f"{label} {number}:")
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


def render_signal(signal: SignalView, level: int = 0) -> PromptBuilder:
    """The Signal is added with a caption: its channel line at ``level`` and its annotations one level deeper."""
    caption = [indented(describe_signal(signal), level)]
    caption += [indented(describe_annotation(annotation), level + 1) for annotation in signal.annotations]
    return PromptBuilder().add_signal(signal, caption=as_separate_lines(caption))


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


def label_set_line(label_set: LabelSetView) -> str | None:
    """Write the label set's name and description, such as ``Label set: sleeping: Whether the subject is asleep.``.

    Returns:
        The line, or ``None`` if the label set has neither.
    """
    parts = [part for part in (label_set.name, label_set.description) if part]
    return indented(f"Label set: {': '.join(parts)}", 0) if parts else None


def render_options_lines(label_set: LabelSetView, settings: OptionSettings) -> list[str]:
    """Return ``Options:`` and one indented line per label, with its bullet, marker and description."""
    validate_label_set(label_set)
    labels = label_set.labels
    prefixes = _option_prefixes(settings, len(labels))
    return [
        "Options:",
        *(
            indented(prefix + label.name + (f": {label.description}" if label.description else ""), 1)
            for prefix, label in zip(prefixes, labels, strict=True)
        ),
    ]


_MAX_EXAMPLE_LABEL_NAMES = 2


def _render_example_label_names(label_set: LabelSetView, ctx: RenderContext) -> str:
    """Return every label name of a small label set, or else two that the seed picks, in label set order, and "..."."""
    names = [label.name for label in label_set.labels]
    if len(names) <= _MAX_EXAMPLE_LABEL_NAMES:
        return ", ".join(names)
    picked_indices = ctx.rng("answer_examples").sample(range(len(names)), _MAX_EXAMPLE_LABEL_NAMES)
    # Name the picked labels in label set order, not in the order of the draw.
    picked_names = [names[index] for index in sorted(picked_indices)]
    return ", ".join(picked_names) + ", ..."


_MARKER_NOUNS = {
    OptionMarker.NUMBERS: "number",
    OptionMarker.UPPER_LETTERS: "letter",
    OptionMarker.LOWER_LETTERS: "letter",
    OptionMarker.UPPER_ROMAN: "numeral",
    OptionMarker.LOWER_ROMAN: "numeral",
}


def render_answer_instructions(label_set: LabelSetView, settings: OptionSettings, ctx: RenderContext) -> str:
    """Return the sentence that says how many labels to answer with, and in which form.

    A reply with label names gives example names in brackets, such as ``(sitting, walking, ...)``, so the reader
    knows that a label is the name before the colon of an option.
    """
    if settings.reply_format is OptionReplyFormat.NAME:
        example_names = _render_example_label_names(label_set, ctx)
        if label_set.multi_label:
            return add_no_label_instruction(
                f"Answer with every label that applies ({example_names}), one per line.", label_set
            )
        return f"Answer with one label ({example_names})."
    noun = _MARKER_NOUNS[settings.marker]
    what = noun if settings.reply_format is OptionReplyFormat.MARKER else f"{noun} and the name"
    if label_set.multi_label:
        return add_no_label_instruction(
            f"Answer with the {what} of every option that applies, one per line.", label_set
        )
    return f"Answer with the {what} of one option."


def render_localization_instructions(task: TemporalLocalizationInputView) -> str:
    """Return the sentences that say how to write the located events.

    The text depends on whether the input Signals are indexed by time or by step, on whether there are several of
    them, and on whether the events have names. Among tasks whose events have no names, it does not tell whether the
    inputs hold an event.
    """
    signals = [signal for record in task.input_records for signal in record.signals]
    in_steps = bool(signals) and all(signal.scoped_signal.is_ordinal for signal in signals)
    unit, interval, point = ("position", "steps 1-3", "at step 5") if in_steps else ("time", "1-2 s", "at 5 s")
    if task.named_events:
        what, examples = f"name and the {unit}", f'"<name> ({interval})" or "<name> ({point})"'
    else:
        what, examples = unit, f'"{interval}" or "{point}"'
    sentences = [f"Answer with the {what} of each event, one per line, such as {examples}."]
    if in_steps:
        sentences.append(f'The end is excluded, so "{interval}" are the steps 1 and 2.')
    if has_several_channels(task) and not task.named_events:
        sentences.append(f'If an event is only on some channels, name them first, such as "<channel>: {interval}".')
    sentences.append(f'If there are none, answer "{NO_EVENTS}".')
    return " ".join(sentences)


def reply_line(target: str, markers: dict[str, str], settings: OptionSettings) -> str:
    """Return the reply for one target label: its marker, or its marker with the separator and its name."""
    if settings.reply_format is OptionReplyFormat.MARKER:
        return markers[target]
    return f"{_marker_with_separator(markers[target], settings.marker_separator)} {target}"
