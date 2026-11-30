import pytest

from timenet.dataset import Record
from timenet.errors import TimeFValidationError
from timenet.types import Split
from timenet_connectors.alignment.references import AlignmentFamily, AlignmentReference, AlignmentTextFormat
from timenet_connectors.alignment.scoring import RetrievalPrediction
from timenet_connectors.alignment.synthetic import SYNTHETIC_FAMILIES, BoundedSeriesRecording, LongSeriesRecording


@pytest.mark.parametrize("family", SYNTHETIC_FAMILIES)
def test_readable_view_preserves_values_addresses_and_value_spans(family):
    recording = LongSeriesRecording(family, Split.VALIDATION, 0)
    record = recording.create_record()
    original = recording.reference()
    before = tuple(signal.to_arrow() for signal in record.walk_signals())
    readable = original.as_readable(record)
    assert readable.text_format is AlignmentTextFormat.READABLE
    assert original.text_format is AlignmentTextFormat.COMPACT
    assert "channel_" not in readable.description()
    assert "channel_" not in readable.context(question=True)
    for old, new, span in zip(original.answers, readable.answers, readable.target_spans(), strict=True):
        assert (old.value, old.sources, old.dtype) == (new.value, new.sources, new.dtype)
        assert readable.description()[span.start : span.end] == new.value
    for old, signal in zip(before, record.walk_signals(), strict=True):
        assert old.equals(signal.to_arrow())
    assert AlignmentReference.model_validate_json(readable.model_dump_json()) == readable
    assert RetrievalPrediction.parse(readable.description(), text_format=readable.text_format).score(readable).complete


def test_readable_retrieval_has_requested_wording_and_rejects_wrong_addresses():
    recording = LongSeriesRecording(AlignmentFamily.FORWARD, Split.TRAIN, 0)
    readable = recording.reference().as_readable(recording.create_record())
    assert readable.description().startswith("Time series channel 0, value 0 is: ")
    wrong = readable.description().replace("value 0 is:", "value 9999 is:", 1)
    score = RetrievalPrediction.parse(wrong, text_format=readable.text_format).score(readable)
    assert score.missing == score.extra == 1
    assert not score.complete
    assert not RetrievalPrediction.parse(readable.description()).score(readable).complete


def test_unknown_source_channel_fails_instead_of_renumbering():
    recording = LongSeriesRecording(AlignmentFamily.SCALAR, Split.TRAIN, 0)
    record = Record(sources=[])
    with pytest.raises(TimeFValidationError, match="Unknown alignment channel"):
        recording.reference().as_readable(record)


def test_readable_prompt_preserves_every_requested_index_in_order():
    recording = LongSeriesRecording(AlignmentFamily.REORDERED, Split.TRAIN, 0)
    reference = recording.reference().as_readable(recording.create_record())
    indices = ", ".join(str(answer.sources[0].index) for answer in reference.answers)
    assert f"value indices in this exact order: {indices}\n" in reference.context(question=True)
    assert "text_format" not in recording.reference().model_dump(mode="json")


@pytest.mark.parametrize("family", SYNTHETIC_FAMILIES)
def test_indexed_view_preserves_every_value_and_scores_exactly(family):
    recording = BoundedSeriesRecording(family, Split.TEST, 0)
    original = recording.reference()
    reference = original.as_text_format(recording.create_record(), AlignmentTextFormat.INDEXED)
    assert "Time series channel" not in reference.description()
    assert "Channel0" in reference.description()
    for old, new, span in zip(original.answers, reference.answers, reference.target_spans(), strict=True):
        assert (old.sources, old.value, old.dtype) == (new.sources, new.value, new.dtype)
        assert reference.description()[span.start : span.end] == new.value
    assert (
        RetrievalPrediction.parse(reference.description(), text_format=reference.text_format).score(reference).complete
    )
    if family is AlignmentFamily.FORWARD:
        assert reference.description().startswith("Channel0[0] = ")
        assert [answer.sources[0].index for answer in reference.answers] == list(range(recording.shape()[1]))


def test_bounded_recipe_generates_full_sources_with_short_series_uncommon():
    lengths = [BoundedSeriesRecording(AlignmentFamily.FORWARD, Split.TRAIN, i).shape()[1] for i in range(4000)]
    assert min(lengths) == 10
    assert max(lengths) == 500
    assert sum(length < 32 for length in lengths) / len(lengths) < 0.07
    assert sum(length >= 128 for length in lengths) / len(lengths) > 0.75
    recording = BoundedSeriesRecording(AlignmentFamily.FORWARD, Split.TRAIN, lengths.index(500))
    assert len(recording.reference().answers) == 500
