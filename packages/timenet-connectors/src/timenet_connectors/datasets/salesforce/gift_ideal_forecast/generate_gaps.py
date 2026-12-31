"""Find the hours without a sensor reading and write them to ``gaps.json.xz``.

Usage: ``python generate_gaps.py <hourly_readings> <ideal>``

``hourly_readings`` is the folder of that name in ``auxiliarydata.zip`` of the IDEAL Household Energy Dataset
(https://doi.org/10.7488/ds/2836). ``ideal`` is the folder with the ``data-*.arrow`` shards of GIFT-Eval Pretrain.
"""

from datetime import datetime, timedelta
import gzip
import json
import lzma
from pathlib import Path
import sys

from timenet_connectors.datasets.salesforce.gift_ideal_forecast.connector import GAPS_PATH, IdealForecastConnector


def find_gaps(readings: Path, first_hour: datetime, n_steps: int) -> list[tuple[int, int]]:
    """Return the step ranges ``[start, stop)`` that have no hourly reading.

    Args:
        readings: A gzipped CSV file with the start of the hour in UTC and the mean power.
        first_hour: The start of the first hour of the series.
        n_steps: The number of hours in the series.

    Returns:
        The ranges in time order.
    """
    with gzip.open(readings, "rt") as file:
        hours = {datetime.fromisoformat(line.split(",")[0]) for line in file}
    gaps: list[tuple[int, int]] = []
    for step in range(n_steps):
        if first_hour + timedelta(hours=step) in hours:
            continue
        if gaps and gaps[-1][1] == step:
            gaps[-1] = (gaps[-1][0], step + 1)
        else:
            gaps.append((step, step + 1))
    return gaps


def main() -> None:
    """Write the gaps of all items."""
    hourly_readings, shards = map(Path, sys.argv[1:])
    gaps = {}
    for row in IdealForecastConnector.rows(shards):
        (path,) = hourly_readings.glob(f"{row.item_id}_*_electric-mains_electric-combined.csv.gz")
        gaps[row.item_id] = find_gaps(path, row.start - timedelta(hours=1), len(row.targets[0]))
    GAPS_PATH.write_bytes(lzma.compress(json.dumps(gaps).encode()))


if __name__ == "__main__":
    main()
