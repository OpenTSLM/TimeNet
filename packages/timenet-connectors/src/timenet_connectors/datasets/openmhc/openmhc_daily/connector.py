"""Convert a local OpenMHC release to one record per run of consecutive participant-days.

OpenMHC is behind a Dataverse guestbook and a data use agreement, so the connector never downloads
it. Point ``OPENMHC_DATA_DIR`` (or OpenMHC's own ``MHC_DATA_DIR``) at the release root, the folder
with ``dataset_version.json``.

The full release and its XS development subset share one layout, so both use this connector; the
XS connector only names another variant on another card.
"""

from datetime import date
from fractions import Fraction
from functools import partial
import os
from pathlib import Path
from typing import ClassVar

import numpy as np
import pyarrow as pa

from timenet.connectors import BaseConnector
from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.dataset.axis import RegularAxis
from timenet.errors import TimeNetConnectorError
from timenet.types import (
    Annotation,
    MissingReason,
    MissingValues,
    TimeInterval,
    TimeOrigin,
    TimeSeriesSpec,
    ureg,
)
from timenet_connectors.datasets.openmhc.openmhc_daily import source_data
from timenet_connectors.datasets.openmhc.openmhc_daily.source_data import CHANNELS, MINUTES_PER_DAY, Run


ENV_VARS = ("OPENMHC_DATA_DIR", "MHC_DATA_DIR")
"""The environment variables that name the release root, in order of precedence."""

_US_PER_DAY = 86_400_000_000
_RATE_HZ = Fraction(1, 60)
_MISSING = MissingValues(
    reason=MissingReason.NOT_RECORDED,
    description="OpenMHC stores NaN where HealthKit recorded nothing for the channel.",
)


_STEPS = TimeSeriesSpec(
    spec_type="step_count",
    name="Steps per minute",
    unit_value=ureg.count / ureg.minute,
    dtype="float32",
    missing=_MISSING,
)
_DISTANCE = TimeSeriesSpec(
    spec_type="distance",
    name="Walking and running distance per minute",
    unit_value=ureg.meter / ureg.minute,
    dtype="float32",
    missing=_MISSING,
)
_FLIGHTS = TimeSeriesSpec(
    spec_type="flights_climbed",
    name="Flights climbed per minute",
    unit_value=ureg.count / ureg.minute,
    dtype="float32",
    missing=_MISSING,
)
# OpenMHC's channel_units says bpm, but the values are beats per second (a median near 1.1).
_HEART_RATE = TimeSeriesSpec(
    spec_type="heart_rate", name="Heart rate", unit_value=ureg.second**-1, dtype="float32", missing=_MISSING
)
_ACTIVE_ENERGY = TimeSeriesSpec(
    spec_type="active_energy",
    name="Active energy burned per minute",
    unit_value=ureg.calorie / ureg.minute,
    dtype="float32",
    missing=_MISSING,
)
_STATE = TimeSeriesSpec(spec_type="state", name="On/off state", unit_value=None, dtype="bool", missing=_MISSING)

_SPECS = {
    "StepCount": _STEPS,
    "DistanceWalkingRunning": _DISTANCE,
    "FlightsClimbed": _FLIGHTS,
    "HeartRate": _HEART_RATE,
    "ActiveEnergyBurned": _ACTIVE_ENERGY,
}
_SOURCES = (
    ("iPhone", "hk_iphone:"),
    ("Apple Watch", "hk_watch:"),
    ("HealthKit sleep and workouts", ("sleep:", "workout:")),
)
_NONWEAR_DESCRIPTION = "Minutes of the day that OpenMHC counts as non-wear of the Apple Watch."
_FIRST_DAY_DESCRIPTION = (
    "The local calendar date of the record's first minute. The release gives dates without a time zone, "
    "so the record's origin has no absolute timestamp."
)


def _spec_of(channel: str) -> TimeSeriesSpec:
    if source_data.is_state(channel):
        return _STATE
    return _SPECS[channel.rsplit("Identifier", 1)[1]]


