"""Build the Records of one window: the history, the future covariates, and the future of the main series.

A Causal Chambers window has a fourth Record, which holds the median-filtered target that only its T3 prompt shows.

The time axes differ by source:

- PSML is hourly, and a window's Records share one timeline. The history starts at index 0 and the horizon at the
  history's length. The published times have no time zone, so the Records have no absolute start; the history keeps
  ``time_start`` in its metadata.
- Causal Chambers is sampled once a second, and a window's Records share one timeline: each value sits at its
  published timestamp, counted from 1970-01-01, the zero of the experiment clock. The horizon starts some seconds after
  the history ends, as published.
- FreshRetailNet has no dates, and its days skip the night, so its Signals are ordinal. Each Record counts its steps
  from zero, so the history and the horizon share no timeline.

Units come only from the authors' field meanings in the prompts. A field meaning that names a unit gives that unit. One
that calls the value unitless, normalized, a multiplier, an index or a flag makes it dimensionless. Every other
channel has no unit, which means unknown.
"""

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from fractions import Fraction
from itertools import pairwise
from typing import Any, Protocol

import pint

from timenet.dataset import OrdinalAxis, Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import MissingReason, MissingValues, TimeOrigin, TimeSeriesSpec, ureg
from timenet_connectors.datasets.melady.temporalbench.rows import SeriesValues, SourceDataset, Window
from timenet_connectors.datasets.melady.temporalbench.series import (
    HISTORY_CHANNELS,
    MAIN_SERIES,
    MEDIAN_FILTER_CHANNEL,
    WindowSeries,
)


_HOUR = timedelta(hours=1)
_SECOND = timedelta(seconds=1)
_PSML_TIME_FORMAT = "%Y-%m-%d %H:%M:%S"
_CHAMBER_CLOCK_ZERO = datetime(1970, 1, 1, tzinfo=UTC)
"""The zero of the Causal Chambers experiment clock, which its timestamps count from."""
_PSML_MISSING = MissingValues(reason=MissingReason.NOT_RECORDED, description="The release has NaN for this hour.")
_CHAMBER_MISSING = MissingValues(
    reason=MissingReason.NOT_RECORDED, description="The release has a null for this one-second sample."
)
_STOCK_OUT_MISSING = MissingValues(
    reason=MissingReason.NOT_RECORDED,
    description="A stock-out. The authors' field meanings say: NaN means stock-out (demand unobserved).",
)
_WATT_PER_SQUARE_METER = ureg.watt / ureg.meter**2

_CHANNEL_UNITS: Mapping[SourceDataset, Mapping[str, pint.Unit | None]] = {
    "PSML": {
        "load_power": ureg.dimensionless,
        "DHI": _WATT_PER_SQUARE_METER,
        "DNI": _WATT_PER_SQUARE_METER,
        "GHI": _WATT_PER_SQUARE_METER,
        "Relative Humidity": ureg.percent,
        "Solar Zenith Angle": ureg.degree,
        "Temperature": ureg.degC,
        "Wind Speed": ureg.meter / ureg.second,
        "avg_temperature": None,
        "time_position_in_day": ureg.dimensionless,
    },
    "causal_chambers": {
        "pressure_downwind": None,
        "pressure_upwind": None,
        "pressure_ambient": None,
        "speed_in": None,
        "speed_out": None,
        "current_in": ureg.ampere,
        "current_out": None,
        "load_in": ureg.dimensionless,
        "load_out": None,
        "hatch_state": ureg.dimensionless,
        MEDIAN_FILTER_CHANNEL: None,
    },
    "freshretailnet": {
        "sales_censored": None,
        "discount": ureg.dimensionless,
        "holiday_flag": ureg.dimensionless,
        "precipitation": None,
        "avg_temperature": None,
        "time_position_in_day": ureg.dimensionless,
    },
}
"""The unit of each channel, from the field meanings; ``None`` for unknown."""

_CHANNEL_MISSING: Mapping[SourceDataset, Mapping[str, MissingValues]] = {
    "PSML": {channel: _PSML_MISSING for channel in HISTORY_CHANNELS["PSML"] if channel != "time_position_in_day"},
    "causal_chambers": dict.fromkeys(HISTORY_CHANNELS["causal_chambers"], _CHAMBER_MISSING),
    "freshretailnet": {"sales_censored": _STOCK_OUT_MISSING},
}
"""Why a channel has missing timesteps, for each channel that has them in the release."""

