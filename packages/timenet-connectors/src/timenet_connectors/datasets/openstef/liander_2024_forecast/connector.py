"""Forecasting tasks from the power measurements of the Dutch grid operator Liander."""

from collections.abc import Iterator, Mapping
from datetime import datetime, timedelta
from fractions import Fraction
from pathlib import Path

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq
from pydantic import ConfigDict, TypeAdapter
import yaml

from timenet.dataset import RegularAxis, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable, build_forecasting_dataset
from timenet_connectors.sources.readers import DataRow


_STEP = timedelta(minutes=15)

_GRID_POWER = TimeSeriesSpec(
    spec_type="grid_active_power",
    name="Active power",
    unit_value=ureg.watt,
    missing=MissingValues(reason=MissingReason.NOT_RECORDED, description="Liander published no value for this step."),
)
_PARK_POWER = TimeSeriesSpec(
    spec_type="normalized_park_power",
    name="Normalized power of a solar or wind park (generation is negative)",
    unit_value=ureg.dimensionless,
)

_VARIABLES = {
    "mv_feeder": ForecastVariable(
        name="active_power",
        spec=_GRID_POWER,
        description="the active power, every 15 minutes, in one medium-voltage cable from a substation in the Netherlands",
    ),
    "station_installation": ForecastVariable(
        name="active_power",
        spec=_GRID_POWER,
        description="the active power, every 15 minutes, of one installation at a substation in the Netherlands",
    ),
    "transformer": ForecastVariable(
        name="active_power",
        spec=_GRID_POWER,
        description="the active power, every 15 minutes, of one transformer at a substation in the Netherlands",
    ),
    "solar_park": ForecastVariable(
        name="normalized_power",
        spec=_PARK_POWER,
        description="the normalized power, every 15 minutes, of one solar park in the Netherlands, "
        "where generation is negative",
    ),
    "wind_park": ForecastVariable(
        name="normalized_power",
        spec=_PARK_POWER,
        description="the normalized power, every 15 minutes, of one wind park in the Netherlands, "
        "where generation is negative",
    ),
}
"""What a target measures, by its group, which is also its folder in the source."""

_DUPLICATE = ("station_installation", "OS Apeldoorn")
"""A target that repeats the transformer of the same substation: 99% of its values in the training period are equal."""


class _Target(DataRow):
    """The entry of a target in ``liander2024_targets.yaml``."""

    model_config = ConfigDict(extra="ignore")

    name: str
    group_name: str
    train_start: datetime
    benchmark_start: datetime


class Liander2024ForecastConnector(
    BaseHuggingFaceConnector,
    hf_repo="OpenSTEF/liander2024-energy-forecasting-benchmark",
    source_revision="dce7fe9bbae0d62288986fa97fa1ee7e9d3b7044",
    source_files={
        "targets": "liander2024_targets.yaml",
        **{group: f"load_measurements/{group}/*.parquet" for group in _VARIABLES},
    },
):
    """Convert the training period of the Liander 2024 benchmark."""

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Build one Record per target, and its forecasting tasks.

        Args:
            files: The list of targets, and the folder of each group.

        Returns:
            The dataset.
        """
        return build_forecasting_dataset(self.metadata(), "power measurements", _series(files))


def _series(files: Mapping[str, Path]) -> Iterator[ForecastSeries]:
    """Yield the training period of each target, without the target that repeats another one."""
    entries = yaml.safe_load(files["targets"].read_text(encoding="utf-8"))
    for target in TypeAdapter(list[_Target]).validate_python(entries):
        if (target.group_name, target.name) == _DUPLICATE:
            continue
        table = pq.read_table(files[target.group_name] / f"{target.name}.parquet", columns=["timestamp", "load"])
        times = pc.field("timestamp")
        table = table.filter((times >= target.train_start) & (times < target.benchmark_start))
        steps = (target.benchmark_start - target.train_start) // _STEP
        if table["timestamp"].to_pylist() != [target.train_start + step * _STEP for step in range(steps)]:
            raise TimeNetConnectorError(f"{target.name}: expected one row every 15 minutes in the training period")
        yield ForecastSeries(
            item_id=f"{target.group_name}/{target.name}",
            axis=RegularAxis(period_us=Fraction(_STEP // timedelta(microseconds=1))),
            targets=((_VARIABLES[target.group_name], table["load"].cast(pa.float32()).combine_chunks()),),
            metadata={"group": target.group_name, "start": target.train_start.isoformat(), "time_zone": "UTC"},
        )


CONNECTOR = Liander2024ForecastConnector
