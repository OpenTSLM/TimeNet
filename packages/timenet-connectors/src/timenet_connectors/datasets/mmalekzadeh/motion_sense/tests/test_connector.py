from pathlib import Path

import pytest

from timenet.dataset import TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import ClassificationTask, Split, TimeInterval, TimeSpan
from timenet.types.text import read_value
from timenet_connectors.datasets.mmalekzadeh.motion_sense.connector import MotionSenseConnector


HEADER = (
    ",attitude.roll,attitude.pitch,attitude.yaw,gravity.x,gravity.y,gravity.z,rotationRate.x,rotationRate.y,"
    "rotationRate.z,userAcceleration.x,userAcceleration.y,userAcceleration.z"
)
FIRST_ROW = "0,1.528132,-0.733896,0.696372,0.741895,0.669768,-0.031672000000000006,0.316738,0.77818,1.0827639999999998,0.294894,-0.18449300000000002,0.377542"
"""The first row of the recording ``dws_1/sub_1`` in the release."""
TRIALS = [
    *("dws_1", "dws_2", "dws_11", "ups_3", "ups_4", "ups_12", "wlk_7", "wlk_8", "wlk_15"),
    *("jog_9", "jog_16", "sit_5", "sit_13", "std_6", "std_14"),
]
"""The folders of the release."""
PEOPLE = {1: "1,102,188,46,1", 5: "5,48,164,23,0", 7: "7,62,175,30,0", 9: "9,93,190,32,1", 19: "19,78,164,28,0"}


def recording_text(n_rows: int) -> str:
    values = FIRST_ROW.removeprefix("0")
    return "\n".join([HEADER, *(f"{row}{values}" for row in range(n_rows))]) + "\n"


def write_source(root: Path, *people: int, rows: dict[str, int] | None = None) -> Path:
    """Write a source folder with all trials of the people. Recordings have 300 rows, unless ``rows`` says otherwise."""
    table = ["\ufeffcode,weight,height,age,gender", *(PEOPLE[code] for code in people)]
    (root / "data_subjects_info.csv").write_text("\n".join(table) + "\n", encoding="utf-8")
    for trial in TRIALS:
        folder = root / "A_DeviceMotion_data" / trial
        folder.mkdir(parents=True)
        for code in people:
            n_rows = (rows or {}).get(f"{trial}/sub_{code}", 300)
            (folder / f"sub_{code}.csv").write_text(recording_text(n_rows))
    return root


def tasks_of(dataset: TimeFDataset, recording: str) -> list[ClassificationTask]:
    tasks = [task for task in dataset.tasks if task.inputs[0].metadata["recording"] == recording]
    return [task for task in tasks if isinstance(task, ClassificationTask)]


def test_record_holds_the_channels_the_person_and_the_activity_of_its_file(tmp_path):
    dataset = MotionSenseConnector().convert(write_source(tmp_path, 1, 5))
    names = [str(record.metadata["recording"]) for record in dataset.records]
    assert sorted(names) == sorted(f"{trial}/sub_{code}" for trial in TRIALS for code in (1, 5))
    record = next(record for record in dataset.records if record.metadata["recording"] == "dws_1/sub_1")

    first_values = {
        signal.name: (signal.to_arrow()[0].as_py(), str(signal.spec.unit_value)) for signal in record.walk_signals()
    }
    assert first_values == {
        "attitude_roll": (1.528132, "radian"),
        "attitude_pitch": (-0.733896, "radian"),
        "attitude_yaw": (0.696372, "radian"),
        "gravity_x": (0.741895, "standard_gravity"),
        "gravity_y": (0.669768, "standard_gravity"),
        "gravity_z": (-0.031672000000000006, "standard_gravity"),
        "gyroscope_x": (0.316738, "radian / second"),
        "gyroscope_y": (0.77818, "radian / second"),
        "gyroscope_z": (1.0827639999999998, "radian / second"),
        "linear_acceleration_x": (0.294894, "standard_gravity"),
        "linear_acceleration_y": (-0.18449300000000002, "standard_gravity"),
        "linear_acceleration_z": (0.377542, "standard_gravity"),
    }
    assert {annotation.key: read_value(annotation.value) for annotation in record.annotations} == {
        "device": "Apple iPhone 6s",
        "placement": "front trouser pocket",
        "subject_ids": ["sub_1"],
        "sex": "male",
        "age": 46,
        "height": 188,
        "weight": 102,
        "activity": "walking downstairs",
    }


