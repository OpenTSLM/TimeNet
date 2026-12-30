"""Parse SLIP captions and check trend directions against the recorded samples."""

from abc import ABC, abstractmethod
from collections.abc import Mapping
from dataclasses import dataclass
from math import sqrt
import re

import numpy as np
from scipy.stats import rankdata
from typing_extensions import override

from timenet.dataset import Signal
from timenet.errors import TimeNetConnectorError


_TREND_THRESHOLD = 1.96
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
    """A signal feature that can be expressed as a question and answer."""

    @abstractmethod
    def question(self) -> str:
        """Ask about the feature without revealing its value."""

    @abstractmethod
    def answer(self) -> str:
        """Describe the feature using the values in the caption."""


@dataclass(frozen=True, slots=True)
class SummaryStatistics(Claim):
    """Channel statistics and extreme sample positions reported in the caption."""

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
    """The direction of a fitted line over an inclusive sample interval."""

    is_upward: bool
    first_position: int
    last_position: int

    def is_supported(self, samples: np.ndarray, location: str) -> bool:
        """Check whether the samples support the caption's trend direction.

        A single spike can reverse the fitted slope. Prefer the direction of
        the sample ranks when it is clear. Otherwise require a clear linear trend.

        Returns:
            Whether to keep the direction reported in the caption.

        Raises:
            TimeNetConnectorError: If the interval is invalid or its fitted slope disagrees with the caption.
        """
        start, end = self.first_position, self.last_position
        if start < 0 or end >= len(samples) or end <= start + 1:
            raise TimeNetConnectorError(
                f"{location}: invalid trend interval {start} to {end} for {len(samples)} samples"
            )
        values = samples[start : end + 1]
        if not np.isfinite(values).all() or np.ptp(values) == 0:
            raise TimeNetConnectorError(f"{location}: cannot fit a trend to samples {start} to {end}")
        positions = np.arange(len(values))
        pearson, spearman = np.corrcoef([positions, values, rankdata(values)])[0, 1:]
        if pearson == 0 or (pearson > 0) != self.is_upward:
            raise TimeNetConnectorError(f"{location}: caption disagrees with the fitted slope from {start} to {end}")
        # Express the two-sided t threshold of 1.96 in correlation units.
        cutoff = _TREND_THRESHOLD / sqrt(len(values) - 2 + _TREND_THRESHOLD**2)
        if abs(spearman) > cutoff:
            return bool((spearman > 0) == self.is_upward)
        return bool(abs(pearson) > cutoff)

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
        return [LinearTrend(match[1].lower() == "increase", int(match[2]), int(match[3]))]
    if _UNRELIABLE.fullmatch(feature):
        return []
    raise TimeNetConnectorError(f"{location}: unknown feature in caption0: {feature!r}")


def read_reliable_claims_by_channel(
    caption: str, signals: Mapping[str, Signal], location: str
) -> dict[str, list[Claim]]:
    """Extract supported statistics and trends by channel in caption order.

    Args:
        caption: The first caption of a window.
        signals: The window's signals keyed by channel name.
        location: The source row of the window, for error messages.

    Returns:
        The claims about each described channel. Empty if the caption has no reliable claim.

    Raises:
        TimeNetConnectorError: If a feature, channel or trend interval is invalid.
    """
    # The first sentence describes the source. A decimal point does not end a sentence.
    normalized = " ".join(caption.replace("\ufffc", "").split())
    _, *sentences = re.split(r"\.(?!\d)", normalized)
    channel = next(iter(signals)) if len(signals) == 1 else ""
    claims: dict[str, list[Claim]] = {}
    for part in sentences:
        sentence = part.strip().rstrip(",")
        if not sentence or sentence.startswith(_CONTEXT):
            continue
        if sentence.startswith("For "):
            heading, _, sentence = sentence.partition(", ")
            channel = heading.removeprefix("For ")
        if channel not in signals:
            raise TimeNetConnectorError(f"{location}: caption0 describes the unknown channel {channel!r}")
        for feature in _FEATURE_SEPARATOR.split(sentence):
            claims.setdefault(channel, []).extend(_reliable_claims(feature, location))

    retained: dict[str, list[Claim]] = {}
    for channel, items in claims.items():
        supported = items
        if any(isinstance(item, LinearTrend) for item in items):
            samples = signals[channel].to_numpy()
            supported = [
                item for item in items if not isinstance(item, LinearTrend) or item.is_supported(samples, location)
            ]
        if supported:
            retained[channel] = supported
    return retained
