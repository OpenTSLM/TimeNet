"""Turn long series into forecasting tasks that share one stored recording.

A connector reads its source into :class:`ForecastSeries` objects and passes them to
:func:`build_forecasting_dataset`. Each series becomes one Record that holds the complete series. Each
task names two intervals of one target Signal: the history that the model sees is the task's scope,
and the values to predict are the task's target. Windows therefore copy no values.
"""

from collections.abc import Iterator, Sequence
from dataclasses import dataclass, field, replace
from functools import partial

import numpy as np
import pyarrow as pa

from timenet.dataset import OrdinalAxis, Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import DatasetMetadata, ForecastingTask, Split, StepInterval, TimeInterval, TimeSeriesSpec


HISTORY_STEPS = 512
"""The longest history of a task, in steps."""
MIN_OBSERVED_HISTORY = 16
"""The smallest number of observed values in the history of a task."""
FUTURE_STEPS = 16
"""The number of steps to predict in a rolling task."""
ROLLING_STRIDE = 17
"""The number of steps between the cutoffs of rolling tasks.

It has no factor in common with 7, 12, 24, 48 or 96, the usual numbers of steps in a week, a year or a day. The cutoffs
of a long series therefore reach every weekday, month and time of day.
"""
MAX_ROLLING_TASKS = 500_000
"""The largest number of rolling tasks in a dataset, unless it has more target Signals than that."""
ROLLING_VIEW = "rolling"
"""The ``view`` in the metadata of tasks that predict :data:`FUTURE_STEPS` steps."""
NATIVE_VIEW = "native_horizon"
"""The ``view`` in the metadata of tasks that predict the horizon that the source publishes."""


@dataclass(frozen=True)
class ForecastVariable:
    """What one Signal of a series measures."""

    name: str
    """The name of the Signal, unique in its series."""
    spec: TimeSeriesSpec
    """The unit, the dtype and the reason for missing values."""
    description: str
    """The end of the question "Forecast the next 16 values of ...", such as ``the daily sales of one product``.

    It must hold for the whole series and give away no later value.
    """


@dataclass(frozen=True)
class ForecastSeries:
    """One item of a source, with its aligned target and covariate Signals."""

    item_id: str
    """The identifier of the item in the source."""
    axis: RegularAxis | OrdinalAxis
    """The time axis of every Signal of the series."""
    targets: Sequence[tuple[ForecastVariable, pa.Array]]
    """The variables to predict, each with its values. NaN and null both mean a missing value."""
    past_covariates: Sequence[tuple[ForecastVariable, pa.Array]] = ()
    """Variables that are known only up to the forecast origin. They are stored, and no task predicts them."""
    metadata: dict[str, str | int | float | bool | None] = field(default_factory=dict)
    """Source details for the Record, such as the start and the frequency."""

    def without_last(self, steps: int) -> "ForecastSeries":
        """Return the series without its last steps, such as the test period of a benchmark.

        Args:
            steps: The number of steps to leave out.

        Returns:
            The shorter series.

        Raises:
            TimeNetConnectorError: If no step would remain.
        """
        lengths = [len(values) for _, values in (*self.targets, *self.past_covariates)]
        if min(lengths, default=0) <= steps:
            raise TimeNetConnectorError(f"item {self.item_id}: the series has no more than {steps} steps")
        return replace(
            self,
            targets=[(variable, values.slice(0, len(values) - steps)) for variable, values in self.targets],
            past_covariates=[
                (variable, values.slice(0, len(values) - steps)) for variable, values in self.past_covariates
            ],
        )

    def record(self, source_name: str) -> tuple[Record, list["ForecastTarget"]]:
        """Build the Record of the series.

        Args:
            source_name: The name of the Source that holds the target Signals.

        Returns:
            The Record, and its target Signals with their variables.

        Raises:
            TimeNetConnectorError: If there is no target, the lengths differ, or a value is infinite, or missing
                although the spec of its variable declares no missing values.
        """
        lengths = {len(values) for _, values in (*self.targets, *self.past_covariates)}
        if not self.targets or len(lengths) != 1:
            raise TimeNetConnectorError(
                f"{source_name} item {self.item_id}: expected targets and covariates of one length, got {lengths}"
            )
        signals = [self._signal(variable, values) for variable, values in self.targets]
        sources = [Source(name=source_name, signals=signals)]
        if self.past_covariates:
            covariates = [self._signal(variable, values) for variable, values in self.past_covariates]
            sources.append(Source(name="past covariates", signals=covariates))
        record = Record(sources=sources, metadata={"item_id": self.item_id, **self.metadata})
        variables = [variable for variable, _ in self.targets]
        return record, [ForecastTarget(record, *target) for target in zip(signals, variables, strict=True)]

    def _signal(self, variable: ForecastVariable, values: pa.Array) -> Signal:
        has_missing = _check_values(values, f"item {self.item_id}, {variable.name}")
        if has_missing and variable.spec.missing is None:
            raise TimeNetConnectorError(
                f"item {self.item_id}, {variable.name}: found missing values, but the spec declares none"
            )
        return Signal.from_loader(
            spec=variable.spec,
            name=variable.name,
            time_axis=self.axis,
            n_values=len(values),
            loader=partial(_with_nulls, values),
        )


