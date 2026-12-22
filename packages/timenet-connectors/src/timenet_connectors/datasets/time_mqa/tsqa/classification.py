"""Activity and gait classification tasks from printed accelerometer values.

WISDM rows contain ten samples of a phone's three axes. Daphnet rows contain one sample from each of three sensors.
"""

from dataclasses import dataclass
import re
from typing import Self

from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.dataset.axis import RegularAxis
from timenet.json import JsonMapping
from timenet.types import Annotation, ClassificationTask, Label, LabelSet, TimeSeriesSpec, ureg
from timenet_connectors.datasets.time_mqa.tsqa.release import PrintedSeries, ReleaseRow


# The labels are the words of the released answers, in the order of the question text.
ACTIVITY = LabelSet(
    [
        "Walking",
        "Jogging",
        Label(name="Upstairs", description="Walking up stairs."),
        Label(name="Downstairs", description="Walking down stairs."),
        "Sitting",
        "Standing",
    ],
    ordered=True,
    annotations=[Annotation("name", value="activity")],
)
GAIT_FREEZING = LabelSet(
    ["No freeze", Label(name="Freeze", description="Freezing of gait.")],
    ordered=True,
    annotations=[Annotation("name", value="gait_freezing")],
)
# The WISDM question states that 10 represents 1g, so its values are in meters per second squared.
PHONE_ACCELERATION = TimeSeriesSpec(
    spec_type="accelerometer",
    name="Accelerometer",
    unit_value=ureg.meter / ureg.second**2,
    dtype="float64",
)
# The Daphnet question states its values in milli-g.
BODY_ACCELERATION = TimeSeriesSpec(
    spec_type="accelerometer_milli_g",
    name="Accelerometer",
    unit_value=ureg.Unit("millistandard_gravity"),
    dtype="float64",
)


@dataclass(frozen=True)
class AccelerometerSource:
    """The question templates, labels, and signal layout for an accelerometer source."""

    name: str
    question_start: str
    """The opening sentence used to identify the source."""
    answer: re.Pattern[str]
    """The answer pattern that captures the classification label."""
    label_set: LabelSet
    spec: TimeSeriesSpec
    time_axis: RegularAxis
    axes: tuple[str, ...]
    """The axis names in the order used at each step in the question."""
    timesteps: int

    @property
    def n_values(self) -> int:
        """The number of readings expected across all axes."""
        return len(self.axes) * self.timesteps

    def create_record(self, series: PrintedSeries, metadata: JsonMapping) -> Record:
        """Interleaved readings are separated into one signal per axis.

        Returns:
            A record with the source sampling rate and units.
        """
        signals = [
            Signal.from_values(
                series.values[position :: len(self.axes)], spec=self.spec, name=axis, time_axis=self.time_axis
            )
            for position, axis in enumerate(self.axes)
        ]
        return Record(sources=[Source(name="Accelerometer", signals=signals)], metadata=dict(metadata))


WISDM = AccelerometerSource(
    name="wisdm",
    question_start="Following data provides accelerometer data for activity recognition research.",
    answer=re.compile(r"Based on the given information, the activity is (?P<label>.+)\."),
    label_set=ACTIVITY,
    spec=PHONE_ACCELERATION,
    time_axis=RegularAxis.from_rate_hz(20),
    axes=("accelerometer_x", "accelerometer_y", "accelerometer_z"),
    timesteps=10,
)
DAPHNET = AccelerometerSource(
    name="daphnet",
    question_start="This dataset captures gait freezing using wearable accelerometers",
    answer=re.compile(r"Based on the given information, the answer is (?P<label>.+)\."),
    label_set=GAIT_FREEZING,
    spec=BODY_ACCELERATION,
    time_axis=RegularAxis.from_rate_hz(64),
    axes=tuple(
        f"{sensor}_{direction}"
        for sensor in ("ankle", "thigh", "hip")
        for direction in ("forward", "vertical", "lateral")
    ),
    timesteps=1,
)
SOURCES = (WISDM, DAPHNET)


@dataclass(frozen=True)
class ClassificationRow:
    """An activity or gait question with its source, readings, and label."""

    row: ReleaseRow
    source: AccelerometerSource
    series: PrintedSeries
    label: str

    @classmethod
    def from_release_row(cls, row: ReleaseRow) -> Self:
        """The source is identified by the opening sentence, then the readings and label are checked.

        Returns:
            The parsed classification row.

        Raises:
            TimeNetConnectorError: If the source, sampling rate, series length, or answer label is invalid.
        """  # ruff: ignore[docstring-extraneous-exception] - raised through the ReleaseRow methods
        source = _source_of_question(row)
        if row.time_axis != source.time_axis:
            raise row.malformed(f"missing or incorrect sampling rate for {source.name}")
        series = row.only_printed_series_of_question()
        if len(series.values) != source.n_values:
            raise row.malformed(f"a {source.name} question prints {source.n_values} values, not {len(series.values)}")
        return cls(row=row, source=source, series=series, label=row.label_of_answer(source.answer, source.label_set))

    def add_records_and_task_to(self, dataset: TimeFDataset) -> ClassificationTask:
        """The accelerometer record is stored and linked to its classification task."""
        record = dataset.add_record(self.source.create_record(self.series, self.row.record_metadata("series_1")))
        task = ClassificationTask(
            inputs=[record],
            prompt=self.row.question_with_series_placeholders((self.series,)),
            targets=self.label,
            label_set=self.source.label_set,
            metadata=self.row.task_metadata(),
        )
        dataset.add_task(task)
        return task


def _source_of_question(row: ReleaseRow) -> AccelerometerSource:
    """The source is identified by the opening sentence of the question.

    Returns:
        The matching accelerometer source.

    Raises:
        TimeNetConnectorError: If no source matches the question.
    """  # ruff: ignore[docstring-extraneous-exception] - raised through malformed()
    for source in SOURCES:
        if row.question.startswith(source.question_start):
            return source
    raise row.malformed(f"the question starts like none of the sources {[source.name for source in SOURCES]}")