class _DayReader:
    """Read the values of a run for the signals that load lazily.

    It keeps the last run it read, since one read returns every channel of the run.
    """

    def __init__(self, table: pa.Table) -> None:
        self._table = table
        self._last: tuple[tuple[int, ...], np.ndarray] | None = None

    def read(self, run: Run, channel: int) -> pa.Array:
        """Return one channel of a run, its days in order.

        Returns:
            Float32 values, or booleans for a state channel, with nulls where OpenMHC stores NaN.
        """
        if self._last is None or self._last[0] != run.rows:
            self._last = None
            self._last = (run.rows, source_data.read_values(self._table, run.rows))
        values = self._last[1][:, channel, :].reshape(-1)
        missing = np.isnan(values)
        if source_data.is_state(CHANNELS[channel]):
            return pa.array(values == 1, type=pa.bool_(), mask=missing)
        return pa.array(values, type=pa.float32(), mask=missing)


def _release_root() -> Path:
    for name in ENV_VARS:
        value = os.environ.get(name)
        if value:
            root = Path(value).expanduser()
            if not root.is_dir():
                raise TimeNetConnectorError(f"{name}={value} is not a directory")
            return root
    raise TimeNetConnectorError(
        f"OpenMHC needs a data use agreement, so this connector reads a local copy: set {' or '.join(ENV_VARS)} "
        "to the release root (see the dataset card's access_url)"
    )


class OpenMhcDailyConnector(BaseConnector[Path]):
    """Build OpenMHC from a local copy of the release."""

    VARIANT: ClassVar[str] = "full"
    """The variant that the release marker must name."""

    def download(self, cache_dir: Path) -> Path:
        """Find the local release and check that it is the revision the dataset card describes.

        Returns:
            The release root.

        Raises:
            TimeNetConnectorError: If no root is set, or its marker names another variant or revision.
        """
        del cache_dir  # nothing to fetch: the release stays where the user installed it
        root = _release_root()
        marker = source_data.read_marker(root)
        if marker.get("version") != self.VARIANT:
            raise TimeNetConnectorError(f"{root} holds OpenMHC {marker.get('version')!r}, not {self.VARIANT!r}")
        revision = self.metadata().source_revision
        if marker.get("dataset_revision") != revision:
            raise TimeNetConnectorError(
                f"{root} is OpenMHC revision {marker.get('dataset_revision')!r}, the dataset card describes {revision!r}"
            )
        return root

    def convert(self, root: Path, /) -> TimeFDataset:
        """Convert the release to one record per run of consecutive days.

        Args:
            root: The release root.

        Returns:
            The dataset, with no tasks.
        """
        table = source_data.open_days(root)
        split_of = source_data.read_splits(root)
        nonwear = table.column("total_nonwear_minutes").to_pylist()
        reader = _DayReader(table)
        dataset = TimeFDataset(metadata=self.metadata())
        origins: dict[str, tuple[TimeOrigin, date]] = {}
        for run in source_data.find_runs(table):
            # The runs of a participant share one origin at their first day, so the gaps between them stay exact.
            origin, first_day = origins.setdefault(run.participant, (TimeOrigin(), run.first_day))
            offset_us = (run.first_day - first_day).days * _US_PER_DAY
            axis = RegularAxis.from_rate_hz(_RATE_HZ, offset_us=offset_us)
            n_values = len(run.rows) * MINUTES_PER_DAY
            signals = {
                channel: Signal.from_loader(
                    name=channel,
                    spec=_spec_of(channel),
                    time_axis=axis,
                    n_values=n_values,
                    loader=partial(reader.read, run, index),
                )
                for index, channel in enumerate(CHANNELS)
            }
            sources = [
                Source(name, signals=[signal for channel, signal in signals.items() if channel.startswith(prefix)])
                for name, prefix in _SOURCES
            ]
            annotations = [
                Annotation("subject_ids", value=[run.participant]),
                Annotation("first_day", value=run.first_day.isoformat(), description=_FIRST_DAY_DESCRIPTION),
                *(
                    Annotation(
                        "nonwear_minutes",
                        value=float(nonwear[row]),
                        unit=ureg.minute,
                        span=TimeInterval.micros(offset_us + day * _US_PER_DAY, offset_us + (day + 1) * _US_PER_DAY),
                        description=_NONWEAR_DESCRIPTION,
                    )
                    for day, row in enumerate(run.rows)
                ),
            ]
            if run.participant in split_of:
                annotations.append(Annotation("split", value=split_of[run.participant]))
            dataset.add_record(
                Record(
                    start_time=origin,
                    sources=sources,
                    annotations=annotations,
                    metadata={"participant": run.participant, "first_day": run.first_day.isoformat()},
                )
            )
        return dataset


CONNECTOR = OpenMhcDailyConnector
