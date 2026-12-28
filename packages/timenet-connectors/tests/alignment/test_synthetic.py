from decimal import Decimal

import pytest

from timenet.types import Split
from timenet_connectors.alignment.references import AlignmentFamily
from timenet_connectors.alignment.synthetic import SYNTHETIC_FAMILIES, SyntheticRecording


@pytest.mark.parametrize("family", SYNTHETIC_FAMILIES)
def test_references_read_the_generated_positions(family):
    recording = SyntheticRecording(family, Split.TRAIN, 13)
    reference = recording.reference()
    assert reference == recording.reference()
    assert recording.channel_values(0).equals(recording.channel_values(0))
    if family is not AlignmentFamily.FACTS:
        for answer in reference.answers:
            (position,) = answer.sources
            channel = int(position.channel.removeprefix("channel_"))
            value = recording.channel_values(channel)[position.index].as_py()
            assert Decimal(answer.value) == Decimal(str(value))


@pytest.mark.parametrize("family", SYNTHETIC_FAMILIES)
def test_counterfactual_changes_exactly_one_position(family):
    original = SyntheticRecording(family, Split.TRAIN, 3)
    edited = SyntheticRecording(family, Split.TRAIN, 4)
    assert original.group_id == edited.group_id
    assert original.shape() == edited.shape()
    position = edited.edited_position()
    changes = []
    for channel in range(original.shape()[0]):
        before = original.channel_values(channel).to_pylist()
        after = edited.channel_values(channel).to_pylist()
        changes.extend(
            (f"channel_{channel}", index)
            for index, pair in enumerate(zip(before, after, strict=True))
            if pair[0] != pair[1]
        )
    assert changes == [(position.channel, position.index)]
    if edited.reference().variant == "irrelevant_edit":
        assert original.reference().answers == edited.reference().answers


def test_missing_positions_remain_null_and_keep_their_indices():
    recording = SyntheticRecording(AlignmentFamily.FORWARD, Split.TRAIN, 0)
    values = recording.channel_values(0)
    reference = recording.reference()
    assert len(values) == len(reference.answers)
    for index, answer in enumerate(reference.answers):
        assert answer.sources[0].index == index
        assert (answer.value == "missing") == (values[index].as_py() is None)


def test_split_groups_and_scalar_inputs_do_not_overlap():
    values = set()
    groups = set()
    for split in (Split.TRAIN, Split.VALIDATION, Split.TEST):
        for index in range(100):
            recording = SyntheticRecording(AlignmentFamily.SCALAR, split, index)
            value = recording.channel_values(0)[0].as_py()
            assert value not in values
            values.add(value)
            if not recording.is_edit:
                assert recording.group_id not in groups
                groups.add(recording.group_id)


def test_scalar_numeric_challenge_exceeds_training_range():
    training = SyntheticRecording(AlignmentFamily.SCALAR, Split.TRAIN, 5)
    challenge = SyntheticRecording(AlignmentFamily.SCALAR, Split.TEST, 5)
    assert challenge.difficulty == "numeric_range"
    assert abs(training.channel_values(0)[0].as_py()) < 100000
    assert abs(challenge.channel_values(0)[0].as_py()) >= 1000000
