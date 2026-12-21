"""Read the series of a window and check every data block that its prompts serialize against them.

The T2 row's structured fields hold the series: ``input.history``, ``input.future_covariates`` and ``ground_truth``.
T4 must hold the same series. The prompts of all four tiers serialize parts of them again, and
:func:`check_data_blocks` compares each one. Two prompts differ from the stored series on purpose:

- PSML T3 prompts round six history channels to three decimals and rename three of them.
- Causal Chambers T3 prompts add ``pressure_downwind_median_filter``, a series that no other field holds.
  :func:`read_window_series` reads it from there, and the connector stores it in its own Record.
"""

from collections.abc import Callable, Mapping
from dataclasses import dataclass
import math
from typing import Any

from pydantic import TypeAdapter, ValidationError

from timenet.errors import TimeNetConnectorError
from timenet_connectors.datasets.melady.temporalbench.prompts import SplitPrompt
from timenet_connectors.datasets.melady.temporalbench.rows import (
    TIERS,
    ChamberInput,
    SeriesValues,
    SourceDataset,
    TableInput,
    Tier,
    Window,
)


MAIN_SERIES: Mapping[SourceDataset, str] = {
    "PSML": "load_power",
    "causal_chambers": "pressure_downwind",
    "freshretailnet": "sales_censored",
}
"""The channel that each source forecasts, named as its Signal."""

HISTORY_CHANNELS: Mapping[SourceDataset, tuple[str, ...]] = {
    "PSML": (
        "load_power",
        "DHI",
        "DNI",
        "GHI",
        "Relative Humidity",
        "Solar Zenith Angle",
        "Temperature",
        "Wind Speed",
        "avg_temperature",
        "time_position_in_day",
    ),
    "causal_chambers": (
        "pressure_downwind",
        "pressure_upwind",
        "pressure_ambient",
        "speed_in",
        "speed_out",
        "current_in",
        "current_out",
        "load_in",
        "load_out",
        "hatch_state",
    ),
    "freshretailnet": (
        "sales_censored",
        "discount",
        "holiday_flag",
        "precipitation",
        "avg_temperature",
        "time_position_in_day",
    ),
}
"""The channels of each source's history, in Signal order. The future covariates are all but the main series."""

MEDIAN_FILTER_CHANNEL = "pressure_downwind_median_filter"

_PSML_T3_CHANNELS = {
    "load_power": "load_power",
    "Temperature": "Temperature",
    "GHI": "GHI",
    "WindSpeed": "Wind Speed",
    "RelativeHumidity": "Relative Humidity",
    "hour_of_day": "time_position_in_day",
}
"""The key of each channel in a PSML T3 prompt, and the Signal that it serializes."""

_SHOWN_HISTORY_CHANNELS: Mapping[tuple[SourceDataset, Tier], tuple[str, ...]] = {
    ("PSML", "T1"): ("load_power", "time_position_in_day"),
    ("PSML", "T3"): tuple(_PSML_T3_CHANNELS.values()),
    ("causal_chambers", "T1"): ("pressure_downwind",),
}
"""The history channels that a prompt shows, where it does not show them all."""

_VALUE_TOLERANCE: Mapping[tuple[SourceDataset, Tier], float] = {("PSML", "T3"): 0.0005 + 1e-9}
"""How far a value in a prompt can be from the stored value: half the last decimal where a prompt rounds, with room
for float error, and zero elsewhere."""
_SERIES_VALUES = TypeAdapter(SeriesValues)


@dataclass(frozen=True)
class WindowSeries:
    """The series of one window, by Signal name."""

    history: dict[str, SeriesValues]
    future_covariates: dict[str, SeriesValues]
    future: SeriesValues
    """The main series over the forecast horizon."""
    history_timestamps: list[str] | None = None
    """The Causal Chambers timestamps of the history, as published."""
    future_timestamps: list[str] | None = None
    """The Causal Chambers timestamps of the horizon, as published."""
    median_filter: SeriesValues | None = None
    """The Causal Chambers median-filtered target over the history, from the T3 prompt."""


def shown_history_channels(source: SourceDataset, tier: Tier) -> tuple[str, ...] | None:
    """Return the history channels that the prompt of a source and tier shows, or ``None`` when it shows them all.

    Args:
        source: The source dataset.
        tier: The tier.

    Returns:
        The Signal names, or ``None``.
    """
    return _SHOWN_HISTORY_CHANNELS.get((source, tier))