@dataclass(frozen=True)
class ForecastWindow:
    """The step ranges of one task: ``[start, cutoff)`` is the history and ``[cutoff, stop)`` the future."""

    start: int
    cutoff: int
    stop: int


@dataclass(frozen=True)
class ForecastTarget:
    """A Signal to predict, with its Record in the dataset."""

    record: Record
    """The Record that holds the Signal. Its metadata names the item as ``item_id``."""
    signal: Signal
    variable: ForecastVariable


def usable_windows(values: np.ndarray, cutoffs: np.ndarray, future_steps: int) -> list[ForecastWindow]:
    """Return a window for each cutoff that has enough observed values around it and a history that varies.

    A window is usable if every future value is observed and its history, up to :data:`HISTORY_STEPS`
    steps long, holds at least :data:`MIN_OBSERVED_HISTORY` observed values that are not all equal. A constant
    history, such as the output of a solar farm at night, gives a model nothing to learn from. The future does
    not matter for this rule, because leaving out constant futures would teach a model that every
    series soon changes.

    Args:
        values: The values of the series, with NaN for missing ones.
        cutoffs: The first future step of each candidate.
        future_steps: The number of steps to predict.

    Returns:
        The usable windows, in the order of ``cutoffs``.
    """
    cutoffs = cutoffs[(cutoffs > 0) & (cutoffs + future_steps <= len(values))]
    starts = np.maximum(cutoffs - HISTORY_STEPS, 0)
    observed_steps = np.flatnonzero(~np.isnan(values))
    # The windows as ranges of the observed values.
    first, last, end = (np.searchsorted(observed_steps, steps) for steps in (starts, cutoffs, cutoffs + future_steps))
    changes = np.diff(values[observed_steps]) != 0
    changes_before = np.concatenate(([0, 0], np.cumsum(changes)))
    # changes_before[n] counts the changes among the first n observed values.
    varies = changes_before[last] > changes_before[np.minimum(first + 1, len(observed_steps))]
    usable = (last - first >= MIN_OBSERVED_HISTORY) & (end - last == future_steps) & varies
    return [
        ForecastWindow(int(start), int(cutoff), int(cutoff) + future_steps)
        for start, cutoff in zip(starts[usable], cutoffs[usable], strict=True)
    ]


def rolling_windows(values: np.ndarray, limit: int) -> list[ForecastWindow]:
    """Return windows whose futures of :data:`FUTURE_STEPS` steps do not overlap.

    The last candidate future ends at the last step, and each earlier one starts :data:`ROLLING_STRIDE` steps before. If more than ``limit`` of them are
    usable, evenly spaced ones are kept, among them the first and the last. With a limit of one, the last is kept.

    Args:
        values: The values of the series, with NaN for missing ones.
        limit: The largest number of windows.

    Returns:
        The windows in time order.
    """
    cutoffs = np.arange(len(values) - FUTURE_STEPS, 0, -ROLLING_STRIDE)[::-1]
    windows = usable_windows(values, cutoffs, FUTURE_STEPS)
    if len(windows) <= limit:
        return windows
    if limit == 1:
        return windows[-1:]
    return [windows[i] for i in np.linspace(0, len(windows) - 1, limit).round().astype(int)]


