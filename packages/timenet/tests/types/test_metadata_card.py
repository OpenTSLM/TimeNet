from pydantic import ValidationError
import pytest

from timenet.errors import TimeNetInvalidCardError
from timenet.types import DatasetMetadata


_VALID_CARD = """
yaml_schema_version: 1
dataset_id: demo/hello-world
dataset_version: 1.0.0
name: Hello World
description: A synthetic demo dataset.
license: CC-BY-4.0
domains:
  - general
tags: [demo, synthetic]
"""


def _write(tmp_path, text):
    path = tmp_path / "card.yaml"
    path.write_text(text)
    return path


def test_from_yaml_round_trips_a_valid_card(tmp_path):
    m = DatasetMetadata.from_yaml(_write(tmp_path, _VALID_CARD))
    assert m.dataset_id == "demo/hello-world"
    assert m.name == "Hello World"
    assert [str(d) for d in m.domains] == ["general"]
    assert m.tags == ("demo", "synthetic")


def test_from_yaml_rejects_a_card_missing_required_fields(tmp_path):
    with pytest.raises(ValidationError, match="Field required"):
        DatasetMetadata.from_yaml(_write(tmp_path, "dataset_id: demo/hello-world\n"))


def test_from_yaml_rejects_a_non_mapping(tmp_path):
    with pytest.raises(TimeNetInvalidCardError, match="must be a YAML mapping"):
        DatasetMetadata.from_yaml(_write(tmp_path, "- just\n- a\n- list\n"))


def test_from_yaml_rejects_a_bad_enum_value(tmp_path):
    bad = _VALID_CARD.replace("license: CC-BY-4.0", "license: NOT-A-LICENSE")
    with pytest.raises(ValidationError, match="license"):
        DatasetMetadata.from_yaml(_write(tmp_path, bad))


def test_from_yaml_reads_data_fixes(tmp_path):
    card = _VALID_CARD.replace("synthetic]", "has-data-fixes]") + "data_fixes:\n  - Drop 2 blank rows.\n"
    assert DatasetMetadata.from_yaml(_write(tmp_path, card)).data_fixes == ("Drop 2 blank rows.",)


@pytest.mark.parametrize(("tag", "flagged"), [("do-not-use", True), ("synthetic", False)])
def test_the_do_not_use_tag_of_a_card_flags_the_dataset(tmp_path, tag, flagged):
    card = _VALID_CARD.replace("synthetic]", f"{tag}]")
    assert DatasetMetadata.from_yaml(_write(tmp_path, card)).is_do_not_use is flagged


@pytest.mark.parametrize(
    ("card", "missing"),
    [
        (_VALID_CARD.replace("synthetic]", "has-data-fixes]"), "needs a data_fixes entry for each fix"),
        (_VALID_CARD + "data_fixes: [Drop 2 blank rows.]\n", "needs the tag 'has-data-fixes'"),
    ],
)
def test_data_fixes_and_their_tag_are_required_together(tmp_path, card, missing):
    with pytest.raises(ValidationError, match=missing):
        DatasetMetadata.from_yaml(_write(tmp_path, card))
