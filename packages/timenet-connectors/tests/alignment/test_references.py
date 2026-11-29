from decimal import Decimal

from pydantic import ValidationError
import pytest

from timenet_connectors.alignment.references import (
    AlignmentFamily,
    AlignmentReference,
    ReferencedValue,
    SourcePosition,
)


def test_repeated_values_have_distinct_source_spans():
    positions = (SourcePosition(channel="pressure", index=3), SourcePosition(channel="pressure", index=0))
    reference = AlignmentReference(
        family=AlignmentFamily.REORDERED,
        group_id="train/17",
        answers=tuple(
            ReferencedValue(label=position.label(), value="-12.125", sources=(position,)) for position in positions
        ),
    )
    target = reference.description()
    assert target == "pressure[3] = -12.125; pressure[0] = -12.125"
    spans = reference.target_spans()
    assert spans[0].end < spans[1].start
    for span in spans:
        assert Decimal(target[span.start : span.end]) == Decimal("-12.125")
    assert "-12.125" not in reference.context(question=True)
    assert AlignmentReference.model_validate_json(reference.model_dump_json()) == reference


@pytest.mark.parametrize("value", ["NaN", "Infinity", "-Infinity", "oops"])
def test_invalid_numeric_targets_fail(value):
    with pytest.raises(ValidationError):
        ReferencedValue(label="a[0]", value=value, sources=(SourcePosition(channel="a", index=0),))


def test_duplicate_addresses_fail():
    answer = ReferencedValue(label="a[0]", value="missing", sources=(SourcePosition(channel="a", index=0),))
    with pytest.raises(ValidationError, match="unique"):
        AlignmentReference(family=AlignmentFamily.FORWARD, group_id="train/1", answers=(answer, answer))