def read_window_series(window: Window, prompts: Mapping[Tier, SplitPrompt]) -> WindowSeries:
    """Read the series of a window from its T2 row and check that its T4 row holds the same.

    A Causal Chambers window also gets its median-filtered target from its T3 prompt.

    Args:
        window: The window.
        prompts: The window's prompts, by tier.

    Returns:
        The window's series.

    Raises:
        TimeNetConnectorError: If a row lacks its input or ground truth, T2 and T4 disagree, a channel is missing or
            extra, or a series has the wrong length.
    """
    t2, t4 = window.rows["T2"], window.rows["T4"]
    if t2.input is None or t4.input is None or t2.ground_truth is None or t4.ground_truth is None:
        raise TimeNetConnectorError(f"window {window.sample_id}: a T2 or T4 row lacks its input or ground truth")
    future = _single_ground_truth(t2.ground_truth, t2.id)
    if t2.input != t4.input or future != _single_ground_truth(t4.ground_truth, t4.id):
        raise TimeNetConnectorError(f"window {window.sample_id}: the T2 and T4 rows hold different series")
    source = window.source_dataset
    if source == "causal_chambers":
        chamber = ChamberInput.model_validate(t2.input)
        series = WindowSeries(
            history={MAIN_SERIES[source]: chamber.history.target, **chamber.history.covariates},
            future_covariates=chamber.future_covariates.covariates,
            future=future,
            history_timestamps=chamber.history.timestamps,
            future_timestamps=chamber.future_covariates.timestamps,
            median_filter=_read_median_filter(prompts["T3"]),
        )
    else:
        table = TableInput.model_validate(t2.input)
        series = WindowSeries(history=table.history, future_covariates=table.future_covariates, future=future)
    _check_channels_and_lengths(window, series)
    return series


def check_data_blocks(window: Window, prompts: Mapping[Tier, SplitPrompt], series: WindowSeries) -> None:
    """Check that each data block of each prompt of a window equals the window's series.

    Args:
        window: The window.
        prompts: The window's prompts, by tier.
        series: The window's series.

    Raises:
        TimeNetConnectorError: If a prompt has the wrong number of data blocks, or one differs from the series.
    """
    for tier in TIERS:
        actual_blocks = list(prompts[tier].data_blocks)
        if window.source_dataset == "causal_chambers" and tier == "T3":
            actual_blocks = [_without_median_filter(block) for block in actual_blocks]
        expected_blocks = _EXPECTED_DATA_BLOCKS[window.source_dataset](tier, series)
        tolerance = _VALUE_TOLERANCE.get((window.source_dataset, tier), 0.0)
        if len(actual_blocks) != len(expected_blocks) or not all(
            _is_same_json(actual, expected, tolerance)
            for actual, expected in zip(actual_blocks, expected_blocks, strict=True)
        ):
            raise TimeNetConnectorError(f"row {window.rows[tier].id}: the prompt's data differ from the stored series")


def _single_ground_truth(ground_truth: Mapping[str, SeriesValues], row_id: str) -> SeriesValues:
    """Return the one series of a row's ground truth. Its key differs between sources and tiers.

    Raises:
        TimeNetConnectorError: If the ground truth holds no series or several.
    """
    if len(ground_truth) != 1:
        raise TimeNetConnectorError(f"row {row_id}: expected one ground-truth series, found {sorted(ground_truth)}")
    return next(iter(ground_truth.values()))


def _check_channels_and_lengths(window: Window, series: WindowSeries) -> None:
    """Check the channels of a window against its source, and each length against the window's ``meta``.

    Raises:
        TimeNetConnectorError: If a channel is missing or extra, or a series has the wrong length.
    """
    source = window.source_dataset
    history_channels = HISTORY_CHANNELS[source]
    expected_future = set(history_channels) - {MAIN_SERIES[source]}
    if set(series.history) != set(history_channels) or set(series.future_covariates) != expected_future:
        raise TimeNetConnectorError(f"window {window.sample_id}: unexpected channels in its input")
    meta = window.rows["T2"].meta
    n_history, n_horizon = meta.get("n_history"), meta.get("n_horizon")
    history_lengths = {len(values) for values in series.history.values()}
    future_lengths = {len(values) for values in series.future_covariates.values()} | {len(series.future)}
    if series.history_timestamps is not None and series.future_timestamps is not None:
        history_lengths.add(len(series.history_timestamps))
        future_lengths.add(len(series.future_timestamps))
    if history_lengths != {n_history} or future_lengths != {n_horizon}:
        raise TimeNetConnectorError(
            f"window {window.sample_id}: expected {n_history} history and {n_horizon} horizon steps, found "
            f"{sorted(history_lengths)} and {sorted(future_lengths)}"
        )


