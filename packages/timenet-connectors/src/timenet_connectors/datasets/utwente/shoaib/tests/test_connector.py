from collections.abc import Callable, Sequence
from pathlib import Path

import pytest

from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import Split, TimeInterval
from timenet.types.text import read_value
from timenet_connectors.datasets.utwente.shoaib import connector
from timenet_connectors.datasets.utwente.shoaib.connector import ParticipantFile, ShoaibConnector
from timenet_connectors.datasets.utwente.shoaib.joints import JOINT_LINES


# The two header lines of the release.
TITLES = (
    "Left_pocket,,,,,,,,,,,,,,Right_pocket,,,,,,,,,,,,,,Wrist,,,,,,,,,,,,,,Upper_arm,,,,,,,,,,,,,,Belt,,,,,,,,,,,,,"
)
COLUMNS = ",".join(["time_stamp,Ax,Ay,Az,Lx,Ly,Lz,Gx,Gy,Gz,Mx,My,Mz,"] * 5)
SIGNALS = [
    f"{sensor}_{axis}"
    for sensor in ("accelerometer", "linear_acceleration", "gyroscope", "magnetometer")
    for axis in "xyz"
]
PLACEMENTS = ["left jeans pocket", "right jeans pocket", "right wrist", "right upper arm", "belt clip"]


def reading(row: int, phone: int, channel: int) -> float:
    """Return a value that tells its row, phone and channel."""
    return round(row + phone / 10 + channel / 1000, 3)


def write_file(
    root: Path, participant: int, stretches: Sequence[tuple[str, int]], edit: Callable[[str], str] = str
) -> ParticipantFile:
    """Write a file in the layout of the release, with a number of rows for each label."""
    labels = [label for label, n_rows in stretches for _ in range(n_rows)]
    lines = [TITLES, COLUMNS]
    for row, label in enumerate(labels):
        phones = [
            ",".join(["1.39E+12", *(str(reading(row, phone, channel)) for channel in range(12))]) for phone in range(5)
        ]
        lines.append(",,".join(phones) + f",{label}")
    file = ParticipantFile(root, participant)
    file.path.write_text(edit("\r\n".join(lines) + "\r\n"), encoding="ascii", newline="")
    return file


def convert(*files: ParticipantFile) -> TimeFDataset:
    return ShoaibConnector().convert(list(files))


def value_of(record: Record, key: str) -> object:
    [value] = [read_value(annotation.value) for annotation in record.annotations if annotation.key == key]
    return value


def test_each_signal_reads_its_own_column_and_rows(tmp_path):
    dataset = convert(write_file(tmp_path, 1, [("walking", 3), ("sitting", 4)]))

    assert len(dataset.records) == 10
    for number, record in enumerate(dataset.records):
        rows, phone = (range(3), number) if number < 5 else (range(3, 7), number - 5)
        assert str(value_of(record, "placement")).startswith(PLACEMENTS[phone])
        assert {signal.name: signal.to_arrow().to_pylist() for signal in record.walk_signals()} == {
            name: [reading(row, phone, channel) for row in rows] for channel, name in enumerate(SIGNALS)
        }


def test_joined_recordings_become_separate_records(tmp_path, monkeypatch):
    # The readings start on line 3, so line 353 is after 350 rows of standing.
    monkeypatch.setitem(JOINT_LINES, 1, (353,))
    dataset = convert(write_file(tmp_path, 1, [("standing", 1000), ("jogging", 299)]))

    records = dataset.records[::5]
    assert [(value_of(record, "activity"), record.metadata["first_line"]) for record in records] == [
        ("standing", 3),
        ("standing", 353),
        ("jogging", 1003),
    ]
    # The phones are not in step, so no two Records share a clock. The metadata tells which belong together.
    assert len({id(record.start_time) for record in dataset.records}) == 15
    assert [(record.metadata["file"], record.metadata["first_line"]) for record in dataset.records] == [
        ("Participant_1.csv", line) for line in (3, 353, 1003) for _ in range(5)
    ]
    # Windows start again at the joint, and the rest of each recording gets no task.
    windows = []
    for task in dataset.tasks:
        if task.inputs[0] in records:
            assert isinstance(task.scope, TimeInterval)
            windows.append((task.inputs[0].metadata["first_line"], task.scope.start_us, task.scope.exclusive_end))
    assert windows == [(3, 0, 6_000_000), (353, 0, 6_000_000), (353, 6_000_000, 12_000_000)]


def test_participant_decides_the_split_and_the_misspelled_label_of_participant_8_is_known(tmp_path):
    label_by_participant = {6: "upstairs", 7: "upstairs", 8: "upsatirs", 9: "upstairs", 10: "upstairs"}
    files = [write_file(tmp_path, participant, [(label, 300)]) for participant, label in label_by_participant.items()]
    dataset = convert(*files)

    splits = {str(value_of(task.inputs[0], "subject_ids")): task.split for task in dataset.tasks}
    assert list(splits.values()) == [Split.TRAIN, Split.VALIDATION, Split.TRAIN, Split.TEST, Split.TEST]
    assert {read_value(target) for task in dataset.tasks for target in task.targets or ()} == {"walking upstairs"}


def test_layout_check_finds_a_missing_row_and_another_order(tmp_path, monkeypatch):
    monkeypatch.setattr(connector, "ROWS_PER_ACTIVITY", 3)
    labels = ["walking", "standing", "jogging", "sitting", "biking", "upstairs", "downstairs"]
    write_file(tmp_path, 1, [(label, 3) for label in labels]).check_layout()

    file = write_file(tmp_path, 2, [(label, 2 if label == "sitting" else 3) for label in labels])
    with pytest.raises(TimeNetConnectorError, match=r"found .*2 rows of sitting"):
        file.check_layout()
    file = write_file(tmp_path, 3, [(label, 3) for label in ("standing", "walking", *labels[2:])])
    with pytest.raises(TimeNetConnectorError, match=r"found 3 rows of standing, 3 rows of walking"):
        file.check_layout()


@pytest.mark.parametrize(
    ("edit", "message"),
    [
        (lambda text: text.replace("Ax,Ay", "Ay,Ax", 1), "line 2: unexpected header"),
        (lambda text: text.replace(",Wrist,", ",Belt,"), "line 1: unexpected header"),
        (lambda text: text.replace(",sitting", ",lying", 1), "line 5: unknown label 'lying'"),
        (lambda text: text.replace(",1.205,", ",,"), "line 4: no finite number in column Wrist/Lz"),
        (lambda text: text.replace(",1.205,", ",inf,"), "line 4: no finite number in column Wrist/Lz"),
        (lambda text: text.replace("walking\r\n", "walking\r\n\r\n", 1), "line 4: no finite number"),
        (lambda text: text.replace(",1.205,", ",n/a?,"), "Participant_1.csv: .*n/a?"),
    ],
    ids=["swapped-axes", "swapped-phones", "unknown-label", "empty-cell", "infinite", "empty-line", "not-a-number"],
)
def test_file_that_differs_from_the_release_is_rejected(tmp_path, edit, message):
    file = write_file(tmp_path, 1, [("walking", 2), ("sitting", 2)], edit)
    with pytest.raises(TimeNetConnectorError, match=message):
        convert(file)
