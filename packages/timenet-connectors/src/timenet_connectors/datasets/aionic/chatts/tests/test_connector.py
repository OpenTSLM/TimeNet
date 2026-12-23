import hashlib
import json
from pathlib import Path

import pytest

from timenet.errors import TimeNetConnectorError, TimeNetDownloadError
from timenet.reader import LoadPlan, TimeFReader
from timenet.registry import open_local_version
from timenet.types import AnswerTask, Split, read_value
from timenet_connectors.datasets.aionic.chatts import ChatTSConnector


def _row(question: str, answer: str, series: list[list[float]]) -> str:
    prompt = " ".join(f"Series of length {len(values)}: <ts><ts/>." for values in series)
    return json.dumps({"input": f"{prompt} {question}", "output": answer, "timeseries": series}) + "\n"


def _release(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, **configs: str) -> dict[str, Path]:
    files = {}
    digests = {}
    for config, rows in configs.items():
        path = tmp_path / f"{config}.jsonl"
        path.write_bytes(rows.encode())
        files[config] = path
        digests[config] = hashlib.sha256(rows.encode()).hexdigest()
    monkeypatch.setattr(ChatTSConnector, "DIGESTS", digests)
    return files


def test_questions_share_only_identical_recordings(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    pair = [[1.0, 2.0], [3.0]]
    first = _row("Which series is longer?", "First", pair)
    files = _release(
        tmp_path,
        monkeypatch,
        align_random=first + first + _row("How long?", "The length of the time series is 4.", [[2, 1]]),
        sft=(
            _row("Is the trough below -10?", "Yes", [[-8.51, 1]])
            + _row("Which series ends at 3?", "Second", pair)
            + _row("Which series is longer?", "Second", [[1], [2, 3]])
            + _row("Is the trend stable?", "Yes", [[0, 1, 0]])
            + _row("Is the trend stable?", "No", [[0, 1, 0]])
            + _row("Which is the modified version?", "First", [[1], [2]])
        ),
    )
    version = ChatTSConnector().convert(files).write(path=tmp_path / "out")
    with TimeFReader(open_local_version(version)) as reader:
        reader.verify()
        dataset = reader.read(load=LoadPlan.ALL_EAGER)
    assert len(dataset.records) == 2
    a, b, c = dataset.tasks_of(AnswerTask)
    assert a.inputs == b.inputs != c.inputs
    assert b.metadata == {"source_config": "sft", "source_line": 2}
    for task, expected in zip((a, b, c), ("First", "Second", "Second"), strict=True):
        assert task.targets and read_value(task.targets[0]) == expected
    assert all(t.split == Split.TRAIN for t in (a, b, c))
    assert read_value(b.prompt) == "Series of length 2: [s01]. Series of length 1: [s02]. Which series ends at 3?"
    assert [s.to_numpy().tolist() for s in b.inputs[0].signals] == pair
    assert [s.to_numpy().tolist() for s in c.inputs[0].signals] == [[1], [2, 3]]


@pytest.mark.parametrize("bad_sample", ["true", "NaN", "null", '"1.0"'])
def test_invalid_samples_report_source_line(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, bad_sample: str):
    row = _row("Is it rising?", "Yes", [[0, 1.0]])
    files = _release(tmp_path, monkeypatch, sft=row + row.replace("1.0", bad_sample))
    with pytest.raises(TimeNetConnectorError, match=r"(?s)sft\.jsonl:2: .*timeseries"):
        ChatTSConnector().convert(files)


def test_wrong_marker_length_is_fatal(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    row = _row("Is it rising?", "Yes", [[0, 1]])
    files = _release(tmp_path, monkeypatch, align_256=row.replace("length 2", "length 4"))
    with pytest.raises(TimeNetConnectorError, match=r"align_256\.jsonl:1: .*lengths"):
        ChatTSConnector().convert(files)


def test_truncated_release_is_rejected(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    row = _row("Is it rising?", "Yes", [[0, 1]])
    files = _release(tmp_path, monkeypatch, sft=row + _row("Is it falling?", "No", [[0, 1]]))
    files["sft"].write_text(row)
    with pytest.raises(TimeNetDownloadError, match="checksum mismatch"):
        ChatTSConnector().convert(files)
