from collections import Counter
import json
from pathlib import Path

import pytest

from timenet.errors import TimeNetConnectorError
from timenet.reader import LoadPlan, TimeFReader
from timenet.registry import open_local_version
from timenet.types import AnswerTask, read_value
from timenet_connectors.datasets.chattsrepo.chatts_training_dataset import ChatTSConnector
from timenet_connectors.datasets.chattsrepo.chatts_training_dataset.connector import ChatTSSelection, Exclusion


def _row(question: str, answer: str, series: list[list[float]]) -> str:
    prompt = " ".join(f"Series of length {len(values)}: <ts><ts/>." for values in series)
    return json.dumps({"input": f"{prompt} {question}", "output": answer, "timeseries": series}) + "\n"


def _release(tmp_path: Path, **partitions: str) -> dict[str, Path]:
    files = {}
    for partition in ChatTSConnector.SOURCE_FILES:
        files[partition] = tmp_path / f"{partition}.jsonl"
        files[partition].write_text(partitions.get(partition, ""))
    return files


def test_kept_questions_share_identical_recordings_and_excluded_rows_are_counted(tmp_path: Path):
    pair = [[1.0, 2.0], [3.0]]
    first = _row("Which series is longer?", "First", pair)
    files = _release(
        tmp_path,
        align_random=(
            first
            + first
            + _row("How long?", "The length of the time series is 4.", [[2, 1]])
            + _row(
                "Give the mean values for every 16 points.",
                "The mean values for each 8-point interval: [1.5]",
                [[2, 1]],
            )
        ),
        sft=(
            _row("Is the trough below -10?", "No", [[-8.51, 1]])
            + _row("Which series ends at 3?", "Second", pair)
            + _row("Which series is longer?", "Second", [[1], [2, 3]])
            + _row("Is the trend stable?", "Yes", [[0, 1, 0]])
            + _row("Is the trend stable?", "No", [[0, 1, 0]])
            + _row("Which is the modified version?", "First", [[1], [2]])
            + _row("Which value is lowest?", "The minimum value of 3.06 is a sharp drop.", [[-1.8556, 3.0599]])
            + _row("Where is the peak?", "The maximum is -67.29.", [[109.7087, -67.2908]])
            + _row("When did it shake?", "It occurred between point 2 and point 5.", [[0, 1, 0]])
            + _row("Is it flat?", "Yes, over the 6 days.", [[0, 0, 0]])
        ),
    )
    assert ChatTSSelection.from_partition_files(files).excluded_rows == Counter(
        {
            Exclusion.STATES_TWICE_THE_LENGTH: 2,
            Exclusion.ASKS_AND_ANSWERS_WITH_DIFFERENT_INTERVALS: 1,
            Exclusion.COMPARES_A_MODIFIED_VERSION: 1,
            Exclusion.HAS_COMPETING_ANSWERS: 2,
            Exclusion.REPEATS_AN_EARLIER_ROW: 1,
            Exclusion.SWAPS_EXTREMA: 2,
            Exclusion.EXCEEDS_SERIES_LENGTH: 1,
        }
    )
    version = ChatTSConnector().convert(files).write(path=tmp_path / "out")
    with TimeFReader(open_local_version(version)) as reader:
        reader.verify()
        dataset = reader.read(load=LoadPlan.ALL_EAGER)
    assert len(dataset.records) == 3
    a, b, c, d = dataset.tasks_of(AnswerTask)
    assert a.inputs == c.inputs != d.inputs
    assert c.metadata == {"source_config": "sft", "source_line": 2}
    for task, expected in zip((a, b, c, d), ("First", "No", "Second", "Second"), strict=True):
        assert task.targets and read_value(task.targets[0]) == expected
    assert read_value(c.prompt) == "Series of length 2: [s01]. Series of length 1: [s02]. Which series ends at 3?"
    assert [s.to_numpy().tolist() for s in c.inputs[0].signals] == pair
    assert [s.to_numpy().tolist() for s in d.inputs[0].signals] == [[1], [2, 3]]


@pytest.mark.parametrize("bad_sample", ["NaN", '"1.0"'])
def test_invalid_samples_report_source_line(tmp_path: Path, bad_sample: str):
    row = _row("Is it rising?", "Yes", [[0, 1.0]])
    files = _release(tmp_path, sft=row + row.replace("1.0", bad_sample))
    with pytest.raises(TimeNetConnectorError, match=r"(?s)sft\.jsonl: line 2: .*timeseries"):
        ChatTSConnector().convert(files)


def test_wrong_marker_length_is_fatal(tmp_path: Path):
    row = _row("Is it rising?", "Yes", [[0, 1]])
    files = _release(tmp_path, align_256=row.replace("length 2", "length 4"))
    with pytest.raises(TimeNetConnectorError, match=r"align_256\.jsonl: line 1: .*lengths"):
        ChatTSConnector().convert(files)


def test_answer_filters_keep_ambiguous_rounding_and_reject_all_conflicting_answers(tmp_path: Path):
    series = [[-1.8556, 3.0599]]
    files = _release(
        tmp_path,
        sft=(
            _row("What is the peak?", "The maximum is -1.86.", series)
            + _row("What is the peak?", "The maximum is 3.06.", series)
            + _row("What is the low?", "The minimum value is 1.00.", [[0.999, 1.002]])
        ),
    )
    selection = ChatTSSelection.from_partition_files(files)
    assert [a.line for a in selection.answers.values()] == [3]
    assert selection.excluded_rows[Exclusion.HAS_COMPETING_ANSWERS] == 2