def build_forecasting_dataset(
    metadata: DatasetMetadata, source_name: str, series: Iterator[ForecastSeries], *, native_horizon: int | None = None
) -> TimeFDataset:
    """Build a dataset with one Record per series and forecasting tasks for each target Signal.

    All tasks are in the train split. Each target Signal gets the windows of :func:`rolling_windows`, with an equal
    share of :data:`MAX_ROLLING_TASKS` as its limit. With a ``native_horizon``, it also gets a task that
    predicts its last ``native_horizon`` steps, if that window is usable.

    Args:
        metadata: The dataset card.
        source_name: The name of the Source that holds the target Signals.
        series: The items of the source.
        native_horizon: The forecast horizon that the authors of the data publish, if any.

    Returns:
        The dataset. Its tasks are streamed.

    Raises:
        TimeNetConnectorError: If two items have the same identifier, or no Signal has a usable window.
    """
    dataset = TimeFDataset(metadata=metadata)
    targets: list[ForecastTarget] = []
    item_ids: set[str] = set()
    for item in series:
        if item.item_id in item_ids:
            raise TimeNetConnectorError(f"{source_name}: the item {item.item_id} occurs twice")
        item_ids.add(item.item_id)
        record, record_targets = item.record(source_name)
        dataset.add_record(record)
        targets.extend(record_targets)

    def tasks() -> Iterator[ForecastingTask]:
        limit = max(1, MAX_ROLLING_TASKS // len(targets))
        for target in targets:
            values = target.signal.to_arrow().to_numpy(zero_copy_only=False)
            for window in rolling_windows(values, limit):
                yield _forecasting_task(target, window, ROLLING_VIEW)
            if native_horizon is not None:
                cutoff = np.array([len(values) - native_horizon])
                for window in usable_windows(values, cutoff, native_horizon):
                    yield _forecasting_task(target, window, NATIVE_VIEW)

    if not targets or next(tasks(), None) is None:
        raise TimeNetConnectorError(f"{dataset.metadata.dataset_id}: no series has a usable forecasting window")
    dataset.set_task_stream([ForecastingTask], tasks)
    return dataset


def _forecasting_task(target: ForecastTarget, window: ForecastWindow, view: str) -> ForecastingTask:
    """Ask for the future of a window, with its history as the only input."""
    horizon = window.stop - window.cutoff
    return ForecastingTask(
        inputs=(target.record,),
        scope=_interval(target.signal, window.start, window.cutoff),
        targets=(_interval(target.signal, window.cutoff, window.stop),),
        prompt=f"Forecast the next {horizon} values of {target.variable.description}.",
        split=Split.TRAIN,
        metadata={
            "item_id": target.record.metadata["item_id"],
            "channel": target.variable.name,
            "cutoff": window.cutoff,
            "horizon": horizon,
            "view": view,
        },
    )


def _interval(signal: Signal, start: int, stop: int) -> TimeInterval | StepInterval:
    """Return the span of the steps ``[start, stop)``: in time for a Signal with a timeline, in steps otherwise."""
    axis = signal.time_axis
    if isinstance(axis, RegularAxis):
        return TimeInterval.micros(axis.time_offset_us(start), axis.time_offset_us(stop), time_series=(signal,))
    return StepInterval(time_series=signal, start=start, stop=stop)


def _check_values(values: pa.Array, where: str) -> bool:
    """Return whether an array has missing values, after a check that no value is infinite.

    Raises:
        TimeNetConnectorError: If a value is infinite.
    """
    if not pa.types.is_floating(values.type):
        return values.null_count > 0
    numbers = values.to_numpy(zero_copy_only=False)
    if np.isinf(numbers).any():
        raise TimeNetConnectorError(f"{where}: found an infinite value")
    return bool(np.isnan(numbers).any())


def _with_nulls(values: pa.Array) -> pa.Array:
    """Return the values with null in place of NaN."""
    if not pa.types.is_floating(values.type):
        return values
    return pa.array(values.to_numpy(zero_copy_only=False), from_pandas=True)
