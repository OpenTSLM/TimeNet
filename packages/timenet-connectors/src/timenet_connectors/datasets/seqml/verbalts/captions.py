"""Corrects the VerbalTS captions and keeps the order and the measurements of the templates."""

import re

from timenet.errors import TimeNetConnectorError


def _synthetic_phrases() -> dict[str, str]:
    phrases: dict[str, str] = {}
    for kind, name in (("linear", "linear"), ("quad", "quadratic"), ("exp", "exponential"), ("log", "logistic")):
        for direction, article in (("up", "an"), ("down", "a")):
            trend = f"Variable 1 has {article} {direction}ward {name} trend."
            phrases[f"The time series has a {kind} and {direction} trend."] = trend
            phrases[f"The trend is {kind} and {direction}."] = trend
            phrases[f"The trend type is {kind}.The trend direction is {direction}."] = trend
    for n in (0, 1, 2, 4):
        season = (
            "There is no seasonal component."
            if n == 0
            else f"The seasonal component completes {_cycles(n)} across the window."
        )
        phrases[f"The season cycle is {n}."] = season
        phrases[f"There is {n} season cycle."] = season
        phrases[f"There is a season of {n}."] = season
    for n in (16, 32, 64):
        frequency = f"The high-frequency component completes {n} cycles across the window."
        phrases[f"The high frequency component in the time series has the period equal to {n}."] = frequency
        phrases[f"There is a high frequency component with a period of {n}."] = frequency
        phrases[f"The time series has a high frequency signal of {n} frequencies."] = frequency
    for place, position in (("beginning", "At the beginning"), ("middle", "In the middle"), ("end", "At the end")):
        for shape in ("a single peak", "a sag", "double peaks"):
            verb = "are" if shape == "double peaks" else "is"
            local = f"{position}, there {verb} {shape}."
            phrases[f"The {place} part has {shape}."] = local
            phrases[f"{shape.capitalize()} at {place} area."] = local
            phrases[f"There {verb} {shape} at {place}."] = local
    for axis, relation in (
        ("x", "Variable 2 is variable 1 in reverse time order."),
        ("y", "Variable 2 is an inverted copy of variable 1 shifted down by about 0.06."),
    ):
        phrases[f"Flip the variable 1 along {axis}-axis can get variable 2."] = relation
        phrases[f"The variable 2 is the flip of variable 1 along {axis}-axis."] = relation
    for direction, when in (("forward", "earlier"), ("backward", "later")):
        for steps in range(20, 41):
            shift = f"Variable 2 is variable 1 shifted {steps} steps {when}, with wraparound."
            phrases[f"Shift the variable 1 {direction} of {steps} steps can get variable 2."] = shift
            phrases[f"The variable 2 is variable 1 shifted {steps} steps {direction} on the time axis."] = shift
    return phrases


def _cycles(n: int) -> str:
    return "one cycle" if n == 1 else f"{n} cycles"


_SYNTHETIC = _synthetic_phrases()
_TRENDS = {
    "the time series going up rapidly": "rises sharply",
    "the time series rise obviously": "rises sharply",
    "the time series has a sharp upward trend": "rises sharply",
    "the time series going down rapidly": "falls sharply",
    "the time series drop obviously": "falls sharply",
    "the time series has a sharp downward trend": "falls sharply",
    "the time series slowly rise": "rises slowly",
    "the time series has a slow upward trend": "rises slowly",
    "the values in the time series are slightly climbing": "rises slowly",
    "the time series slowly drop": "falls slowly",
    "the time series has a slow downward trend": "falls slowly",
    "the values in the time series are slightly decreasing": "falls slowly",
    "the trend direction is up": "rises",
    "the time series going upward": "rises",
    "the time series increases by time": "rises",
    "the trend direction is down": "falls",
    "the time series going downward": "falls",
    "the time series decreases by time": "falls",
    "the time series has no obvious trend direction": "shows no clear trend",
}
_FEATURE_COUNT = 6
_POSITIONS = {"At the beginning": "At the beginning", "At the middle": "In the middle", "At the end": "At the end"}
_ESCAPED_CHARACTER = re.compile(r"\\u([0-9a-fA-F]{4})")


def _measured_sentence(line: str) -> str:
    if match := re.fullmatch(r"The main season cycles is around ([1-9]) pi\.", line):
        cycles = _cycles(int(match[1]))
        return f"The strongest low-frequency component completes {cycles} across the window."
    if match := re.fullmatch(
        r"The distribution of the value in time series is (shifted to the negative|shifted to the positive|symmetrical), "
        r"and has (low|normal|high) kurtosis\.",
        line,
    ):
        skew = {
            "shifted to the negative": "negatively skewed",
            "shifted to the positive": "positively skewed",
            "symmetrical": "roughly symmetric",
        }
        return f"The distribution is {skew[match[1]]} with {match[2]} kurtosis."
    if match := re.fullmatch(r"For the ovearll shape, (.+)\.", line):
        return f"Overall, the fitted line {_TRENDS[match[1]]}."
    if match := re.fullmatch(r"(.+?): (?:there are (\d+) peaks, )?(.+)\.", line):
        sentence = f"{_POSITIONS[match[1]]}, the series {_TRENDS[match[3]]}"
        if match[2]:
            sentence += " and has one peak" if match[2] == "1" else f" and has {match[2]} peaks"
        return sentence + "."
    raise TimeNetConnectorError(f"Unknown measured feature: {line}")


def restore_escaped_characters(text: str) -> str:
    r"""Replaces escape codes such as ``\u00b0`` with the characters that they stand for, such as ``°``.

    Args:
        text: The caption from the release.

    Returns:
        The caption with readable characters.
    """
    return _ESCAPED_CHARACTER.sub(lambda code: chr(int(code[1], 16)), text)


def clean_caption(text: str, window_id: str, *, variable: str | None = None) -> str:
    """Rewrites a templated caption in complete sentences with explicit cycle counts.

    Args:
        text: The caption from the release.
        window_id: The window that the caption describes. It is named in error messages.
        variable: The variable of an electricity or traffic window. For a synthetic caption, it is None.

    Returns:
        The rewritten caption.

    Raises:
        TimeNetConnectorError: If an unrecognized template is encountered.
    """
    try:
        if variable is None:
            lines = text.removeprefix("The description of the variable 1:\n").splitlines()
            if not lines:
                raise TimeNetConnectorError("Missing synthetic features")
            # Local features are joined without spaces. The two-part trend is one template.
            sentences = (s for line in lines for s in re.split(r"(?<=\.)(?!The trend direction is )(?=[A-Z])", line))
            return "\n".join(_SYNTHETIC[s] for s in sentences)
        header, *features = text.splitlines()
        if (
            header not in {f"This sequence is {variable}.", f"This is the variable of {variable}."}
            or len(features) != _FEATURE_COUNT
        ):
            raise TimeNetConnectorError(f"Expected {variable} and six measured features")
        return "\n".join([f"The series is {variable}.", *map(_measured_sentence, features)])
    except (KeyError, TimeNetConnectorError) as error:
        raise TimeNetConnectorError(f"{window_id}: invalid VerbalTS caption: {error}") from error
