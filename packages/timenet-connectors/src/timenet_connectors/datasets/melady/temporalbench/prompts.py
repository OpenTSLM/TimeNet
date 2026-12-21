"""Split the authors' prompts into the data that they serialize and the text around it.

The connector keeps four things from a prompt. It checks each data block against the stored series. It keeps the
context sections (background, definitions, the event and the field meanings) as annotations. It turns the task section
of a T1 prompt into the instructions of each T1 question. It keeps the whole prompt, with each data block replaced by
``<input data>``, as the task's ``source_prompt`` annotation.
"""

from collections.abc import Mapping
from dataclasses import dataclass, field
import json
import re
from typing import Any

from timenet.errors import TimeNetConnectorError
from timenet_connectors.datasets.melady.temporalbench.rows import SourceDataset, SourceRow, Tier


INPUT_DATA_PLACEHOLDER = "<input data>"
"""Stands for a data block in a stored prompt, so that equal prompts of different windows are stored once."""

# A data block follows an "Input ...:" line, or "history = " or "future_covariates = " at the start of a line. In the
# Causal Chambers T2 and T4 prompts, an "Input:" line of its own comes before the two named blocks.
_DATA_BLOCK_LABEL = re.compile(r"^(?:Input[^\n]*:\n|history = |future_covariates = )", re.MULTILINE)
# A field meaning names its field in double quotes, or in backticks in the Causal Chambers prompts.
_FIELD_MEANING_LINE = re.compile(r'^- (?:"(?P<quoted>[^"]+)"|`(?P<ticked>[^`]+)`): (?P<meaning>.+)$')
# A T1 question line, such as: 1) Trend: {"upward", "downward", "constant"}
_T1_QUESTION_LINE = re.compile(r"^\d+\) (?P<name>\w+): \{(?P<options>[^}]*)\}\s*$")
_QUOTED_OPTION = re.compile(r'"([^"]*)"')

_HEADERLESS = None
"""Marks a section of a layout that has no header line."""

_SECTION_HEADERS: Mapping[tuple[SourceDataset, Tier], tuple[str | None, ...]] = {
    ("PSML", "T1"): ("Task:", "Questions (choose EXACTLY one per line):", "Input (JSON):", "Output (JSON only):"),
    ("PSML", "T2"): ("Task:", "Multiple-choice questions:", "Input (JSON):", "Output format (JSON):", "Constraints:"),
    ("PSML", "T3"): (
        "Background:",
        "Definitions:",
        "Input (JSON arrays; NaN as null):",
        "Questions:",
        "Output format (JSON only):",
        "Constraints:",
    ),
    # The framing paragraph and the event bullets come first, without headers.
    ("PSML", "T4"): (
        _HEADERLESS,
        _HEADERLESS,
        "Field meanings:",
        "Task:",
        "Multiple-choice questions (MCQ):",
        "Input (JSON):",
        "Output format (JSON):",
        "Constraints:",
    ),
    ("causal_chambers", "T1"): (
        "Task:",
        "Questions:",
        "Input (JSON array of {timestamp,value}):",
        "Output (JSON only):",
    ),
    ("causal_chambers", "T2"): ("Task:", "Multiple-choice questions:", "Input:", "Output (JSON only):"),
    ("causal_chambers", "T3"): (
        "Background:",
        "Field meanings:",
        "Task:",
        "Input (JSON):",
        "Questions:",
        "Output format (JSON only):",
        "Constraints:",
    ),
    ("causal_chambers", "T4"): (
        "Wind-tunnel forecasting context:",
        "Task:",
        "Multiple-choice questions:",
        "Input:",
        "Output (JSON only):",
    ),
    ("freshretailnet", "T1"): (
        "Task:",
        "Questions (pick EXACTLY one option for each):",
        "Input (JSON):",
        "Output (JSON only):",
    ),
    ("freshretailnet", "T2"): (
        "Task:",
        "Multiple-choice questions:",
        "Input (JSON):",
        "Output format (JSON):",
        "Constraints:",
    ),
    ("freshretailnet", "T3"): (
        "Background:",
        "Field meanings:",
        "Task:",
        "Input (JSON):",
        "Questions:",
        "Output format (JSON only):",
        "Constraints:",
    ),
    ("freshretailnet", "T4"): (
        "Background:",
        "Upcoming event (context):",
        "Field meanings:",
        "Task:",
        "Multiple-choice questions:",
        "Input (JSON):",
        "Output format (JSON):",
        "Constraints:",
    ),
}
"""The header line of each section of a prompt, by source and tier. Sections are separated by blank lines. A prompt
must have exactly these sections, so that a blank line or a paragraph that a changed release adds cannot cut a context
section short unnoticed."""


@dataclass(frozen=True)
class _T1Instructions:
    """The task section of a source's T1 prompts, and the instructions that each of its questions gets."""

    published: str
    """The section's text after its header, with ``{length}`` for the history length."""
    adapted: str
    """The instructions for one question, with ``{length}`` for the history length."""


