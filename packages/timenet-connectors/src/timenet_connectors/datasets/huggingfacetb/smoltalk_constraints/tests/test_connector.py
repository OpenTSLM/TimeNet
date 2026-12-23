import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from timenet.errors import TimeNetConnectorError
from timenet.types import AnswerTask, InputModality, Split, read_value
from timenet_connectors.datasets.huggingfacetb.smoltalk_constraints import SmolTalkConstraintsConnector


# Hand-written rows in the shape of the source, so the repository ships no source rows here.
def _message(role, content):
    return {"role": role, "content": content}


_TRAIN_CONVERSATIONS = [
    [_message("user", "Name two colors. Use lowercase.\n"), _message("assistant", "red, blue")],
    [_message("user", "Name two colors. Use lowercase.\n"), _message("assistant", "red, blue")],
]
_TEST_CONVERSATIONS = [[_message("user", "Greet me in one word.\n"), _message("assistant", " Hello ")]]


def _write_conversations(path, conversations):
    pq.write_table(pa.Table.from_pylist([{"messages": messages} for messages in conversations]), path)
    return path


def test_each_row_becomes_a_text_only_task_in_its_source_split(tmp_path):
    dataset = SmolTalkConstraintsConnector().convert(
        {
            "train": _write_conversations(tmp_path / "train.parquet", _TRAIN_CONVERSATIONS),
            "test": _write_conversations(tmp_path / "test.parquet", _TEST_CONVERSATIONS),
        }
    )

    # The duplicate row and the outer whitespace stay as they are in the source.
    assert [
        (task.split, read_value(task.prompt), [read_value(t) for t in task.targets or ()]) for task in dataset.tasks
    ] == [
        (Split.TRAIN, "Name two colors. Use lowercase.\n", ["red, blue"]),
        (Split.TRAIN, "Name two colors. Use lowercase.\n", ["red, blue"]),
        (Split.TEST, "Greet me in one word.\n", [" Hello "]),
    ]
    assert not dataset.records
    for task in dataset.tasks:
        assert isinstance(task, AnswerTask)
        assert task.resolved_input_modalities == {InputModality.TEXT, InputModality.NO_INPUT}


@pytest.mark.parametrize(
    "messages",
    [
        pytest.param([*_TRAIN_CONVERSATIONS[0], *_TEST_CONVERSATIONS[0]], id="second-turn"),
        pytest.param([_message("system", "Be brief."), _message("assistant", "Hello")], id="no-user-message"),
        pytest.param([_message("user", "Greet me."), _message("assistant", "")], id="empty-reply"),
    ],
)
def test_a_row_that_is_not_one_question_and_one_reply_is_refused(tmp_path, messages):
    path = _write_conversations(tmp_path / "train.parquet", [_TRAIN_CONVERSATIONS[0], messages])

    with pytest.raises(TimeNetConnectorError, match=r"train\.parquet: row 2"):
        SmolTalkConstraintsConnector().convert({"train": path})