_EVENT_META_KEYS: Mapping[SourceDataset, tuple[str, ...]] = {
    "PSML": ("event", "event_meta"),
    "causal_chambers": ("controls_changed", "t_event"),
    "freshretailnet": ("event",),
}
"""The ``meta`` fields that describe the event in the forecast horizon. The future covariates keep them."""
_PATH_META_KEYS = ("source", "paths")
"""The ``meta`` fields that hold file paths on the authors' machines. No Record keeps them."""

_CHANNEL_SPECS: Mapping[SourceDataset, Mapping[str, TimeSeriesSpec]] = {
    source: {
        channel: TimeSeriesSpec(
            spec_type=f"temporalbench_{source.lower()}_{channel.lower().replace(' ', '_')}",
            name=f"{source} {channel}",
            unit_value=unit,
            dtype="float64",
            missing=_CHANNEL_MISSING[source].get(channel),
        )
        for channel, unit in units.items()
    }
    for source, units in _CHANNEL_UNITS.items()
}


@dataclass(frozen=True)
class WindowRecords:
    """The Records of one window, added to the dataset."""

    history: Record
    future_covariates: Record
    future: Record
    """The main series over the forecast horizon: the forecasting target."""
    median_filter: Record | None
    """The Causal Chambers median-filtered target, which only T3 prompts show; ``None`` for the other sources."""

    def history_signal(self, name: str) -> Signal:
        """Return the history Signal with this name.

        Args:
            name: The Signal's name.

        Returns:
            The Signal.
        """
        return next(signal for signal in self.history.walk_signals() if signal.name == name)


def add_window_records(dataset: TimeFDataset, window: Window, series: WindowSeries) -> WindowRecords:
    """Build the Records of a window and add them to the dataset.

    Args:
        dataset: The dataset.
        window: The window.
        series: The window's series.

    Returns:
        The added Records.
    """
    source = window.source_dataset
    origin = TimeOrigin()
    main = MAIN_SERIES[source]
    meta = window.rows["T2"].meta
    history_meta = {
        key: value for key, value in meta.items() if key not in {*_PATH_META_KEYS, *_EVENT_META_KEYS[source]}
    }
    event_meta = {key: meta[key] for key in _EVENT_META_KEYS[source] if key in meta}
    place = _signal_placer_for(window, series)

    def add_record(role: str, signals: list[Signal], extra_metadata: Mapping[str, Any]) -> Record:
        record = Record(
            sources=[Source(source, signals=signals)],
            start_time=origin,
            metadata={
                "role": role,
                "sample_id": window.sample_id,
                "source_dataset": source,
                "source_sample_id": window.rows["T2"].source_sample_id,
                **extra_metadata,
            },
        )
        return dataset.add_record(record)

    history = add_record(
        "history",
        [place(channel, series.history[channel], future=False) for channel in HISTORY_CHANNELS[source]],
        {"source_meta": history_meta},
    )
    future_covariates = add_record(
        "future_covariates",
        [
            place(channel, series.future_covariates[channel], future=True)
            for channel in HISTORY_CHANNELS[source]
            if channel != main
        ],
        {"source_event": event_meta},
    )
    future = add_record("future", [place(main, series.future, future=True)], {})
    median_filter_record = None
    if series.median_filter is not None:
        median_filter_record = add_record(
            "history_median_filter", [place(MEDIAN_FILTER_CHANNEL, series.median_filter, future=False)], {}
        )
    return WindowRecords(
        history=history, future_covariates=future_covariates, future=future, median_filter=median_filter_record
    )


class _SignalPlacer(Protocol):
    """Builds a Signal of one window on the axis of the history or of the horizon."""

    def __call__(self, channel: str, values: SeriesValues, *, future: bool) -> Signal: ...


