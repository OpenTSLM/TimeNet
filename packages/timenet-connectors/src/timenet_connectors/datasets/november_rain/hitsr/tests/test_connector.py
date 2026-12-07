import json
from pathlib import Path

import pytest

from timenet.errors import TimeNetConnectorError
from timenet.prompts import BasicPromptRenderer, TextPart, render
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.types import AnswerTask, ClassificationTask, Split, read_value
from timenet_connectors.datasets.november_rain.hitsr import HiTSRConnector


def _files(tmp_path: Path, rows: dict[str, list[dict]]) -> dict[str, Path]:
    files = {}
    for name in HiTSRConnector.SOURCE_FILES:
        path = tmp_path / name
        path.parent.mkdir(exist_ok=True)
        path.write_text(json.dumps(rows.get(name, [])))
        files[name] = path
    return files


_QUESTION = {
    "id": 0,
    "2img_prompt": "<image><image>Read the grid.",
    "prompt_1": "Which series peaks first?",
    "prompt_2": "Give the index in tags.",
    "answer_1": "The second series.",
    "answer_2": "<index>0</index>",
}
_OPTIONS = "Options: A. falls\nB. rises\nC. constant\nD. spikes"
_CHOICE = {"id": 0, "2img_prompt": "View the plots.", "option": _OPTIONS, "truth": "B", "truth_1": "<answer>B</answer>"}


def test_published_row_layouts_round_trip(tmp_path):
    rows = {
        "Train/l1_train.json": [{**_QUESTION, "timeseries": [[1, 1.123456789012345]]}],
        "Test/l1_test_multiseries.json": [
            {
                **_QUESTION,
                "timeseries_1": [[3.0]],
                "timeseries_0": [[0.5, 1.0]],
                "c_meta": {"T": 1, "winner_series": 2, "winner_index": 0},
            }
        ],
        "Test/l2_test_global.json": [
            {
                **_QUESTION,
                **_CHOICE,
                "timeseries": [[4.0, 6.0]],
                "prompt_3": "Choose a letter.",
            }
        ],
        "Test/l3_test.json": [
            {
                **_CHOICE,
                "timeseries": [3.1, 4.1],
                "prompt": "Pick a scenario.\n",
                "answer": "The increase supports B. <answer>B</answer>",
                "source": "example",
            }
        ],
    }
    converted = HiTSRConnector().convert(_files(tmp_path, rows))
    with TimeFReader(open_local_version(converted.write(path=tmp_path / "registry"))) as reader:
        dataset = reader.read()
        assert len(dataset.tasks) == 4
        assert len(dataset.records) == 5
        single, multi = dataset.tasks_of(AnswerTask)
        assert single.split == Split.TRAIN
        assert single.inputs[0].signals[0].to_numpy().tolist() == [1, 1.123456789012345]
        assert multi.split == Split.TEST
        assert multi.metadata["file"] == "Test/l1_test_multiseries.json"
        assert [r.metadata["column"] for r in multi.inputs] == ["timeseries_0", "timeseries_1"]
        assert [r.signals[0].to_numpy().tolist() for r in multi.inputs] == [[0.5, 1.0], [3.0]]
        assert multi.inputs[0].signals[0].spec.unit_value is None
        assert read_value(multi.prompt) == (
            "Compare the series only up to the end of the shortest series.\n" + "Which series peaks first?"
        )
        assert multi.metadata["prompt_1"] == _QUESTION["prompt_1"]
        assert [read_value(target) for target in multi.targets or ()] == ["The second series. The index is 0."]
        assert multi.metadata["answer_1"] == _QUESTION["answer_1"]
        assert multi.metadata["answer_2"] == _QUESTION["answer_2"]
        assert multi.metadata["c_meta"] == {"T": 1, "winner_series": 2, "winner_index": 0}
        for task in dataset.tasks:
            image_instructions = task.metadata["2img_prompt"]
            prompt = read_value(task.prompt)
            assert isinstance(image_instructions, str) and isinstance(prompt, str)
            assert image_instructions not in prompt
        pattern, scenario = dataset.tasks_of(ClassificationTask)
        assert pattern.split == scenario.split == Split.TEST
        assert pattern.label_set.names == ("A", "B", "C", "D")
        assert [read_value(target) for target in pattern.targets or ()] == ["B"]
        assert read_value(pattern.prompt) == "Choose a letter.\n" + _OPTIONS
        assert pattern.metadata["answer_1"] == _QUESTION["answer_1"]
        assert pattern.metadata["level"] == 2
        assert read_value(scenario.prompt) == "Pick a scenario.\n" + _OPTIONS
        assert read_value(scenario.rationale) == "The increase supports B."
        assert scenario.metadata["answer"] == rows["Test/l3_test.json"][0]["answer"]
        assert scenario.metadata["source"] == "example"
        assert scenario.metadata["level"] == 3


