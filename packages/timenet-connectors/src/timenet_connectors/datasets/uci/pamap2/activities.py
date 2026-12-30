"""The 18 activities of PAMAP2 and the stretches of a recording in which the person did them.

Names come from section II.2 of ``readme.pdf`` in the release, and definitions from ``DescriptionOfActivities.pdf``.
"""

from dataclasses import dataclass

import numpy as np

from timenet.types import Annotation, Label, LabelSet


UNLABELLED = 0
"""The activity ID of the time between activities. The study says that this time must not be analysed."""

ACTIVITY_BY_ID = {
    1: Label(name="lying", description="Lying quietly. Small movements, such as a change of posture, are allowed."),
    2: Label(name="sitting", description="Sitting in a chair in any comfortable posture."),
    3: Label(name="standing", description="Standing still, or standing still and talking, possibly with gestures."),
    4: Label(name="walking", description="Walking outside at a moderate to brisk pace of 4 to 6 km/h."),
    5: Label(name="running", description="Jogging outside at a speed that suits the person."),
    6: Label(name="cycling", description="Riding a real bike outside at a slow to moderate pace."),
    7: Label(name="Nordic walking", description="Walking with poles, outside on asphalt."),
    9: Label(name="watching TV", description="Watching TV at home, lying or sitting."),
    10: Label(name="computer work", description="Working normally in the office."),
    11: Label(name="car driving", description="Driving between the office and home."),
    12: Label(name="ascending stairs", description="Going up five floors in a building."),
    13: Label(name="descending stairs", description="Going down five floors in a building."),
    16: Label(
        name="vacuum cleaning",
        description="Vacuum cleaning one or two office rooms, which includes moving objects such as chairs.",
    ),
    17: Label(name="ironing", description="Ironing one or two shirts or T-shirts."),
    18: Label(name="folding laundry", description="Folding shirts, T-shirts or bed linen."),
    19: Label(
        name="house cleaning",
        description="Dusting shelves, which includes taking books and other things off and putting them back.",
    ),
    20: Label(
        name="playing soccer",
        description="Playing one against one or two against one: running with the ball, dribbling, passing and shooting.",
    ),
    24: Label(name="rope jumping", description="Jumping rope, with both feet at the same time or with alternate feet."),
}
ACTIVITY = LabelSet(list(ACTIVITY_BY_ID.values()), annotations=[Annotation("name", value="activity")])


@dataclass(frozen=True)
class ActivityStretch:
    """Consecutive rows of a source file that have the same activity."""

    activity_id: int
    first_row: int
    end_row: int
    """The first row after the stretch."""

    @property
    def name(self) -> str:
        """The name of the activity."""
        return ACTIVITY_BY_ID[self.activity_id].name


def find_stretches(activity_ids: np.ndarray) -> tuple[ActivityStretch, ...]:
    """Group consecutive rows with the same activity.

    Args:
        activity_ids: The activity ID of each row.

    Returns:
        The stretches in time order. Unlabelled rows are in no stretch.
    """
    changes = (np.flatnonzero(np.diff(activity_ids)) + 1).tolist()
    starts = [0, *changes]
    ends = [*changes, len(activity_ids)]
    return tuple(
        ActivityStretch(int(activity_ids[start]), start, end)
        for start, end in zip(starts, ends, strict=True)
        if activity_ids[start] != UNLABELLED
    )
