from pathlib import Path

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


_ENTRY_HEAD = "Channels in EDF Files:\nChannel 1: FP1-F7\n\nFile Name: chb90_01.edf\n"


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
