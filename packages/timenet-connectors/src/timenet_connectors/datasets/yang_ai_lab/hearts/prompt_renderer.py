"""Renderer that uses the answer formats of the original HEARTS benchmark."""

from collections.abc import Sequence
import dataclasses
from dataclasses import dataclass
import json
from pathlib import Path
from string import ascii_uppercase
from typing import Any, TypeVar

from pydantic import TypeAdapter
from pydantic.dataclasses import dataclass as validated_dataclass
from typing_extensions import override
import yaml

from timenet.errors import TimeFValidationError
from timenet.prompts.render import PromptBuilder, PromptRenderer, RenderContext
from timenet.prompts.views import (
    AnswerInputView,
    CandidateMatch,
    ClassificationInputView,
    RecordView,
    ScalarPredictionInputView,
    SpanTargetView,
    TaskInputView,
    TaskTargetView,
    TemporalLocalizationInputView,
    TimePointView,
    TSCorrespondenceInputView,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.records import US_PER_MINUTE


ItemT = TypeVar("ItemT")


@validated_dataclass(frozen=True)
class AnswerFormat:
    """The request of the benchmark for one kind of answer."""

    instruction: str
    """The text of the benchmark that describes the JSON reply."""
    keys: tuple[str, ...]
    """The keys of the JSON reply, in the order of the task's targets."""


# The benchmark has one answer format for each of these task types, so the format is found by the type of the view.
# Forecasting and editing tasks share the plain view.
_FORMAT_NAME_BY_VIEW_TYPE: dict[type[TaskInputView], str] = {
    TemporalLocalizationInputView: "meal_time",
    AnswerInputView: "altitude_ranking",
    TSCorrespondenceInputView: "pairing",
    TaskInputView: "glucose_readings",
}

# The labels of a yes-or-no question are stored as text. The benchmark expects JSON booleans.
_JSON_BOOLEANS = {"true": True, "false": False}


_ANSWER_FORMATS = TypeAdapter(dict[str, AnswerFormat]).validate_python(
    yaml.safe_load(Path(__file__).with_name("answer_formats.yaml").read_text(encoding="utf-8"))
)


@dataclass(frozen=True, kw_only=True)
class HeartsPromptRenderer(PromptRenderer):
    """Renders HEARTS tasks with the answer formats of the original benchmark.

    The prompt holds the signals as the given renderer describes them, then the question of the task,
    then the request of the benchmark for a JSON reply. The expected reply is that JSON.
    """

    signal_renderer: PromptRenderer

    @override
    def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
        """Writes the signals, the question, and the benchmark's answer format.

        Returns:
            The model input.

        Raises:
            TimeFValidationError: If the task has no question or no HEARTS answer format.
        """
        answer_format = _answer_format_of(task)
        if not task.prompt:
            raise TimeFValidationError("A HEARTS task needs a question.")
        # The question and the label set are withheld, so no options or answer instructions are added
        # by the signal renderer. A pairing task keeps its view, because the view holds the candidates.
        if isinstance(task, TSCorrespondenceInputView):
            signals: TaskInputView = dataclasses.replace(task, prompt=None)
        else:
            signals = AnswerInputView(
                scope=task.scope,
                input_records=task.input_records,
                dataset_annotations=task.dataset_annotations,
                prompt=None,
            )
        prompt = self.signal_renderer.render_input_prompt(signals, ctx)
        return prompt.add_text(task.prompt, answer_format.instruction)

    @override
    def render_target_prompt(self, task: TaskTargetView, ctx: RenderContext) -> PromptBuilder:
        """Writes the expected reply as the JSON that the benchmark asks for.

        Returns:
            The expected reply.
        """
        answer_format = _answer_format_of(task.input_view)
        return PromptBuilder().add_text(json.dumps(_reply(task, answer_format.keys)))


def _answer_format_of(view: TaskInputView) -> AnswerFormat:
    """Finds the answer format by the label set, the scalar target, or the task type.

    Returns:
        The answer format of the benchmark task.

    Raises:
        TimeFValidationError: If HEARTS has no answer format for the task.
    """
    if isinstance(view, ClassificationInputView):
        name = view.label_set.name
    elif isinstance(view, ScalarPredictionInputView):
        name = view.target_name
    else:
        name = _FORMAT_NAME_BY_VIEW_TYPE.get(type(view))
    if name not in _ANSWER_FORMATS:
        raise TimeFValidationError(
            f"HEARTS has no answer format named {name!r} for a {type(view).__name__}. "
            f"The known formats are {sorted(_ANSWER_FORMATS)}."
        )
    return _ANSWER_FORMATS[name]


def _reply(task: TaskTargetView, keys: tuple[str, ...]) -> Any:
    """Arranges the targets of the task as the benchmark's reply.

    Returns:
        The reply, ready to be written as JSON.

    Raises:
        TimeFValidationError: If the targets do not fit the answer format of the task type.
    """
    view, targets = task.input_view, task.targets
    if isinstance(view, ClassificationInputView):
        label = _only(task.text_targets_or_raise(), "label")
        return {_only(keys, "key"): _JSON_BOOLEANS.get(label, label)}
    if isinstance(view, ScalarPredictionInputView):
        return _scalar_reply(targets, keys)
    if isinstance(view, TemporalLocalizationInputView):
        target = _only(targets, "target")
        if not isinstance(target, SpanTargetView) or not isinstance(target.span, TimePointView):
            raise TimeFValidationError("The HEARTS meal time must be one point in time.")
        return {_only(keys, "key"): target.span.at_us / US_PER_MINUTE}
    if isinstance(view, TSCorrespondenceInputView):
        # The benchmark names the inputs A, B in their order, and the candidates by their numbers.
        matches = [target for target in targets if isinstance(target, CandidateMatch)]
        if len(matches) != len(targets):
            raise TimeFValidationError("A HEARTS pairing needs one candidate for each input.")
        pairing = {ascii_uppercase[position]: str(match.number) for position, match in enumerate(matches)}
        return {_only(keys, "key"): pairing}
    if isinstance(view, AnswerInputView):
        ranking = _only(task.text_targets_or_raise(), "answer")
        return {_only(keys, "key"): [name.strip() for name in ranking.split(",")]}
    record = _only(targets, "target")
    if not isinstance(record, RecordView):
        raise TimeFValidationError("The HEARTS glucose readings must be one record.")
    return _only(record.signals, "signal").scoped_signal.to_numpy().tolist()


def _scalar_reply(targets: Sequence[Any], keys: tuple[str, ...]) -> dict[str, Any]:
    """Divides the values evenly among the keys, in order.

    Returns:
        One number for each key, or one list for each key if a key has more than one value.

    Raises:
        TimeFValidationError: If the values cannot be divided evenly.
    """
    if not keys or not targets or len(targets) % len(keys):
        raise TimeFValidationError(f"{len(targets)} HEARTS values cannot be divided among the keys {list(keys)}.")
    size = len(targets) // len(keys)
    if size == 1:
        return dict(zip(keys, targets, strict=True))
    return {key: list(targets[position * size : (position + 1) * size]) for position, key in enumerate(keys)}


def _only(items: Sequence[ItemT], what: str) -> ItemT:
    """Takes the single item of a sequence.

    Returns:
        The item.

    Raises:
        TimeFValidationError: If the sequence does not hold exactly one item.
    """
    if len(items) != 1:
        raise TimeFValidationError(f"HEARTS expects one {what} here, found {len(items)}.")
    return items[0]
