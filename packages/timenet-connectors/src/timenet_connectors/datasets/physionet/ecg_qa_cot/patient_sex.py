"""Corrects the patient's sex in the rationales of the OpenTSLM release.

The release names the opposite of the sex that PTB-XL records in every rationale that names one. Most of
these rationales only describe the patient, for example "this 81-year-old male patient", so the correct
word replaces the wrong one. Other rationales use the sex in their reasoning, for example to choose the
normal limit of the QT interval. A different word does not repair that reasoning.
"""

import re


_WORDS = {
    "male": {"noun": "male", "subject": "he", "object": "him", "possessive": "his"},
    "female": {"noun": "female", "subject": "she", "object": "her", "possessive": "her"},
}
# Words that describe the patient of the recording. "His" with a capital letter is the bundle of His, a
# part of the heart.
_PATIENT_WORD = re.compile(
    r"\b(?:(?P<noun>[Mm]ale|[Ff]emale)|(?P<subject>[Hh]e|[Ss]he)"
    r"|(?P<object>him|(?<=predispose )her|(?<=predisposing )her)|(?P<possessive>his|her|Her))\b"
    r"(?![- ](?:[Pp]urkinje|bundle))"
)
# Words for a sex in general. A rationale that states a fact for both sexes stays correct.
_GENERAL_MALE = re.compile(r"\b(?:males|men|man)\b", re.IGNORECASE)
_GENERAL_FEMALE = re.compile(r"\b(?:females|women|woman)\b", re.IGNORECASE)
_SEX_AS_A_FACTOR = re.compile(r"\b(?:gender|sex)\b", re.IGNORECASE)
# A normal limit or range. In a sentence that also names the patient's sex, the limit depends on the sex.
_LIMIT = re.compile(
    r"\d ?(?:ms|milliseconds|mm|mV)\b|\b(?:range|limits?|thresholds?|criteria|prolonged|longer|shorter)\b",
    re.IGNORECASE,
)
_SENTENCE_END = re.compile(r"(?<=[.!?])\s+")


def correct_patient_sex(rationale: str, sex: str) -> str | None:
    """Corrects the words for the patient's sex in one rationale.

    Args:
        rationale: The rationale from the release.
        sex: The patient's sex in PTB-XL, ``"male"`` or ``"female"``.

    Returns:
        The corrected rationale, or ``None`` if its reasoning depends on the wrong sex.
    """
    if _reasons_with_sex(rationale):
        return None

    def replace(match: re.Match[str]) -> str:
        word = _WORDS[sex][str(match.lastgroup)]
        return word.capitalize() if match.group()[0].isupper() else word

    return _PATIENT_WORD.sub(replace, rationale)


def _reasons_with_sex(rationale: str) -> bool:
    """Tells whether a rationale uses the patient's sex for more than a description of the patient.

    Returns:
        ``True`` if the rationale names sex as a factor, states a fact for one sex only, compares the
        sexes for a patient whose sex it names, or names the sex next to a normal limit.
    """
    if _SEX_AS_A_FACTOR.search(rationale):
        return True
    names_patient_sex = any(match.lastgroup == "noun" for match in _PATIENT_WORD.finditer(rationale))
    about_males = _GENERAL_MALE.search(rationale) is not None
    about_females = _GENERAL_FEMALE.search(rationale) is not None
    if about_males != about_females or (about_males and names_patient_sex):
        return True
    return names_patient_sex and any(
        _LIMIT.search(sentence) and any(match.lastgroup == "noun" for match in _PATIENT_WORD.finditer(sentence))
        for sentence in _SENTENCE_END.split(rationale)
    )
