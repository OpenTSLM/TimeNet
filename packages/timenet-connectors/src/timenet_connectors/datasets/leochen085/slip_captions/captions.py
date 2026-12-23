"""The signal descriptions in SLIP caption0 are separated from the source and subject descriptions."""

import re

from timenet.errors import TimeNetConnectorError


_STATISTICS = re.compile(
    r"The statistics summary of the time series: mean is (-?\d+(?:\.\d+)?), std is (\d+(?:\.\d+)?), "
    r"min is (-?\d+(?:\.\d+)?) at position (\d+), max is (-?\d+(?:\.\d+)?) at position (\d+)"
)
_TREND = re.compile(r"[Tt]he readings also has a trend of (increase|decrease) from (\d+) to (\d+)")
_NOISE = re.compile(r"[Tt]he readings has (high|moderate|low|almost no) noise")
_CYCLE = re.compile(r"The series shows a long cycle with a period of about (?:360|480|720|1440) steps")
_CONTEXT = ("Combined with above information,", "From above information,", "The subject ")
_CLAUSE = re.compile(r", (?=the readings|The statistics summary|No strong|There is|The series shows)")


def _feature(text: str, record_id: str) -> str:
    if match := _STATISTICS.fullmatch(text):
        mean, std, minimum, low, maximum, high = match.groups()
        return (
            f"The mean is {mean} and the standard deviation is {std}. "
            f"The minimum is {minimum} at sample {low} and the maximum is {maximum} at sample {high}."
        )
    if match := _TREND.fullmatch(text):
        direction = "trends upward" if match[1] == "increase" else "trends downward"
        return f"The signal {direction} from sample {match[2]} to sample {match[3]}."
    if text.lower() == "the readings has no trend":
        return "The signal shows no clear trend."
    if match := _NOISE.fullmatch(text):
        return f"There is {match[1]} noise."
    if _CYCLE.fullmatch(text):
        return "A repeating pattern was detected."
    if text in {"There is no clear repeating cycle", "No strong repeating cycle is visible"}:
        return "No clear repeating pattern was detected."
    raise TimeNetConnectorError(f"{record_id}: unknown SLIP feature in caption0: {text!r}")


def signal_caption(text: str, record_id: str) -> str:
    """Signal features are rendered in source order. Statistics and trend bounds are kept verbatim.

    Returns:
        One answer with a separate paragraph for each described channel.

    Raises:
        TimeNetConnectorError: If the caption has no signal description or an unknown feature.
    """
    # The first sentence describes the dataset. Decimal points are part of the numbers.
    normalized = " ".join(text.replace("\ufffc", "").split())
    _, *sentences = re.split(r"\.(?!\d)", normalized)
    paragraphs: list[str] = []
    for part_text in sentences:
        sentence = part_text.strip().rstrip(",")
        if not sentence or sentence.startswith(_CONTEXT):
            continue
        heading = ""
        if sentence.startswith("For "):
            heading, _, sentence = sentence.partition(", ")
        features = " ".join(_feature(part, record_id) for part in _CLAUSE.split(sentence))
        if heading:
            paragraphs.append(f"{heading}, {features[0].lower()}{features[1:]}")
        elif paragraphs:
            paragraphs[-1] += f" {features}"
        else:
            paragraphs.append(features)
    if not paragraphs:
        raise TimeNetConnectorError(f"{record_id}: caption0 has no SLIP signal features")
    return "\n".join(paragraphs)
