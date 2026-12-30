import hashlib
import json

import pytest

from timenet.engine import open_parents, store_dataset
from timenet.errors import TimeNetConnectorError
from timenet.reader import TimeFReader
from timenet.registry import LocalRegistry, open_local_version
from timenet.types import Split, read_value, read_values
from timenet_connectors.datasets.bash_lab.opensqa import OpenSqaConnector, connector
from timenet_connectors.datasets.bash_lab.opensqa.parser import parse_pairs
from timenet_connectors.datasets.bash_lab.sensorcaps import SensorCapsConnector


def _write(path, assistant, *, offset=0):
    gyro = [[i / 1000, -i / 10, i / 3] for i in range(60)]
    accel = [[i + offset, 9.81, -2.0] for i in range(60)]
    content = f"Summary: sitting\nGyroscope: {json.dumps(gyro)}\nAccelerometer: {json.dumps(accel)}\n"
    features = "".join(
        f"{sensor} {stat}: [0.1 0.2 0.3]\n"
        for sensor in ("Gyroscope", "Accelerometer")
        for stat in ("moving average", "FFT", "minimum", "maximum", "median", "variance")
    )
    messages = [
        {"role": "system", "content": "Describe the recording."},
        {"role": "user", "content": content + features},
        {"role": "assistant", "content": assistant},
    ]
    path.write_text(json.dumps({"messages": messages}) + "\n", encoding="utf-8")
    return path


def test_questions_share_parent_values_without_caption_or_answer_leakage(tmp_path, monkeypatch):
    parent = _write(tmp_path / "sensorcaps.jsonl", "The subject is seated.")
    pamap2 = _write(tmp_path / "pamap2.jsonl", "The subject is lying down.", offset=2)
    monkeypatch.setattr(SensorCapsConnector, "SOURCE_ROWS", {"hhar_v2": 1, "pamap2_v2": 1})
    store_dataset(SensorCapsConnector().convert({"pamap2_v2": pamap2, "hhar_v2": parent}), tmp_path)
    files = {
        "hhar_v1": _write(
            tmp_path / "v1.jsonl",
            "**Question 1:** What does the narration say?\n**Answer 1:** Seated.\n"
            "**Question 2:** How does the variance reflect phone rotation?\n**Answer 2:** It turns slowly.\n"
            "3. How does walking differ from running?\n- **Hint**: Consider stride length.\n"
            "4. What do the readings imply?\nAnswer: They confirm the seated position described in the narration.\n"
            "5. What does the narrative suggest?\nAnswer: Low movement.\n"
            "6. Explain the acceleration.\nAnswer: The change is",
        ),
        "hhar_v2": _write(
            tmp_path / "v2.jsonl",
            "1. What does the gyroscope FFT show?\nAnswer: A DC component.\n"
            "2. How does the phone rotate?\nAnswer: Its variance indicates little movement.\n"
            "3. **Q:** What happens along x?\n**A:** Acceleration increases.",
        ),
    }
    parts = {
        name: connector._Part(
            path=path.name,
            sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            rows=1,
            tasks=1,
            excluded=frozenset(),
            truncated=frozenset({1}) if name == "hhar_v1" else frozenset(),
        )
        for name, path in files.items()
    }
    monkeypatch.setattr(connector, "_PARTS", parts)
    # The release selection is restricted to the two corpora present in the test parent.
    selected = {
        name: path for name, path in OpenSqaConnector.SOURCE_FILES.items() if name.startswith(("hhar_", "pamap2_"))
    }
    monkeypatch.setattr(OpenSqaConnector, "SOURCE_FILES", selected)
    child = OpenSqaConnector()
    with open_parents(child.metadata(), LocalRegistry(tmp_path)) as context:
        release = store_dataset(child.compose(files, context), tmp_path)
    with TimeFReader(open_local_version(release)) as reader:
        dataset = reader.read()
        first, second = dataset.iter_tasks()
        assert dataset.records == (first.inputs[0],)
        assert first.inputs[0] is second.inputs[0]
        assert first.split == second.split == Split.TRAIN
        assert first.input_annotations == second.input_annotations == ()
        assert first.metadata["qa_index"] == 2
        assert second.metadata["qa_index"] == 3
        assert read_value(first.prompt) == "How does the variance reflect phone rotation?"
        assert read_values(first.targets) == ("It turns slowly.",)
        assert read_value(second.prompt) == "What happens along x?"
        assert read_values(second.targets) == ("Acceleration increases.",)
        signals = {signal.name: signal for signal in first.inputs[0].signals}
        assert signals["accelerometer_x"].to_numpy().tolist() == list(range(60))
        assert signals["gyroscope_z"].to_numpy()[9] == pytest.approx(3.0)

    # A changed release must be rejected before the row exclusions can be used.
    _write(files["hhar_v1"], "1. Has the window changed?\nAnswer: Yes.", offset=2)
    with open_parents(child.metadata(), LocalRegistry(tmp_path)) as context:
        with pytest.raises(TimeNetConnectorError, match=r"v1.jsonl: OpenSQA checksum"):
            child.compose(files, context)
        parts["hhar_v1"] = parts["hhar_v1"].model_copy(
            update={"sha256": hashlib.sha256(files["hhar_v1"].read_bytes()).hexdigest()}
        )
        with pytest.raises(TimeNetConnectorError, match=r"v1.jsonl:1: sensor values differ"):
            list(child.compose(files, context).iter_tasks())


def test_numbered_instruction_starts_a_new_pair_without_a_question_mark():
    first, second = parse_pairs(
        "1. Is the person moving?\n1. **Answer:** Yes.\n"
        "2. Explain the turn.\n2. **Answer:** Angular velocity increases.",
        maximum=10,
        location="HHAR",
    )
    assert first.answer == "Yes."
    assert second.question == "Explain the turn."
    assert second.answer == "Angular velocity increases."


@pytest.mark.parametrize("body", ["- **", "Answer: It changes when the", "2. Is the person walking?"])
def test_unlisted_truncation_or_missing_answer_is_rejected(body):
    with pytest.raises(TimeNetConnectorError, match="HHAR:12"):
        parse_pairs(f"1. Is it moving?\n{body}", maximum=10, location="HHAR:12")