_T1_INSTRUCTIONS: Mapping[SourceDataset, _T1Instructions] = {
    "PSML": _T1Instructions(
        published=(
            "- Based on the arrays (length={length}), answer FOUR multiple-choice questions about the main series.\n"
            "- Do not use any external knowledge. Output JSON only."
        ),
        adapted=(
            "Task:\n"
            "- Based on the arrays (length={length}), answer the multiple-choice question about the main series.\n"
            "- Do not use any external knowledge."
        ),
    ),
    "causal_chambers": _T1Instructions(
        published=(
            "- Based on the pressure_downwind history (length = {length}), answer the following multiple-choice "
            "questions.\n"
            "- Use only the provided data; treat NaN as missing."
        ),
        adapted=(
            "Task:\n"
            "- Based on the pressure_downwind history (length = {length}), answer the multiple-choice question.\n"
            "- Use only the provided data; treat NaN as missing."
        ),
    ),
    "freshretailnet": _T1Instructions(
        published=(
            "- Based on the following arrays (length={length}), answer FOUR multiple-choice questions about the main "
            "series.\n"
            "- Do not use any external knowledge. Output only the JSON object."
        ),
        adapted=(
            "Task:\n"
            "- Based on the arrays (length={length}), answer the multiple-choice question about the main series.\n"
            "- Do not use any external knowledge."
        ),
    ),
}
"""How each source's T1 task section becomes the instructions of one question. The adapted text asks one question
instead of four, drops the output format, which a renderer gives, and drops "following", because a renderer shows the
data before the question."""


@dataclass(frozen=True)
class SplitPrompt:
    """A row's prompt with its data blocks taken out and its sections checked against the layout of its tier."""

    row_id: str
    source: SourceDataset
    tier: Tier
    data_blocks: tuple[Any, ...]
    """The decoded JSON of each data block, in prompt order."""
    text: str
    """The prompt with each data block replaced by :data:`INPUT_DATA_PLACEHOLDER`."""

    @property
    def sections(self) -> list[str]:
        """The parts of :attr:`text` between blank lines."""
        return self.text.strip("\n").split("\n\n")

    def section_body(self, header: str) -> str:
        """Return the text of the section with this header line, without the header.

        Args:
            header: A header of the prompt's layout, such as ``Background:``.

        Returns:
            The section's text after its header line.

        Raises:
            TimeNetConnectorError: If the section is empty.
        """
        body = next(section for section in self.sections if section.partition("\n")[0] == header).partition("\n")[2]
        if not body.strip():
            raise TimeNetConnectorError(f"row {self.row_id}: the {header!r} section is empty")
        return body


@dataclass(frozen=True)
class PromptContext:
    """The context sections of a prompt, each without its header line."""

    background: str | None = None
    definitions: str | None = None
    event: str | None = None
    """The event in the forecast horizon: PSML and FreshRetailNet T4."""
    forecasting_context: str | None = None
    """The Causal Chambers T4 context: the target, the window lengths, the control change, and a history summary."""
    field_meanings: dict[str, str] = field(default_factory=dict)
    """The meaning of each field, by the field's key."""


@dataclass(frozen=True)
class T1Question:
    """One T1 question: a property of the main series and its options."""

    name: str
    """The property as the prompt names it, such as ``Trend``."""
    options: tuple[str, ...]

    @property
    def label_key(self) -> str:
        """The key of the question's answer in the row's ``labels``, such as ``trend``."""
        return self.name.lower()


def split_prompt(row: SourceRow) -> SplitPrompt:
    """Take each data block out of a row's prompt and check its sections against the layout of its tier.

    Args:
        row: The published row.

    Returns:
        The decoded blocks and the prompt with a placeholder for each.

    Raises:
        TimeNetConnectorError: If a data block is not JSON or repeats a key, the prompt has none, or its sections
            differ from the layout of its tier.
    """
    blocks: list[Any] = []
    pieces: list[str] = []
    position = 0
    for label in _DATA_BLOCK_LABEL.finditer(row.prompt):
        start = label.end()
        # Skip a label inside a block that is already decoded, and an "Input:" line that a named block follows.
        if start < position or row.prompt[start : start + 1] not in {"{", "["}:
            continue
        try:
            value, end = _JSON_DECODER.raw_decode(row.prompt, start)
        except ValueError as exc:
            raise TimeNetConnectorError(
                f"row {row.id}: the data block at character {start} is not JSON: {exc}"
            ) from exc
        blocks.append(value)
        pieces += [row.prompt[position:start], INPUT_DATA_PLACEHOLDER]
        position = end
    if not blocks:
        raise TimeNetConnectorError(f"row {row.id}: the prompt has no data block")
    pieces.append(row.prompt[position:])
    prompt = SplitPrompt(
        row_id=row.id, source=row.source_dataset, tier=row.tier, data_blocks=tuple(blocks), text="".join(pieces)
    )
    _check_section_headers(prompt)
    return prompt