def _signal_placer_for(window: Window, series: WindowSeries) -> _SignalPlacer:
    """Return a function that builds a Signal of the window on the history's or the horizon's axis.

    Raises:
        TimeNetConnectorError: If a PSML window's times do not span its steps, or Causal Chambers timestamps are not
            one second apart with the horizon after the history.
    """
    source = window.source_dataset
    n_history = len(series.history[MAIN_SERIES[source]])
    if source == "PSML":
        n_hours = _psml_hour_count(window.rows["T2"].meta, window.sample_id)
        if n_hours != n_history + len(series.future):
            raise TimeNetConnectorError(
                f"window {window.sample_id}: time_start to time_end spans {n_hours} hours, not "
                f"{n_history} + {len(series.future)} steps"
            )
        return _regular_placer(source, _HOUR, history_start=0, future_start=n_history)
    if source == "causal_chambers":
        history_start = _chamber_start_seconds(series.history_timestamps or [], window.sample_id)
        future_start = _chamber_start_seconds(series.future_timestamps or [], window.sample_id)
        if future_start < history_start + n_history:
            raise TimeNetConnectorError(f"window {window.sample_id}: the horizon starts before the history ends")
        return _regular_placer(source, _SECOND, history_start=history_start, future_start=future_start)

    def place_in_order(channel: str, values: SeriesValues, *, future: bool) -> Signal:
        del future  # an ordinal Signal has no place on a timeline
        return Signal.from_values(values, spec=_CHANNEL_SPECS[source][channel], name=channel, time_axis=OrdinalAxis())

    return place_in_order


def _regular_placer(
    source: SourceDataset, period: timedelta, *, history_start: int, future_start: int
) -> _SignalPlacer:
    """Return a function that builds a Signal on a regular axis, starting at the history's or the horizon's index.

    Returns:
        The function.
    """
    period_us = Fraction(period // timedelta(microseconds=1))

    def place_regularly(channel: str, values: SeriesValues, *, future: bool) -> Signal:
        axis = RegularAxis(period_us=period_us, start_index=future_start if future else history_start)
        return Signal.from_values(values, spec=_CHANNEL_SPECS[source][channel], name=channel, time_axis=axis)

    return place_regularly


def _psml_hour_count(meta: Mapping[str, Any], sample_id: str) -> int:
    """Check that a PSML window is hourly and return how many hours its history and horizon span.

    Returns:
        The number of hours from ``time_start`` to ``time_end``, both included.

    Raises:
        TimeNetConnectorError: If the window is not hourly, its times are not in the published format, or they are
            not a whole number of hours apart.
    """
    if meta.get("freq") != "60T":
        raise TimeNetConnectorError(f"window {sample_id}: expected hourly data, found freq {meta.get('freq')!r}")
    try:
        start = datetime.strptime(meta["time_start"], _PSML_TIME_FORMAT)
        end = datetime.strptime(meta["time_end"], _PSML_TIME_FORMAT)
    except (KeyError, TypeError, ValueError) as exc:
        raise TimeNetConnectorError(f"window {sample_id}: cannot read time_start and time_end: {exc}") from exc
    if (end - start) % _HOUR:
        raise TimeNetConnectorError(
            f"window {sample_id}: time_start and time_end are not a whole number of hours apart"
        )
    return (end - start) // _HOUR + 1


def _chamber_start_seconds(timestamps: list[str], sample_id: str) -> int:
    """Check that Causal Chambers timestamps are whole seconds, one second apart, and return the first one.

    Returns:
        The first timestamp, in seconds from the experiment clock's zero.

    Raises:
        TimeNetConnectorError: If a timestamp is not an ISO time in UTC, or the timestamps are not whole consecutive
            seconds.
    """
    moments = []
    for timestamp in timestamps:
        try:
            moment = datetime.fromisoformat(timestamp)
        except ValueError as exc:
            raise TimeNetConnectorError(f"window {sample_id}: {timestamp!r} is not an ISO time") from exc
        if moment.utcoffset() != timedelta(0):
            raise TimeNetConnectorError(f"window {sample_id}: {timestamp!r} is not in UTC")
        moments.append(moment)
    start = moments[0] - _CHAMBER_CLOCK_ZERO
    if start % _SECOND or any(later - earlier != _SECOND for earlier, later in pairwise(moments)):
        raise TimeNetConnectorError(f"window {sample_id}: the timestamps are not whole seconds one second apart")
    return start // _SECOND
