"""Numbered questions are separated from answers in the OpenSQA training files."""

from dataclasses import dataclass
import re

from timenet.errors import TimeNetConnectorError


# Both "1. Question:" and "Question 1:" are used. Some numbered requests are imperatives.
_QUESTION = re.compile(r"^(?:(\d+)[.)]|(?:Question|Q)\s*(\d+)[.:])\s*", re.IGNORECASE)
_Q_LABEL = re.compile(r"^(?:Question|Q)\s*(\d*):\s*", re.IGNORECASE)
_ANSWER = re.compile(r"^(?:Answer|A)\s*(\d*)[.:]\s*", re.IGNORECASE)
_NUMBER = re.compile(r"^(\d+)\.\s+")
_HEADING = re.compile(r"(?:\d+\.|(?:Question|Answer|Q|A)\s*\d*:)", re.IGNORECASE)
_END = re.compile(r"""[.!?]["'”\u2019)]*$""")
_CONTEXT = re.compile(
    r"\b(?:narrat(?:ions?|ives?|ed|ing|es?)|summar(?:y|ies)|captions?|"
    r"(?:provided|given) (?:features|context|description)|"
    r"(?:user['\u2019]s|event|activity|subject['\u2019]s|participant['\u2019]s) descriptions?|"
    r"features (?:described|provided|mentioned)|"
    r"(?:mentioned|described|highlighted|stated|indicated|noted|reported|outlined) in the (?:features|description))\b",
    re.IGNORECASE,
)
# The v2 generator computed these features across the three axes of each reading.
_V2_FEATURE = re.compile(
    r"\b(?:ffts?|fourier|spectr(?:al|um|a)|frequency[- ]domain|frequency components?|"
    r"variances?|medians?|minim(?:a|ums?)|maxim(?:a|ums?)|min|max|extrema)\b",
    re.IGNORECASE,
)


@dataclass(frozen=True, slots=True)
class Pair:
    """The original position is kept when other pairs are excluded."""

    position: int
    question: str
    answer: str

    @property
    def refers_to_context(self) -> bool:
        """Whether the question or answer mentions text omitted from the prompt."""
        return self._mentions(_CONTEXT)

    @property
    def refers_to_miscomputed_feature(self) -> bool:
        """Whether the pair mentions a feature computed on the wrong axis in v2."""
        return self._mentions(_V2_FEATURE)

    def _mentions(self, pattern: re.Pattern[str]) -> bool:
        return bool(pattern.search(self.question) or pattern.search(self.answer))


def _lines(text: str) -> list[str]:
    lines: list[str] = []
    for raw in text.splitlines():
        if not raw.strip() or raw.strip() == "---":
            continue
        line = raw.strip().removeprefix("-").removeprefix(">").strip("* ")
        line = line.replace("**:", ":").replace(":**", ":")
        # A heading on its own line is joined to its text.
        if lines and _HEADING.fullmatch(lines[-1]) and not _QUESTION.match(line):
            lines[-1] += " " + line
        else:
            lines.append(line)
    return lines


def _pair(question: str, answer: str, position: int, location: str) -> Pair:
    heading = _QUESTION.match(question)
    if not heading:
        raise TimeNetConnectorError(f"{location}: expected question {position}")
    number = int(heading[1] or heading[2])
    question = question[heading.end() :].strip("* ")
    prefix = _Q_LABEL.match(question)
    if prefix:
        if prefix[1] and int(prefix[1]) != position:
            raise TimeNetConnectorError(f"{location}: mismatched question {position}")
        question = question[prefix.end() :].strip("* ")

    # An answer can repeat the question number or take the next number in the list.
    label = _NUMBER.match(answer)
    if label:
        answer = answer[label.end() :].strip("* ")
        repeated = number == position == int(label[1])
        sequential = number == 2 * position - 1 and int(label[1]) == 2 * position and _ANSWER.match(answer) is not None
        if not repeated and not sequential:
            raise TimeNetConnectorError(f"{location}: conflicting number at pair {position}")
    elif number != position:
        raise TimeNetConnectorError(f"{location}: question {position} numbered {number}")
    answer = answer.removeprefix("a. ").strip("* ")
    marker = _ANSWER.match(answer)
    if marker:
        if marker[1] and int(marker[1]) != position:
            raise TimeNetConnectorError(f"{location}: mismatched answer {position}")
        answer = answer[marker.end() :].strip("* ")
    if not question or not _END.search(answer) or not any(c.isalpha() for c in answer):
        raise TimeNetConnectorError(f"{location}: incomplete pair {position}")
    if _QUESTION.match(answer) or _Q_LABEL.match(answer) or _ANSWER.match(question):
        raise TimeNetConnectorError(f"{location}: unexpected heading at pair {position}")
    return Pair(position, question, answer)


def parse_pairs(text: str, *, maximum: int, location: str, truncated: bool = False) -> list[Pair]:
    """The final block is omitted only on rows marked as truncated in the pinned release.

    Returns:
        The complete pairs in source order.

    Raises:
        TimeNetConnectorError: If the list is incomplete or a boundary is ambiguous.
    """
    lines = _lines(text)
    if truncated:
        lines = lines[: (len(lines) - 1) // 2 * 2]
    if not lines or len(lines) % 2 or len(lines) > 2 * maximum:
        raise TimeNetConnectorError(f"{location}: unexpected question list with {len(lines)} lines")
    return [_pair(lines[i], lines[i + 1], i // 2 + 1, location) for i in range(0, len(lines), 2)]
