from collections import Counter
from decimal import Decimal

import pytest

from timenet.types import Split
from timenet_connectors.alignment.references import AlignmentFamily, SourcePosition
from timenet_connectors.alignment.synthetic import SYNTHETIC_FAMILIES, LongSeriesRecording, SyntheticRecording


@pytest.mark.parametrize("family", SYNTHETIC_FAMILIES)
def test_all_families_have_long_biased_inputs_including_scalar(family):
    counts = Counter()
    lengths = []
    for index in range(4000):
        recording = LongSeriesRecording(family, Split.TRAIN, index)
        _, length = recording.shape()
        assert 10 <= length <= 1000
        lengths.append(length)
        counts[next(bound for bound in (31, 127, 511, 1000) if length <= bound)] += 1
    for bound, fraction in ((31, 0.05), (127, 0.15), (511, 0.4), (1000, 0.4)):
        assert abs(counts[bound] / len(lengths) - fraction) < 0.03
    assert max(lengths) >= 995


def test_scalar_query_retains_distractors_and_uses_the_requested_position():
    requested = set()
    for index in range(100):
        recording = LongSeriesRecording(AlignmentFamily.SCALAR, Split.TRAIN, index)
        values = recording.channel_values(0)
        (answer,) = recording.reference().answers
        (source,) = answer.sources
        assert len(values) >= 10
        expected = values[source.index].as_py()
        assert answer.value == ("missing" if expected is None else str(expected))
        requested.add(source.index)
    assert len(requested) > 50
    assert max(requested) > 500


@pytest.mark.parametrize("family", SYNTHETIC_FAMILIES)
def test_long_counterfactual_changes_one_value_without_changing_shape(family):
    original = LongSeriesRecording(family, Split.TRAIN, 3)
    edited = LongSeriesRecording(family, Split.TRAIN, 4)
    assert original.group_id == edited.group_id
    assert original.shape() == edited.shape()
    position = edited.edited_position()
    differences = []
    for channel in range(original.shape()[0]):
        before = original.channel_values(channel).to_pylist()
        after = edited.channel_values(channel).to_pylist()
        differences.extend(
            (f"channel_{channel}", index)
            for index, pair in enumerate(zip(before, after, strict=True))
            if pair[0] != pair[1]
        )
    assert differences == [(position.channel, position.index)]
    if edited.reference().variant == "irrelevant_edit":
        assert edited.reference().answers == original.reference().answers


def test_full_long_transcription_retains_every_index_including_missing_values():
    recording = next(
        recipe
        for index in range(10000)
        if (recipe := LongSeriesRecording(AlignmentFamily.FORWARD, Split.TRAIN, index)).shape()[1] == 1000
    )
    values = recording.channel_values(0).to_pylist()
    reference = recording.reference()
    assert len(reference.answers) == 1000
    for index, answer in enumerate(reference.answers):
        assert answer.label == f"channel_0[{index}]"
        assert answer.sources[0].index == index
        if values[index] is None:
            assert answer.value == "missing"
        else:
            assert Decimal(answer.value) == Decimal(str(values[index]))


def test_new_sources_and_split_groups_are_separate_from_version_one():
    groups = set()
    for split in (Split.TRAIN, Split.VALIDATION, Split.TEST):
        old = SyntheticRecording(AlignmentFamily.SCALAR, split, 3)
        new = LongSeriesRecording(AlignmentFamily.SCALAR, split, 3)
        assert old.shape() == (1, 1)
        assert new.group_id != old.group_id
        assert new.group_id not in groups
        groups.add(new.group_id)
        assert new.rng(100).random() != old.rng(100).random()


def test_long_test_slices_do_not_claim_in_distribution_lengths_are_unseen():
    for family in SYNTHETIC_FAMILIES:
        for index in range(100):
            recording = LongSeriesRecording(family, Split.TEST, index)
            assert 10 <= recording.shape()[1] <= 1000
            assert recording.difficulty != "long"
            if recording.difficulty == "many_channels":
                assert 7 <= recording.shape()[0] <= 12


@pytest.mark.parametrize("family", SYNTHETIC_FAMILIES)
def test_edited_position_matches_ordered_reference_search(family):
    recording = LongSeriesRecording(family, Split.TRAIN, 4)
    requested = recording.requested_positions()
    channels, length = recording.shape()
    expected = requested[0]
    if recording.group_index % 2 and family is not AlignmentFamily.FACTS:
        candidates = (
            SourcePosition(channel=f"channel_{channel}", index=index)
            for channel in range(channels)
            for index in range(length)
        )
        expected = next((position for position in candidates if position not in requested), expected)
    assert recording.edited_position() == expected
