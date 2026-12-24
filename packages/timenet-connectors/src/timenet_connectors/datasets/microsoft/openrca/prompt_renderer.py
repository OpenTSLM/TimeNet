"""OpenRCA prompts for agents with access to the daily recording."""

from typing_extensions import override

from timenet.errors import TimeFValidationError
from timenet.prompts.formatting import render_annotation_line, target_prompt
from timenet.prompts.render import PromptBuilder, PromptRenderer, RenderContext
from timenet.prompts.views import AnswerInputView, TaskInputView, TaskTargetView


class OpenRCAPromptRenderer(PromptRenderer):
    """Renders OpenRCA questions for agents that query the telemetry with a tool."""

    @override
    def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
        """Renders the question with its context, table names, allowed answers and answer format.

        Returns:
            The input without inline telemetry.

        Raises:
            TimeFValidationError: If the question or its recording context is missing.
        """
        if not isinstance(task, AnswerInputView) or not task.prompt or len(task.input_records) != 1:
            raise TimeFValidationError("OpenRCA requires one question and one daily recording")
        record = task.input_records[0]
        facts = {annotation.key: annotation for annotation in record.annotations}
        required = {"deployment", "timezone", "system_notes", "components", "reasons", "incident_window"}
        if not record.sources or not required.issubset(facts):
            raise TimeFValidationError(
                "OpenRCA requires daily tables, system notes, an incident window and candidate lists"
            )
        prompt = PromptBuilder().add_text(
            "Investigate the incident using the daily recording.",
            render_annotation_line(facts["deployment"]),
            render_annotation_line(facts["timezone"]),
            "Use iter_telemetry(record, table) for daily baselines and add window=incident_window "
            "for the incident, including its final second.",
            "The tool yields Arrow tables. Filter a metric by passing its identifiers as keyword arguments. "
            "Times in unix_us are Unix microseconds.",
            "Available tables: " + ", ".join(source.name for source in record.sources),
            "",
            render_annotation_line(facts["system_notes"]),
            "",
            "Allowed " + render_annotation_line(facts["components"]),
            "Allowed " + render_annotation_line(facts["reasons"]),
        )
        if "topology" in facts:
            prompt.add_text("", render_annotation_line(facts["topology"]))
        return prompt.add_text(
            "",
            task.prompt,
            "",
            'Return only a JSON object with one entry per root cause, numbered "1", "2" and so on.',
            "Each entry must be an object. Include only the requested keys in this order:",
            '"root cause occurrence datetime" (local YYYY-MM-DD HH:MM:SS),',
            '"root cause component" (an allowed component),',
            '"root cause reason" (an allowed reason).',
        )

    @override
    def render_target_prompt(self, task: TaskTargetView, ctx: RenderContext) -> PromptBuilder:
        """Renders the reference answer as JSON."""
        return target_prompt(task)
