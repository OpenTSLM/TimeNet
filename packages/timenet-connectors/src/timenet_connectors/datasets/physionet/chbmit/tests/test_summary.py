from pathlib import Path

import pytest

from timenet.errors import TimeFFormatError
from timenet.types import TimeInterval
from timenet_connectors.datasets.physionet.chbmit.summary import CaseSummary


_FIXTURES = Path(__file__).parent / "fixtures"


def _summary(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "chb90-summary.txt"
    path.write_text(text, encoding="utf-8")
    return path


def test_a_channel_change_holds_for_the_entries_after_it():
    summary = CaseSummary.from_file(_FIXTURES / "chb21-summary.txt")
    assert [entry.channels for entry in summary.entries] == [
        ("FP1-F7", "T8-P8", "T8-P8"),
        ("FP1-F7", ".", "T8-P8", "ECG"),
    ]


def test_numbered_and_padded_seizure_lines_parse_to_whole_second_intervals():
    entry = CaseSummary.from_file(_FIXTURES / "chb21-summary.txt").entry_for("chb21_02.edf")
    assert entry.seizures == (TimeInterval.seconds(2, 4), TimeInterval.seconds(8, 10))


def test_a_seizure_count_that_disagrees_with_the_listed_seizures_is_refused(tmp_path):
    path = _summary(
        tmp_path,
        "Channels in EDF Files:\nChannel 1: FP1-F7\n\n"
        "File Name: chb90_01.edf\nNumber of Seizures in File: 2\n"
        "Seizure Start Time: 3 seconds\nSeizure End Time: 6 seconds\n",
    )
    with pytest.raises(TimeFFormatError, match="states 2 seizures and lists 1"):
        CaseSummary.from_file(path)


def test_an_unknown_line_is_refused(tmp_path):
    path = _summary(
        tmp_path,
        "Channels in EDF Files:\nChannel 1: FP1-F7\n\nFile Name: chb90_01.edf\nNumber of Seizures in File: 0\n"
        "Seizure Onset: 3 s\n",
    )
    with pytest.raises(TimeFFormatError, match="a line this parser does not know"):
        CaseSummary.from_file(path)


_ENTRY_HEAD = "Channels in EDF Files:\nChannel 1: FP1-F7\n\nFile Name: chb90_01.edf\n"


@pytest.mark.parametrize(
    ("lines", "message"),
    [
        (
            "Number of Seizures in File: 1\nNumber of Seizures in File: 0\n",
            "states its number of seizures twice",
        ),
        (
            "Number of Seizures in File: 1\nSeizure End Time: 6 seconds\nSeizure Start Time: 3 seconds\n",
            "an end with no onset before it",
        ),
        (
            "Number of Seizures in File: 2\nSeizure Start Time: 3 seconds\nSeizure Start Time: 5 seconds\n"
            "Seizure End Time: 6 seconds\nSeizure End Time: 8 seconds\n",
            "an onset before the end of the seizure before it",
        ),
        (
            "Number of Seizures in File: 1\nSeizure 2 Start Time: 3 seconds\nSeizure 2 End Time: 6 seconds\n",
            "numbers seizure 1 as 2",
        ),
        (
            "Number of Seizures in File: 1\nSeizure Start Time: 3 seconds\n",
            "an onset with no end",
        ),
        (
            "Number of Seizures in File: 1\nSeizure Start Time: 6 seconds\nSeizure End Time: 6 seconds\n",
            "ends a seizure at 6 s, not after its onset at 6 s",
        ),
        (
            "Number of Seizures in File: 2\nSeizure Start Time: 1 seconds\nSeizure End Time: 5 seconds\n"
            "Seizure Start Time: 4 seconds\nSeizure End Time: 6 seconds\n",
            "starts a seizure at 4 s, before the one before it ends",
        ),
    ],
    ids=[
        "count twice",
        "end first",
        "two onsets in a row",
        "onset misnumbered",
        "onset left open",
        "empty seizure",
        "overlapping seizures",
    ],
)
def test_an_entry_that_contradicts_itself_is_refused(tmp_path, lines, message):
    with pytest.raises(TimeFFormatError, match=message):
        CaseSummary.from_file(_summary(tmp_path, _ENTRY_HEAD + lines))


def test_an_end_pairs_with_the_onset_before_it_whatever_number_it_states(tmp_path):
    # chb09_08 writes "Seizure 2 Start Time: 9196 seconds", then "Seizure 1 End Time: 9267 seconds".
    path = _summary(
        tmp_path,
        _ENTRY_HEAD + "Number of Seizures in File: 2\n"
        "Seizure 1 Start Time: 3 seconds\nSeizure 1 End Time: 6 seconds\n"
        "Seizure 2 Start Time: 8 seconds\nSeizure 1 End Time: 10 seconds\n",
    )
    assert CaseSummary.from_file(path).entry_for("chb90_01.edf").seizures == (
        TimeInterval.seconds(3, 6),
        TimeInterval.seconds(8, 10),
    )
