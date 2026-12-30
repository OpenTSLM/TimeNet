"""The claims of a SLIP caption that the samples support are read and written as questions with answers."""

from abc import ABC, abstractmethod
from collections.abc import Sequence
from dataclasses import dataclass
import re

from typing_extensions import override

from timenet.errors import TimeNetConnectorError


_STATISTICS = re.compile(
    r"The statistics summary of the time series: mean is (-?\d+(?:\.\d+)?), std is (\d+(?:\.\d+)?), "
    r"min is (-?\d+(?:\.\d+)?) at position (\d+), max is (-?\d+(?:\.\d+)?) at position (\d+)"
)
_TREND = re.compile(r"the readings also has a trend of (increase|decrease) from (\d+) to (\d+)", re.IGNORECASE)
# The generator of the captions estimates these features with a fixed window or a forced period.
# As a result, a clean sine wave has "high noise" and a straight line has "no trend".
_UNRELIABLE = re.compile(
    r"the readings has (?:high|moderate|low|almost no) noise"
    r"|the readings has no trend"
    r"|The series shows a long cycle with a period of about (?:360|480|720|1440) steps"
    r"|There is no clear repeating cycle"
    r"|No strong repeating cycle is visible",
    re.IGNORECASE,
)
_CONTEXT = ("Combined with above information,", "From above information,", "The subject ")
_FEATURE_SEPARATOR = re.compile(r", (?=the readings|The statistics summary|No strong|There is|The series shows)")


class Claim(ABC):
    """One feature of a channel, as a question and its answer."""

    @abstractmethod
    def question(self) -> str:
        """The question does not contain any part of the answer."""

    @abstractmethod
    def answer(self) -> str:
        """The answer is a complete sentence."""


@dataclass(frozen=True, slots=True)
class SummaryStatistics(Claim):
    """The statistics of all samples of a channel, with the two decimals of the caption."""

    mean: str
    standard_deviation: str
    minimum: str
    minimum_position: str
    maximum: str
    maximum_position: str

    @override
    def question(self) -> str:
        # Several samples can have the same extreme value, so only one position is requested.
        return (
            "Estimate the mean, population standard deviation, minimum and maximum. "
            "Report each to two decimal places. Give one sample position for the minimum and one for the maximum."
        )

    @override
    def answer(self) -> str:
        return (
            f"The mean is {_without_negative_zero(self.mean)} "
            f"and the standard deviation is {self.standard_deviation}. "
            f"The minimum is {_without_negative_zero(self.minimum)} at sample {self.minimum_position} "
            f"and the maximum is {_without_negative_zero(self.maximum)} at sample {self.maximum_position}."
        )


@dataclass(frozen=True, slots=True)
class LinearTrend(Claim):
    """The sign of the slope of a line that is fitted to an interval. Both ends belong to the interval."""

    is_upward: bool
    first_position: str
    last_position: str

    @override
    def question(self) -> str:
        # The question gives the interval, because a caption does not state the full extent of a trend.
        return (
            f"Is the linear trend from sample {self.first_position} to sample {self.last_position} upward or downward?"
        )

    @override
    def answer(self) -> str:
        direction = "upward" if self.is_upward else "downward"
        return f"The linear trend from sample {self.first_position} to sample {self.last_position} is {direction}."


def _without_negative_zero(number: str) -> str:
    return number if number.strip("-0.") else number.removeprefix("-")


def _reliable_claims(feature: str, location: str) -> list[Claim]:
    if match := _STATISTICS.fullmatch(feature):
        return [SummaryStatistics(*match.groups())]
    if match := _TREND.fullmatch(feature):
        return [LinearTrend(match[1].lower() == "increase", match[2], match[3])]
    if _UNRELIABLE.fullmatch(feature):
        return []
    raise TimeNetConnectorError(f"{location}: unknown feature in caption0: {feature!r}")


def read_reliable_claims_by_channel(caption: str, signal_names: Sequence[str], location: str) -> dict[str, list[Claim]]:
    """The claims are kept in the order of the caption. Noise, cycles and "no trend" are left out.

    Args:
        caption: The first caption of a window.
        signal_names: The names of all signals of the window. A caption of a window with several
            signals names the signal of each claim.
        location: The source row of the window, for error messages.

    Returns:
        The claims about each described channel. Empty if the caption has no reliable claim.

    Raises:
        TimeNetConnectorError: If the caption has an unknown feature, or describes an unknown channel.
    """
    # The first sentence describes the source. A decimal point does not end a sentence.
    normalized = " ".join(caption.replace("\ufffc", "").split())
    _, *sentences = re.split(r"\.(?!\d)", normalized)
    channel = signal_names[0] if len(signal_names) == 1 else ""
    claims: dict[str, list[Claim]] = {}
    for part in sentences:
        sentence = part.strip().rstrip(",")
        if not sentence or sentence.startswith(_CONTEXT):
            continue
        if sentence.startswith("For "):
            heading, _, sentence = sentence.partition(", ")
            channel = heading.removeprefix("For ")
        if channel not in signal_names:
            raise TimeNetConnectorError(f"{location}: caption0 describes the unknown channel {channel!r}")
        for feature in _FEATURE_SEPARATOR.split(sentence):
            for claim in _reliable_claims(feature, location):
                claims.setdefault(channel, []).append(claim)
    return claims