def test_subseries_instruction_matches_published_answer(tmp_path):
    question = "Retrieve the specific numerical values for **Series0** from index 1 to index 2 (inclusive). "
    original = question + "Organize the result as a list and do not output any other text."
    answer = "The values for Series0 from index 1 to 2 are: [1.250, 2.500]."
    row = {**_QUESTION, "prompt_1": original, "answer_1": answer, "timeseries_0": [[0.0, 1.25, 2.5]]}
    files = _files(tmp_path, {"Test/l1_test_subseries.json": [row]})
    (task,) = HiTSRConnector().convert(files).tasks_of(AnswerTask)
    assert read_value(task.prompt) == question + "Name the series and index range, then list the values in order."
    assert task.metadata["prompt_1"] == original
    assert [read_value(target) for target in task.targets or ()] == [answer]


@pytest.mark.parametrize(
    "columns",
    [
        {"timeseries_1": [[1.0]]},
        {"timeseries": [[1.0]], "timeseries_0": [[1.0]]},
        {"timeseries": [[1.0], [2.0]]},
        {"timeseries_0": [[None]]},
    ],
)
def test_rejects_ambiguous_or_invalid_series(tmp_path, columns):
    files = _files(tmp_path, {"Train/l1_train.json": [{**_QUESTION, **columns}]})
    with pytest.raises(TimeNetConnectorError, match=r"l1_train\.json"):
        HiTSRConnector().convert(files)


def test_extrema_use_published_exact_tagged_answer(tmp_path):
    tagged = "<max>[1, 1.470631]</max>\n<min>[0, -0.901322]</min>\nThe min value appears first."
    original = "The maximum value is 1.471 at index 1. The minimum value is -0.901 at index 0."
    row = {
        **_QUESTION,
        "timeseries": [[-0.901322, 1.470631]],
        "prompt_1": "Find the maximum and minimum values.",
        "answer_1": original,
        "answer_2": tagged,
    }
    (task,) = HiTSRConnector().convert(_files(tmp_path, {"Test/l1_test_minmax.json": [row]})).tasks_of(AnswerTask)
    assert [read_value(t) for t in task.targets or ()] == [tagged]
    assert task.metadata["answer_1"] == original


@pytest.mark.parametrize("values, tied", [([2.0], True), ([2.0, 2.0], True), ([2.0, 1.0], False)])
def test_first_occurrence_ties(tmp_path, values, tied):
    tagged = (
        f"<max>[0, 2.0]</max>\n<min>[{values.index(min(values))}, {min(values)}]</min>\nThe max value appears first."
    )
    row = {**_QUESTION, "timeseries": [values], "prompt_1": "Find the maximum and minimum values.", "answer_1": tagged}
    (task,) = HiTSRConnector().convert(_files(tmp_path, {"Train/l1_train.json": [row]})).tasks_of(AnswerTask)
    assert "report a tie" in str(read_value(task.prompt))
    assert [read_value(t) for t in task.targets or ()] == [
        tagged.rsplit("\n", 1)[0] + "\nBoth extrema first occur at index 0." if tied else tagged
    ]


