from decimal import Decimal

import pytest

from timenet_connectors.alignment.references import AlignmentFamily, AlignmentReference, ReferencedValue, SourcePosition
from timenet_connectors.alignment.scoring import RetrievalPrediction


@pytest.fixture
def reference():
    return AlignmentReference(
        family=AlignmentFamily.SELECTED,
        group_id="test/1",
        answers=(
            ReferencedValue(label="a[2]", value="13", sources=(SourcePosition(channel="a", index=2),)),
            ReferencedValue(label="b[1]", value="-0.125", sources=(SourcePosition(channel="b", index=1),)),
        ),
    )


def test_equivalent_notation_and_exact_error(reference):
    score = RetrievalPrediction.parse("a[2] = 1.3e1; b[1] = -0.1250").score(reference)
    assert score.complete
    assert score.exact == score.recovered == score.requested == 2
    wrong = RetrievalPrediction.parse("a[2] = 12; b[1] = -0.125").score(reference)
    assert wrong.recovered == 1
    assert wrong.absolute_errors == (Decimal(1), Decimal(0))


@pytest.mark.parametrize("text", ["", "13, -0.125", "a[2] = NaN", "a[2] = infinity", "a[2] = thirteen"])
def test_malformed_answers_never_disappear_from_denominator(reference, text):
    score = RetrievalPrediction.parse(text).score(reference)
    assert score.requested == 2
    assert score.recovered == 0
    assert not score.complete


def test_order_extras_and_duplicate_addresses(reference):
    reordered = RetrievalPrediction.parse("b[1] = -0.125; a[2] = 13").score(reference)
    assert reordered.recovered == 2
    assert not reordered.complete
    duplicated = RetrievalPrediction.parse("a[2] = 13; a[2] = 13; b[1] = -0.125").score(reference)
    assert duplicated.duplicate == 1
    assert duplicated.recovered == 1
    extra = RetrievalPrediction.parse("a[2] = 13; b[1] = -0.125; c[0] = 7").score(reference)
    assert extra.extra == 1
    assert not extra.complete
