import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from timenet.errors import TimeNetConnectorError
from timenet.types import AnswerTask, Split, read_value
from timenet_connectors.datasets.allenai.tulu_3_personas_if import Tulu3PersonasIFConnector


# Hand-written rows in the shape of the source, so the repository ships no source rows here.
def _source_row(row_id, constraints, *messages):
    return {
        "id": row_id,
        "prompt": messages[0][1],
        "messages": [{"role": role, "content": content} for role, content in messages],
        "constraints": constraints,
    }


_FIRST_ROW = _source_row(
    "personas_IF_a",
    [" give two responses", "punctuation:use no comma"],
    ("user", "Greet me twice. Use no comma."),
    ("assistant", "Hello\n******\nHi\n"),
)


def _write_rows(path, rows):
    pq.write_table(pa.Table.from_pylist(rows), path)


def test_each_row_becomes_a_text_only_training_task(tmp_path):
    repeated_row = _FIRST_ROW | {"id": "personas_IF_b"}
    source_path = tmp_path / "train.parquet"
    _write_rows(source_path, [_FIRST_ROW, repeated_row])

    dataset = Tulu3PersonasIFConnector().convert({"train": source_path})

    # The repeated text and the outer whitespace of texts and labels stay as they are in the source.
    assert [
        (task.split, read_value(task.prompt), [read_value(target) for target in task.targets or ()], task.metadata)
        for task in dataset.tasks
    ] == [
        (
            Split.TRAIN,
            "Greet me twice. Use no comma.",
            ["Hello\n******\nHi\n"],
            {"id": row_id, "constraints": [" give two responses", "punctuation:use no comma"]},
        )
        for row_id in ("personas_IF_a", "personas_IF_b")
    ]
    assert not dataset.records
    for task in dataset.tasks:
        assert isinstance(task, AnswerTask)


@pytest.mark.parametrize(
    "messages",
    [
        pytest.param([("user", "Hi"), ("assistant", "Hello"), ("user", "Bye")], id="second-turn"),
        pytest.param([("system", "Be brief."), ("assistant", "Hello")], id="no-user-message"),
        pytest.param([("user", "Greet me."), ("assistant", "")], id="empty-reply"),
    ],
)
def test_a_row_that_is_not_one_question_and_one_reply_is_refused(tmp_path, messages):
    source_path = tmp_path / "train.parquet"
    _write_rows(source_path, [_FIRST_ROW, _source_row("personas_IF_b", [], *messages)])

    with pytest.raises(TimeNetConnectorError, match=r"train\.parquet: row 2"):
        Tulu3PersonasIFConnector().convert({"train": source_path})