def _read_median_filter(prompt: SplitPrompt) -> SeriesValues:
    """Return the median-filtered target that a Causal Chambers T3 prompt serializes.

    Returns:
        The series, with NaN read as missing.

    Raises:
        TimeNetConnectorError: If the prompt does not hold the series as a list of numbers, or the series has a
            missing value, which the release never has and the connector does not declare.
    """
    blocks = prompt.data_blocks
    history = blocks[0].get("history") if len(blocks) == 1 and isinstance(blocks[0], dict) else None
    if not isinstance(history, dict) or MEDIAN_FILTER_CHANNEL not in history:
        raise TimeNetConnectorError(f"row {prompt.row_id}: the T3 prompt lacks {MEDIAN_FILTER_CHANNEL}")
    try:
        values = _SERIES_VALUES.validate_python(history[MEDIAN_FILTER_CHANNEL])
    except ValidationError as exc:
        raise TimeNetConnectorError(f"row {prompt.row_id}: {MEDIAN_FILTER_CHANNEL} is not a list of numbers") from exc
    if None in values:
        raise TimeNetConnectorError(f"row {prompt.row_id}: {MEDIAN_FILTER_CHANNEL} has a missing value")
    return values


def _without_median_filter(block: Any) -> Any:
    """Return a Causal Chambers T3 data block without its median-filtered target, keeping every other field."""
    if not isinstance(block, dict) or not isinstance(block.get("history"), dict):
        return block
    history = {key: value for key, value in block["history"].items() if key != MEDIAN_FILTER_CHANNEL}
    return {**block, "history": history}


def _expected_psml_blocks(tier: Tier, series: WindowSeries) -> list[Any]:
    """Return the data blocks that a PSML prompt of a tier serializes."""
    history = series.history
    if tier == "T1":
        return [{channel: history[channel] for channel in _SHOWN_HISTORY_CHANNELS["PSML", tier]}]
    if tier == "T3":
        return [{key: history[channel] for key, channel in _PSML_T3_CHANNELS.items()}]
    return [{"history": history, "future": series.future_covariates}]


def _expected_chamber_blocks(tier: Tier, series: WindowSeries) -> list[Any]:
    """Return the data blocks that a Causal Chambers prompt of a tier serializes, without the median filter."""
    history, main = series.history, MAIN_SERIES["causal_chambers"]
    if tier == "T1":
        timestamps = series.history_timestamps or []
        return [[{"timestamp": time, "value": value} for time, value in zip(timestamps, history[main], strict=True)]]
    if tier == "T3":
        return [{"history": {"timestamps": series.history_timestamps, **history}}]
    covariates = {channel: values for channel, values in history.items() if channel != main}
    return [
        {"timestamps": series.history_timestamps, "target": history[main], "covariates": covariates},
        {"timestamps": series.future_timestamps, "covariates": series.future_covariates},
    ]


def _expected_retail_blocks(tier: Tier, series: WindowSeries) -> list[Any]:
    """Return the data blocks that a FreshRetailNet prompt of a tier serializes."""
    if tier in {"T1", "T3"}:
        return [{"history": series.history}]
    # T2 and T4 prompts list a stock_flag field that is null in every window.
    return [{"history": {**series.history, "stock_flag": None}, "future": series.future_covariates}]


_EXPECTED_DATA_BLOCKS: Mapping[SourceDataset, Callable[[Tier, WindowSeries], list[Any]]] = {
    "PSML": _expected_psml_blocks,
    "causal_chambers": _expected_chamber_blocks,
    "freshretailnet": _expected_retail_blocks,
}
"""Builds the data blocks that each source's prompt of a tier serializes from the window's series."""


def _is_same_json(actual: Any, expected: Any, tolerance: float) -> bool:
    """Return whether two decoded JSON values are equal, numbers within ``tolerance`` and NaN equal to null."""
    if isinstance(expected, dict):
        return (
            isinstance(actual, dict)
            and actual.keys() == expected.keys()
            and all(_is_same_json(actual[key], value, tolerance) for key, value in expected.items())
        )
    if isinstance(expected, list):
        return (
            isinstance(actual, list)
            and len(actual) == len(expected)
            and all(_is_same_json(item, value, tolerance) for item, value in zip(actual, expected, strict=True))
        )
    if _is_missing(expected) or _is_missing(actual):
        return _is_missing(expected) and _is_missing(actual)
    if not (_is_number(expected) and _is_number(actual)):
        return actual == expected
    return abs(float(actual) - float(expected)) <= tolerance


def _is_number(value: Any) -> bool:
    """Return whether a decoded JSON value is a number."""
    return isinstance(value, int | float) and not isinstance(value, bool)


def _is_missing(value: Any) -> bool:
    """Return whether a decoded JSON value marks a missing timestep: null, or NaN in a prompt."""
    return value is None or (isinstance(value, float) and math.isnan(value))
