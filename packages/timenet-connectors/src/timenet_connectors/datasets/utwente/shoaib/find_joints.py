"""Find the joints between separate recordings in the files of the Shoaib dataset.

Each file holds 9,000 rows per activity. Many of these stretches consist of shorter recordings that
the authors joined without a mark. At a joint, the readings of all five phones jump in the same row.
Movement does not cause this: the phones are shifted against each other by up to 4.4 seconds, so a
real event is in a different row for each phone.

For each row, the script ranks the jump of each phone among all rows of the stretch, and adds up
``-log10(rank / rows)`` over the phones. The maximum is 19.8. The release has 74 rows with a score of
at least 16.4 and no other row above 10.4, so any threshold between them gives the same joints.

Run it with the extracted release to print the table of ``joints.py``::

    uv run python find_joints.py <directory with the Participant_*.csv files>
"""

from pathlib import Path
import sys

import numpy as np
from numpy.typing import NDArray

from timenet_connectors.datasets.utwente.shoaib.connector import FIRST_DATA_LINE, PARTICIPANTS, ParticipantFile
from timenet_connectors.datasets.utwente.shoaib.sensors import POSITIONS, Position


THRESHOLD = 13.0
NEIGHBORS = 3
"""A jump counts only as far as it is larger than the changes in this number of rows on each side."""


def rank_jumps(vectors: NDArray[np.float64]) -> NDArray[np.float64]:
    """Rank the change from each row to the next one, compared with the changes around it.

    Args:
        vectors: Three axes for each row.

    Returns:
        ``-log10(rank / rows)`` for each change, where the largest jump has rank 1. It is 0 near the ends.
    """
    change = np.linalg.norm(np.diff(vectors, axis=0), axis=1)
    windows = np.lib.stride_tricks.sliding_window_view(change, 2 * NEIGHBORS + 1)
    around = np.delete(windows, NEIGHBORS, axis=1).max(axis=1)
    jump = change[NEIGHBORS:-NEIGHBORS] / (around + np.median(change) / 2)
    ranks = np.empty(len(jump))
    ranks[np.argsort(-jump)] = np.arange(1, len(jump) + 1)
    scores = np.zeros(len(change))
    scores[NEIGHBORS:-NEIGHBORS] = -np.log10(ranks / len(vectors))
    return scores


def score_phone(file: ParticipantFile, position: Position, first: int, n_rows: int) -> NDArray[np.float64]:
    """Score the jumps of one phone in one stretch, in the magnetic field or in the direction of gravity.

    Returns:
        One score for each change from a row to the next one.
    """

    def read(header: str) -> NDArray[np.float64]:
        columns = [file.read_channel(position, f"{header}{axis}", first, n_rows).to_numpy() for axis in "xyz"]
        return np.stack(columns, axis=1)

    return np.maximum(rank_jumps(read("M")), rank_jumps(read("A") - read("L")))


def find_joint_lines(file: ParticipantFile) -> tuple[int, ...]:
    """Find the lines at which another recording of the same activity starts.

    Returns:
        The line numbers in the CSV file.
    """
    lines = []
    for stretch in file.find_stretches():
        scores = sum(score_phone(file, position, stretch.first_row, stretch.n_rows) for position in POSITIONS)
        lines += [stretch.first_row + int(row) + 1 + FIRST_DATA_LINE for row in np.flatnonzero(scores > THRESHOLD)]
    return tuple(lines)


def main() -> None:
    """Print the joints of each file in the directory that the first argument names."""
    root = Path(sys.argv[1])
    for participant in PARTICIPANTS:
        print(f"    {participant}: {find_joint_lines(ParticipantFile(root, participant))},")


if __name__ == "__main__":
    main()
