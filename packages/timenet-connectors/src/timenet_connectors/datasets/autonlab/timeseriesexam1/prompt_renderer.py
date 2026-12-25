"""Render the original TimeSeriesExam prompt and variants of its worked example."""

# TimeSeriesExam prompt text, Copyright (c) 2024 moment-timeseries-foundation-model (MIT).

from dataclasses import dataclass
from enum import Enum
from typing import ClassVar

from typing_extensions import override

from timenet.errors import TimeFValidationError
from timenet.prompts.render import PromptBuilder, PromptRenderer, RenderContext
from timenet.prompts.views import AnswerInputView, ClassificationInputView, TaskInputView, TaskTargetView


# To keep scores comparable with the published baseline, we reproduce the original TimeSeriesExam
# authors' prompt verbatim, including whitespace and punctuation. Their baseline includes the worked example
# even when optional example signals are disabled.
#
# The test in tests/test_verify_against_original_tse_implementation.py
# runs the original TimeSeriesExam authors' TimeSeriesQADataset from tests/original_timeseriesexam.py
# (revision 384cf508) and checks that all 746 rendered prompts match the original queries verbatim.
_EXAMPLE_ANSWER_TEXT = "No autocorrelation"
_EXAMPLE_ANSWER = f"B) {_EXAMPLE_ANSWER_TEXT}"
_WORKED_EXAMPLE = (
    "        Here is an example question answer pair to help you understand the format better:\n"
    "\n"
    "        EXAMPLE QUESTION: \n"
    "        \n"
    "        What is the most likely autocorrelation at lag 1 for the given time series?\n"
    "        \n"
    "        Choose From Following Options: \n"
    "        \n"
    "        A) High positive autocorrelation\n"
    f"{_EXAMPLE_ANSWER}\n"
    "C) Negative autocorrelation\n"
    "Now, answer the question.\n"
    "\n"
    "        EXAMPLE RESPONSE: \n"
    "        \n"
    "        Based on the given time series, the data points appear to fluctuate randomly around the mean with no clear pattern of persistence or trend. This suggests that the time series does not exhibit a strong relationship between consecutive data points.\n"
    "\n"
    "Given the options:\n"
    "\n"
    "A) High positive autocorrelation\n"
    f"{_EXAMPLE_ANSWER}\n"
    "C) Negative autocorrelation\n"
    "\n"
    "The most likely autocorrelation at lag 1 for the given time series is:\n"
    "\n"
    f"{_EXAMPLE_ANSWER}\n"
    "        \n"
)
_FINAL_INSTRUCTION = "        Now, answer the given question and also explain your thought process: "


class ExamplePlacement(Enum):
    """Position of the worked example relative to the task's signals and question."""

    AFTER_QUESTION = "after_question"
    BEFORE_QUESTION = "before_question"
    BEFORE_SERIES = "before_series"
    OMITTED = "omitted"


@dataclass(frozen=True, kw_only=True)
class TimeSeriesExamPromptRenderer(PromptRenderer):
    """Render the published TimeSeriesExam question and its worked example for inference.

    The caller chooses how to describe the signals. The exam fixes the wording and the
    letters assigned to the options.
    """

    signal_renderer: PromptRenderer

    # A real question can offer the example's answer under a different letter.
    EXAMPLE_ANSWER_TEXT: ClassVar[str] = _EXAMPLE_ANSWER_TEXT
    EXAMPLE_ANSWER: ClassVar[str] = _EXAMPLE_ANSWER

    # All 746 questions use this instruction. Preserve the authors' wording and punctuation.
    FORMAT_HINT: ClassVar[str] = (
        "Please answer the question and provide the correct option letter, e.g., A), B), C), D), "
        "and option content at the end of your answer. All information need to answer the question "
        "is given. If you are unsure, please provide your best guess."
    )

    @classmethod
    def _question_with_options(cls, question: str, options: tuple[str, ...]) -> str:
        choices = "\n".join(f"{chr(65 + index)}) {text}" for index, text in enumerate(options))
        return (
            f"{question}\n        \n        Choose From Following Options: \n        \n        {choices}\n"
            f"{cls.FORMAT_HINT}. \n\n"
        )

    @classmethod
    def render_query(cls, question: str, options: tuple[str, ...]) -> str:
        """Return the authors' query without optional concepts, hints or example signals."""
        return cls._question_with_options(question, options) + _WORKED_EXAMPLE + _FINAL_INSTRUCTION

    def _assemble_prompt(self, signals: PromptBuilder, question: str, options: tuple[str, ...]) -> PromptBuilder:
        return signals.add_text(self.render_query(question, options))

    @override
    def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
        """Describe the signals and append the exam question exactly once.

        Returns:
            The model input in the published option order.

        Raises:
            TimeFValidationError: If the input is not a single-choice question.
        """
        if not isinstance(task, ClassificationInputView) or not task.prompt or task.label_set.multi_label:
            raise TimeFValidationError("TimeSeriesExam requires a single-choice question.")

        # Without a question or a label set, the signal renderer cannot repeat or shuffle the exam options.
        signals = AnswerInputView(
            scope=task.scope,
            input_records=task.input_records,
            dataset_annotations=task.dataset_annotations,
            prompt=None,
        )
        prompt = self.signal_renderer.render_input_prompt(signals, ctx)
        options = tuple(label.name for label in task.label_set.labels)
        return self._assemble_prompt(prompt, task.prompt, options)

    @override
    def render_target_prompt(self, task: TaskTargetView, ctx: RenderContext) -> PromptBuilder:
        """Leave the target empty because only the benchmark scorer needs the reference."""
        return PromptBuilder()


@dataclass(frozen=True, kw_only=True)
class TimeSeriesExamPlacementRenderer(TimeSeriesExamPromptRenderer):
    """Vary only the worked example while keeping the original task and final instruction."""

    example_placement: ExamplePlacement

    @override
    def _assemble_prompt(self, signals: PromptBuilder, question: str, options: tuple[str, ...]) -> PromptBuilder:
        if self.example_placement is ExamplePlacement.AFTER_QUESTION:
            return super()._assemble_prompt(signals, question, options)

        query = self._question_with_options(question, options) + _FINAL_INSTRUCTION
        if self.example_placement is ExamplePlacement.BEFORE_QUESTION:
            return signals.add_text(_WORKED_EXAMPLE + query)
        if self.example_placement is ExamplePlacement.BEFORE_SERIES:
            prompt = PromptBuilder().add_text(_WORKED_EXAMPLE)
            prompt += signals
            return prompt.add_text(query)
        if self.example_placement is ExamplePlacement.OMITTED:
            return signals.add_text(query)
        raise TimeFValidationError(f"Unknown example placement: {self.example_placement!r}")
