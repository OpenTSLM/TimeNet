"""The nine participants of PAMAP2, after ``subjectInformation.pdf`` in the release, and the split that each is in."""

from collections.abc import Iterator
from dataclasses import dataclass

from timenet.types import Annotation, Split


VALIDATION_PARTICIPANTS = frozenset({"102"})
TEST_PARTICIPANTS = frozenset({"106", "109"})
"""The release has no official split, so the participants are fixed by hand. No participant did every activity.
Participants 106 and 109 together did 16 of the 18. Only participant 101 watched TV and drove a car, so these two
activities are only in the training split. Only participants 108 and 109 played soccer, so one of them is in the
training split. Participant 102 did all twelve activities of the protocol."""


@dataclass(frozen=True)
class Participant:
    """One person who took part in the study."""

    number: str
    """The subject ID of the release, such as ``101``."""
    sex: str
    age_years: int
    height_cm: int
    weight_kg: int
    resting_heart_rate_bpm: int
    max_heart_rate_bpm: int
    dominant_hand: str
    """The side on which the person wore the hand and ankle units."""

    @property
    def split(self) -> Split:
        """The split that holds all tasks of the person."""
        if self.number in VALIDATION_PARTICIPANTS:
            return Split.VALIDATION
        if self.number in TEST_PARTICIPANTS:
            return Split.TEST
        return Split.TRAIN

    def describe(self) -> Iterator[Annotation]:
        """Describe the person as annotations of a Record.

        Yields:
            The subject ID, then each fact that the release publishes about the person.
        """
        yield Annotation("subject_ids", value=[self.number])
        yield Annotation("sex", value=self.sex)
        yield Annotation("age", value=self.age_years, unit="year")
        yield Annotation("height", value=self.height_cm, unit="centimeter")
        yield Annotation("weight", value=self.weight_kg, unit="kilogram")
        yield Annotation("resting_heart_rate", value=self.resting_heart_rate_bpm, unit="bpm")
        yield Annotation("max_heart_rate", value=self.max_heart_rate_bpm, unit="bpm")
        yield Annotation("dominant_hand", value=self.dominant_hand)


PARTICIPANTS = (
    Participant("101", "male", 27, 182, 83, 75, 193, "right"),
    Participant("102", "female", 25, 169, 78, 74, 195, "right"),
    Participant("103", "male", 31, 187, 92, 68, 189, "right"),
    Participant("104", "male", 24, 194, 95, 58, 196, "right"),
    Participant("105", "male", 26, 180, 73, 70, 194, "right"),
    Participant("106", "male", 26, 183, 69, 60, 194, "right"),
    Participant("107", "male", 23, 173, 86, 60, 197, "right"),
    Participant("108", "male", 32, 179, 87, 66, 188, "left"),
    Participant("109", "male", 31, 168, 65, 54, 189, "right"),
)
PARTICIPANT_BY_NUMBER = {participant.number: participant for participant in PARTICIPANTS}