def test_only_full_windows_become_tasks(tmp_path):
    rows = {"ups_3/sub_1": 899, "sit_5/sub_1": 299}
    dataset = MotionSenseConnector().convert(write_source(tmp_path, 1, rows=rows))

    upstairs = tasks_of(dataset, "ups_3/sub_1")
    assert [task.scope for task in upstairs] == [TimeInterval.seconds(0, 6), TimeInterval.seconds(6, 12)]
    assert [read_value(target) for task in upstairs for target in task.targets or ()] == ["walking upstairs"] * 2
    assert tasks_of(dataset, "sit_5/sub_1") == []


def test_tasks_show_the_placement_but_nothing_about_the_person_or_the_activity(tmp_path):
    dataset = MotionSenseConnector().convert(write_source(tmp_path, 1))

    assert {annotation.key for task in dataset.tasks for annotation in task.input_annotations} == {
        "placement",
        "description",
    }


def test_person_decides_the_split(tmp_path):
    dataset = MotionSenseConnector().convert(write_source(tmp_path, 1, 5, 7))

    splits = {(str(task.inputs[0].metadata["recording"]).split("/")[1], task.split) for task in dataset.tasks}
    assert splits == {("sub_1", Split.TRAIN), ("sub_5", Split.TEST), ("sub_7", Split.VALIDATION)}


def test_recordings_with_a_problem_keep_their_record_but_get_no_task(tmp_path):
    dataset = MotionSenseConnector().convert(write_source(tmp_path, 1, 9))

    without_task = {record.metadata["recording"] for record in dataset.records} - {
        task.inputs[0].metadata["recording"] for task in dataset.tasks
    }
    assert without_task == {"dws_2/sub_9", "ups_3/sub_9", "sit_13/sub_1"}


def test_recording_with_a_hidden_gap_becomes_two_records(tmp_path):
    root = write_source(tmp_path, 19, rows={"jog_9/sub_19": 3431})
    path = root / "A_DeviceMotion_data" / "jog_9" / "sub_19.csv"
    path.write_text(
        path.read_text().replace("\n2830,1.528132,", "\n2830,1.25,").replace("\n2831,1.528132,", "\n2831,-2.5,")
    )
    dataset = MotionSenseConnector().convert(root)

    before, after = (record for record in dataset.records if record.metadata["recording"] == "jog_9/sub_19")
    assert (before.metadata["first_row"], after.metadata["first_row"]) == (0, 2831)
    values = [{signal.name: signal.to_numpy() for signal in record.walk_signals()} for record in (before, after)]
    assert [(len(part["attitude_roll"]), part["attitude_roll"][0]) for part in values] == [
        (2831, 1.528132),
        (600, -2.5),
    ]
    assert values[0]["attitude_roll"].tolist()[-1] == pytest.approx(1.25)
    # The time between the two parts is unknown, so they do not share a clock. Windows start again after the gap.
    assert before.start_time is not after.start_time
    scopes = [(task.inputs[0].metadata["first_row"], task.scope) for task in tasks_of(dataset, "jog_9/sub_19")]
    starts = [(first_row, scope.start_us // 1_000_000) for first_row, scope in scopes if isinstance(scope, TimeSpan)]
    assert starts == [*((0, second) for second in range(0, 54, 6)), (2831, 0), (2831, 6)]


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        ("\n7,1.528132,", "\n7,,", "no finite value of 'attitude.roll' in row 7"),
        ("\n7,1.528132,", "\n7,inf,", "no finite value of 'attitude.roll' in row 7"),
        ("\n7,", "\n8,", "unexpected row number in row 7"),
        ("gravity.x,gravity.y", "gravity.y,gravity.x", "unexpected columns"),
    ],
    ids=["missing-value", "infinite-value", "missing-row", "swapped-columns"],
)
def test_file_that_breaks_an_assumption_is_rejected(tmp_path, old, new, message):
    root = write_source(tmp_path, 1)
    path = root / "A_DeviceMotion_data" / "wlk_7" / "sub_1.csv"
    path.write_text(path.read_text().replace(old, new))

    with pytest.raises(TimeNetConnectorError, match=message) as error:
        MotionSenseConnector().convert(root)
    assert str(path) in str(error.value)


def test_recordings_must_match_the_participants(tmp_path):
    root = write_source(tmp_path, 1, 5)
    (root / "A_DeviceMotion_data" / "jog_9" / "sub_1.csv").unlink()

    with pytest.raises(TimeNetConnectorError, match="jog_9 has recordings of"):
        MotionSenseConnector().convert(root)
