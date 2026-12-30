"""Corrects the patient's sex in the rationales of the OpenTSLM release.

The release names the opposite of the sex that PTB-XL records in every rationale that names one. The
correction replaces the words for the sex. If a rationale also applies a normal limit that depends on the
sex, the correction replaces the limit as well. Two such limits occur in the release:

- The upper limit of the corrected QT interval (QTc): 450 ms for men and 460 ms for women. The borderline
  range is 430-450 ms for men and 450-470 ms for women.
- The Cornell voltage criterion for left ventricular hypertrophy: 28 mm for men and 20 mm for women.
"""

from dataclasses import dataclass
import re


@dataclass(frozen=True)
class _Sex:
    """The words and the normal limits for one sex."""

    words: dict[str, str]
    """The word for each named group of ``_PATIENT_WORD`` and ``_GENERAL_WORD``."""
    qtc_limits: dict[tuple[str | None, str], tuple[str | None, str]]
    """The QTc limits or ranges in ms of the other sex, each with the one for this sex."""
    cornell_mm: tuple[str, str]
    """The Cornell criterion of the other sex, and the one for this sex."""


_SEXES = {
    "male": _Sex(
        words={
            "noun": "male",
            "subject": "he",
            "object": "him",
            "possessive": "his",
            "plural": "males",
            "people": "men",
            "person": "man",
        },
        qtc_limits={
            (None, "460"): (None, "450"),
            (None, "470"): (None, "450"),
            ("350", "460"): ("350", "450"),
            ("360", "460"): ("350", "450"),
            ("350", "470"): ("350", "450"),
            ("360", "470"): ("350", "450"),
            ("450", "470"): ("430", "450"),
        },
        cornell_mm=("20", "28"),
    ),
    "female": _Sex(
        words={
            "noun": "female",
            "subject": "she",
            "object": "her",
            "possessive": "her",
            "plural": "females",
            "people": "women",
            "person": "woman",
        },
        qtc_limits={
            (None, "440"): (None, "460"),
            (None, "450"): (None, "460"),
            ("350", "440"): ("360", "460"),
            ("350", "450"): ("360", "460"),
            ("360", "450"): ("360", "460"),
            ("430", "450"): ("450", "470"),
        },
        cornell_mm=("28", "20"),
    ),
}
# Words that describe the patient of the recording. "His" with a capital letter is the bundle of His, a
# part of the heart.
_PATIENT_WORD = re.compile(
    r"\b(?:(?P<noun>[Mm]ale|[Ff]emale)|(?P<subject>[Hh]e|[Ss]he)"
    r"|(?P<object>him|(?<=predispose )her|(?<=predisposing )her)|(?P<possessive>his|her|Her))\b"
    r"(?![- ](?:[Pp]urkinje|bundle))"
)
# Words for a sex in general.
_GENERAL_WORD = re.compile(
    r"\b(?:(?P<plural>(?:fe)?males)|(?P<people>(?:wo)?men)|(?P<person>(?:wo)?man))\b", re.IGNORECASE
)
_SEX_AS_A_FACTOR = re.compile(r"\b(?:gender|sex)\b", re.IGNORECASE)
_MALE = re.compile(r"\b(?:males?|men|man)\b", re.IGNORECASE)
_FEMALE = re.compile(r"\b(?:females?|women|woman)\b", re.IGNORECASE)
_MS = r" ?(?:ms|milliseconds)\b"
# A QTc limit such as "450 ms", or a range such as "350-450 ms" or "350 ms to 450 ms".
_QTC_LIMIT = re.compile(
    rf"\b(?P<low>\d{{3}})(?P<separator>(?:{_MS})?(?: ?[-\u2013] ?| to | and ))(?P<high>4[3-8]0)(?={_MS})"
    rf"|\b(?P<single>4[3-8]0)(?={_MS})"
)
_CORNELL_LIMIT = re.compile(r"\b(?:20|28)(?= ?mm\b)")
_SENTENCE_END = re.compile(r"((?<=[.!?])\s+)")
# The words that a sentence with a general word uses if it states a normal limit. Without them it states
# something else about one sex, for example that a finding is common in young females.
_NORM = re.compile(r"\d|\b(?:normal|range|limits?|expected|criteria)\b", re.IGNORECASE)
_BOTH_SEXES = re.compile(r"\bmale and female\b", re.IGNORECASE)


def correct_patient_sex(rationale: str, sex: str) -> str | None:
    """Corrects the words and the normal limits for the patient's sex in one rationale.

    Args:
        rationale: The rationale from the release.
        sex: The patient's sex in PTB-XL, ``"male"`` or ``"female"``.

    Returns:
        The corrected rationale, or ``None`` if it makes a statement about the sexes that other words and
        limits do not correct.
    """
    if not any(pattern.search(rationale) for pattern in (_PATIENT_WORD, _GENERAL_WORD, _SEX_AS_A_FACTOR)):
        return rationale
    parts = []
    # The pattern has a group, so every second part is the space between two sentences.
    for number, part in enumerate(_SENTENCE_END.split(rationale)):
        corrected = part if number % 2 else _correct_sentence(part, _SEXES[sex])
        if corrected is None:
            return None
        parts.append(corrected)
    return "".join(parts)


def _correct_sentence(sentence: str, sex: _Sex) -> str | None:
    """Corrects one sentence of a rationale that names a sex.

    Returns:
        The corrected sentence, or ``None`` if other words and limits do not correct it.
    """
    if _BOTH_SEXES.search(sentence):
        return sentence
    general = [match.group() for match in _GENERAL_WORD.finditer(sentence)]
    if any(_MALE.search(word) for word in general) and any(_FEMALE.search(word) for word in general):
        # A fact about both sexes is correct for every patient.
        return _replace_words(_PATIENT_WORD, sentence, sex)
    if _MALE.search(sentence) and _FEMALE.search(sentence):
        return None
    if general and not _NORM.search(sentence):
        return None
    limits = {match.group() for match in _QTC_LIMIT.finditer(sentence)}
    corrected = _QTC_LIMIT.sub(lambda match: _replace_qtc_limit(match, sex), sentence)
    if len({match.group() for match in _QTC_LIMIT.finditer(corrected)}) < len(limits):
        # Two different limits became the same limit.
        return None
    if "aVL" in sentence and "V3" in sentence:
        other, own = sex.cornell_mm
        corrected = _CORNELL_LIMIT.sub(lambda match: own if match.group() == other else match.group(), corrected)
    return _replace_words(_GENERAL_WORD, _replace_words(_PATIENT_WORD, corrected, sex), sex)


def _replace_words(pattern: re.Pattern[str], sentence: str, sex: _Sex) -> str:
    """Replaces each word that the pattern finds with the word of the same kind for the given sex.

    Returns:
        The sentence with the replaced words.
    """

    def replace(match: re.Match[str]) -> str:
        word = sex.words[str(match.lastgroup)]
        return word.capitalize() if match.group()[0].isupper() else word

    return pattern.sub(replace, sentence)


def _replace_qtc_limit(match: re.Match[str], sex: _Sex) -> str:
    """Replaces a QTc limit of the other sex. Limits that are normal for the given sex stay.

    Returns:
        The text of the limit.
    """
    low, high = match["low"], match["high"] or match["single"]
    new_low, new_high = sex.qtc_limits.get((low, high), (low, high))
    return new_high if low is None else f"{new_low}{match['separator']}{new_high}"
