"""Forecasting tasks from the electrical power of a micro gas turbine."""

from collections.abc import Iterator
from itertools import pairwise
from pathlib import Path
import zipfile

import pyarrow as pa
from typing_extensions import override

from timenet.connectors import BaseConnector
from timenet.dataset import OrdinalAxis, TimeFDataset
from timenet.types import TimeSeriesSpec, ureg
from timenet_connectors.download import ensure_archive
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable, build_forecasting_dataset
from timenet_connectors.sources.readers import CsvDataReader, DataRow


_ARCHIVE_URL = "https://archive.ics.uci.edu/static/public/994/micro+gas+turbine+electrical+energy+prediction.zip"
_ARCHIVE_SHA256 = "9a5b3fa76e24076c914b73378467539a550641e280015f5e2e88510b493f530f"
_TRAIN_EXPERIMENTS = (1, 9, 20, 21, 23, 24)
_LONGEST_STEP_S = 2.0
"""The longest time between two samples of one series. A longer one means that samples are missing."""

_POWER = ForecastVariable(
    name="electrical_power",
    spec=TimeSeriesSpec(
        spec_type="micro_gas_turbine_electrical_power", name="Electrical output power", unit_value=ureg.watt
    ),
    description="the electrical output power of a micro gas turbine, sampled about once per second",
)
_CONTROL_VOLTAGE = ForecastVariable(
    name="control_voltage",
    spec=TimeSeriesSpec(
        spec_type="micro_gas_turbine_control_voltage", name="Input control voltage", unit_value=ureg.volt
    ),
    description="the voltage that the experimenters set to control a micro gas turbine",
)


class _Row(DataRow):
    """One sample of an experiment."""

    time: float
    """The time in seconds."""
    input_voltage: float
    el_power: float


class MicroGasTurbineForecastConnector(BaseConnector[Path]):
    """Convert the training experiments of Bielski et al. (2024)."""

    @override
    async def download_async(self, cache_dir: Path) -> Path:
        """Download the archive and extract the training experiments, which are in an inner archive.

        Args:
            cache_dir: The folder for the archives and their contents.

        Returns:
            The folder with one table per training experiment.
        """
        folder = await ensure_archive(_ARCHIVE_URL, cache_dir, sha256=_ARCHIVE_SHA256)
        with zipfile.ZipFile(folder / "train.zip") as archive:
            archive.extractall(folder)
        return folder / "train"

    def convert(self, folder: Path) -> TimeFDataset:
        """Build a Record for each part of an experiment without missing samples, and its forecasting tasks.

        Args:
            folder: The folder with one table per training experiment.

        Returns:
            The dataset.
        """
        series = (part for number in _TRAIN_EXPERIMENTS for part in _parts(number, folder / f"ex_{number}.csv"))
        return build_forecasting_dataset(self.metadata(), "micro gas turbine", series)


def _parts(experiment: int, path: Path) -> Iterator[ForecastSeries]:
    """Yield the parts of an experiment between the places where samples are missing."""
    rows = list(CsvDataReader(path, _Row).iter_rows())
    gaps = [
        step for step, (row, after) in enumerate(pairwise(rows), start=1) if after.time - row.time > _LONGEST_STEP_S
    ]
    for number, (start, stop) in enumerate(pairwise([0, *gaps, len(rows)]), start=1):
        part = rows[start:stop]
        yield ForecastSeries(
            item_id=f"experiment_{experiment}_part_{number}",
            axis=OrdinalAxis(),
            targets=((_POWER, pa.array([row.el_power for row in part], pa.float32())),),
            past_covariates=((_CONTROL_VOLTAGE, pa.array([row.input_voltage for row in part], pa.float32())),),
            metadata={"experiment": experiment, "start_s": part[0].time, "end_s": part[-1].time},
        )


CONNECTOR = MicroGasTurbineForecastConnector