def test_rounded_endpoints_show_difference(tmp_path):
    row = {
        **_QUESTION,
        "timeseries": [[0.2001, 0.1999]],
        "prompt_1": "Identify the numerical values of the starting and ending points.",
        "answer_1": "The starting value is 0.200. The ending value is 0.200.",
    }
    (task,) = HiTSRConnector().convert(_files(tmp_path, {"Train/l1_train.json": [row]})).tasks_of(AnswerTask)
    assert [read_value(t) for t in task.targets or ()] == [
        "The starting value is 0.2001 at index 0. The ending value is 0.1999 at the final index. The starting value is higher than the ending value."
    ]
    assert task.metadata["answer_1"] == row["answer_1"]


def _pattern(option: str) -> dict:
    return {
        **_QUESTION,
        **_CHOICE,
        "option": option,
        "prompt_3": "Choose one of A, B, C, or D.",
        "timeseries": [[1.0, 2.0]],
    }


def test_blank_options_and_unscorable_row(tmp_path):
    options = "Options: A. \nB. rises\nC. falls\nD. constant"
    blank = "Options: A. \nB. \nC. \nD."
    ds = HiTSRConnector().convert(
        _files(tmp_path, {"Train/l2_train.json": [_pattern(options), {**_pattern(blank), "id": 29031}]})
    )
    (task,) = ds.tasks_of(ClassificationTask)
    assert len(ds.records) == 1
    assert task.label_set.names == ("B", "C", "D")
    assert "A." not in str(read_value(task.prompt))
    assert task.metadata["option"] == options
    assert [read_value(t) for t in task.targets or ()] == ["B"]


def test_duplicate_correct_descriptions_keep_the_published_letter(tmp_path):
    duplicate = _pattern("Options: A. rises\nB. rises\nC. falls\nD. stable")
    identical = _pattern("Options: A. rises\nB. rises\nC. rises\nD. rises")
    ds = HiTSRConnector().convert(_files(tmp_path, {"Train/l2_train.json": [{**identical, "id": 5310}, duplicate]}))
    (task,) = ds.tasks_of(ClassificationTask)
    assert task.label_set.names == ("B", "C", "D")
    assert str(read_value(task.prompt)).count("rises") == 1
    assert task.metadata["option"] == duplicate["option"]
    assert [read_value(t) for t in task.targets or ()] == ["B"]


def test_exclusions_are_scoped_to_the_source_file(tmp_path):
    blank = {**_pattern("Options: A. \nB. \nC. \nD."), "id": 29031}
    files = _files(tmp_path, {"Test/l2_test_global.json": [blank]})
    with pytest.raises(
        TimeNetConnectorError, match=r"Test/l2_test_global\.json id 29031: fewer than two usable choices"
    ):
        HiTSRConnector().convert(files)


@pytest.mark.parametrize("suffix", [" <answer>B</answer>", "\n<answer>B</answer>  \n", ""])
def test_scenario_question_matches_rendered_rationale_and_final_letter(tmp_path, suffix):
    row = {
        **_CHOICE,
        "timeseries": [1.0, 2.0],
        "prompt": "Which scenario fits?\nAfter analyzing each option, you MUST exactly follow the output format as:\n<answer>X</answer>\n",
        "answer": "The rise fits B." + suffix,
        "source": "example",
    }
    (task,) = HiTSRConnector().convert(_files(tmp_path, {"Test/l3_test.json": [row]})).tasks_of(ClassificationTask)
    rendered = render(task, BasicPromptRenderer())
    assert "On the last line" in str(read_value(task.prompt))
    assert "<answer>X</answer>" not in str(read_value(task.prompt))
    assert [part.text for part in rendered.target if isinstance(part, TextPart)] == ["The rise fits B.\n\nB"]
    if suffix:
        assert task.metadata["answer"] == row["answer"]
    assert task.metadata["prompt"] == row["prompt"]