def read_context(prompt: SplitPrompt) -> PromptContext:
    """Read the context sections of a prompt. T1 and T2 prompts have none.

    Args:
        prompt: The row's prompt without its data.

    Returns:
        The context sections.
    """
    if prompt.tier in {"T1", "T2"}:
        return PromptContext()
    if prompt.source == "PSML" and prompt.tier == "T3":
        return PromptContext(
            background=prompt.section_body("Background:"), definitions=prompt.section_body("Definitions:")
        )
    if prompt.source == "PSML":
        framing, event = prompt.sections[:2]
        return PromptContext(background=framing, event=event, field_meanings=_read_field_meanings(prompt))
    if prompt.tier == "T3":
        return PromptContext(background=prompt.section_body("Background:"), field_meanings=_read_field_meanings(prompt))
    if prompt.source == "causal_chambers":
        return PromptContext(forecasting_context=prompt.section_body("Wind-tunnel forecasting context:"))
    return PromptContext(
        background=prompt.section_body("Background:"),
        event=prompt.section_body("Upcoming event (context):"),
        field_meanings=_read_field_meanings(prompt),
    )


def read_t1_questions(prompt: SplitPrompt) -> list[T1Question]:
    """Read the questions of a T1 prompt, in prompt order.

    Args:
        prompt: The T1 prompt without its data.

    Returns:
        Each question with its options.

    Raises:
        TimeNetConnectorError: If a line of the questions section is not a question.
    """
    questions = []
    for line in prompt.sections[1].split("\n")[1:]:
        match = _T1_QUESTION_LINE.fullmatch(line)
        if match is None:
            raise TimeNetConnectorError(f"row {prompt.row_id}: {line!r} is not a T1 question")
        options = tuple(_QUOTED_OPTION.findall(match["options"]))
        if ", ".join(f'"{option}"' for option in options) != match["options"].strip():
            raise TimeNetConnectorError(f"row {prompt.row_id}: cannot read the options of {line!r}")
        questions.append(T1Question(name=match["name"], options=options))
    return questions


def read_t1_instructions(prompt: SplitPrompt, history_length: int) -> str:
    """Return the instructions that each question of a T1 prompt gets, adapted from the prompt's task section.

    Args:
        prompt: The T1 prompt without its data.
        history_length: The number of history steps, which the task section states.

    Returns:
        The task section, rewritten to ask one question.

    Raises:
        TimeNetConnectorError: If the task section is not the published one for the prompt's source and length.
    """
    instructions = _T1_INSTRUCTIONS[prompt.source]
    if prompt.section_body("Task:") != instructions.published.format(length=history_length):
        raise TimeNetConnectorError(
            f"row {prompt.row_id}: the task section differs from the published one for {history_length} steps"
        )
    return instructions.adapted.format(length=history_length)


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    """Build a JSON object, refusing a key that appears twice, which the default decoder would silently overwrite.

    Returns:
        The object.

    Raises:
        ValueError: If a key appears twice.
    """
    decoded: dict[str, Any] = {}
    for key, value in pairs:
        if key in decoded:
            raise ValueError(f"the key {key!r} appears twice")
        decoded[key] = value
    return decoded


_JSON_DECODER = json.JSONDecoder(object_pairs_hook=_reject_duplicate_keys)


def _check_section_headers(prompt: SplitPrompt) -> None:
    """Check that the sections of a prompt have the headers of its layout, in order.

    Raises:
        TimeNetConnectorError: If the prompt has other sections, or a headerless section of PSML T4 is not the framing
            paragraph or the event bullets.
    """
    headers = _SECTION_HEADERS[prompt.source, prompt.tier]
    sections = prompt.sections
    found = [section.partition("\n")[0] for section in sections]
    if len(found) != len(headers) or any(
        header is not _HEADERLESS and header != line for header, line in zip(headers, found, strict=False)
    ):
        raise TimeNetConnectorError(
            f"row {prompt.row_id}: expected the sections {list(headers)}, found {found}. A changed layout needs a "
            "change to the connector's layouts"
        )
    if prompt.source == "PSML" and prompt.tier == "T4":
        framing, event = sections[:2]
        if framing.startswith("- ") or "\n" in framing:
            raise TimeNetConnectorError(f"row {prompt.row_id}: the first section is not the framing paragraph")
        if not all(line.startswith("- ") for line in event.split("\n")):
            raise TimeNetConnectorError(f"row {prompt.row_id}: the second section is not the event bullets")


def _read_field_meanings(prompt: SplitPrompt) -> dict[str, str]:
    """Return the meaning of each field in the ``Field meanings:`` section, by the field's key.

    Raises:
        TimeNetConnectorError: If a line of the section is not a field meaning, or names a field twice.
    """
    meanings: dict[str, str] = {}
    for line in prompt.section_body("Field meanings:").split("\n"):
        match = _FIELD_MEANING_LINE.fullmatch(line)
        if match is None:
            raise TimeNetConnectorError(f"row {prompt.row_id}: {line!r} is not a field meaning")
        key = match["quoted"] or match["ticked"]
        if key in meanings:
            raise TimeNetConnectorError(f"row {prompt.row_id}: the field meanings name {key!r} twice")
        meanings[key] = match["meaning"]
    return meanings
