"""Signal names and signal references of a stored ChatTS question.

A source question marks the position of each series with ``<ts><ts/>``. A stored question holds a
reference such as ``[s01]`` at each of these positions. The name in the reference is the name of
the signal in the recording.
"""

from collections.abc import Sequence
import re


SOURCE_MARKER = "<ts><ts/>"
_REFERENCE = re.compile(r"\[(s\d+)\]")


def signal_name_at_position(position: int) -> str:
    """Return the name of the signal at a zero-based position in its recording, such as ``s01``."""
    return f"s{position + 1:02d}"


def replace_source_markers_with_signal_references(source_question: str, signal_names: Sequence[str]) -> str:
    """Return the question with one reference in place of each source marker, in the order of the names."""
    texts = source_question.split(SOURCE_MARKER)
    references = [f"[{name}]" for name in signal_names]
    return texts[0] + "".join(reference + text for reference, text in zip(references, texts[1:], strict=True))


def split_question_at_signal_references(question: str) -> tuple[list[str], list[str]]:
    """Split a stored question at its references.

    Returns:
        The texts around the references, and the referenced signal names in their order. There is
        one more text than there are names.
    """
    parts = _REFERENCE.split(question)
    return parts[0::2], parts[1::2]
