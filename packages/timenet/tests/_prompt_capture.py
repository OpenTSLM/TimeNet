"""The CAPTURE-24-like task that the prompt tests under ``prompts/`` share, as a typed fixture value."""

from dataclasses import dataclass, replace
from typing import Any, Literal, TypeVar

import numpy as np

from timenet.dataset import Record, Signal, Source, TimeFDataset
from timenet.dataset.axis import RegularAxis
from timenet.testing import make_dataset
from timenet.types import (
    Annotation,
    ClassificationTask,
    Label,
    LabelSet,
    Split,
    Task,
    TimeInterval,
    TimeSeriesSpec,
    ureg,
)


TaskT = TypeVar("TaskT", bound=Task)

WALMSLEY = {
    "light": "Waking behavior below 3 METs that is not sedentary behavior.",
    "moderate-vigorous": "All behavior at 3 METs or more.",
    "sedentary": "Waking behavior at 1.5 METs or less in a sitting, lying or reclining posture.",
    "sleep": "Non-waking behavior.",
}
ACCELERATION = TimeSeriesSpec(spec_type="acceleration", name="Wrist acceleration", unit_value=ureg.standard_gravity)


@dataclass(frozen=True)
class Capture:
    """A CAPTURE-24-like task in a dataset: 30 s of wrist acceleration, scoped to the range from 10 s to 20 s."""

    task: ClassificationTask
    record: Record
    x: Signal
    y: Signal
    age_band: Annotation
    dataset: TimeFDataset

    @staticmethod
    def label_set(*, multi_label: bool = False, labels: dict[str, str | None] | None = None) -> LabelSet:
        """A label set with the Walmsley labels, or with ``labels``, and a name and description."""
        return LabelSet(
            [Label(name=name, description=text) for name, text in (labels or WALMSLEY).items()],
            multi_label=multi_label,
            annotations=[
                Annotation("name", value="walmsley_2020"),
                Annotation("description", value="Movement behavior."),
            ],
        )

    @staticmethod
    def acceleration(name: Literal["x", "y", "z"], *, metadata: dict | None = None) -> Signal:
        """30 s of wrist acceleration at 100 Hz, with values of its own for each axis.

        x ramps up, y ramps down and z is a sine, so a snapshot shows when a renderer mixes up the channels.
        """
        steps = np.arange(3000, dtype=np.float32)
        values = {"x": steps / 1000, "y": 3 - steps / 1000, "z": np.sin(2 * np.pi * steps / 1000)}[name]
        return Signal(
            spec=ACCELERATION,
            time_axis=RegularAxis.from_rate_hz(100),
            name=name,
            data=values.astype(np.float32),
            metadata=metadata,
        )

    def add(self, task: TaskT) -> TaskT:
        """Add the task, and each of its inputs that is not in the dataset yet, so that the task has an ID."""
        for input_record in task.inputs:
            if input_record._id is None:
                self.dataset.add_record(input_record)
        self.dataset.add_task(task)
        return task

    def replace(self, **changes: Any) -> ClassificationTask:
        """Copy the task with the changes, and add the copy, because the view takes only a task in a dataset."""
        return self.add(replace(self.task, **changes))


def make_capture() -> Capture:
    x = Capture.acceleration("x", metadata={"calibration": "c1"})
    y, z = Capture.acceleration("y"), Capture.acceleration("z")
    # Metadata is provenance and never model input. A fact that the model may see is an annotation.
    source = Source("Axivity AX3", signals=[z, x, y], metadata={"serial": "12345"})
    placement = source.annotate(Annotation("placement", value="dominant wrist"))
    source.annotate(Annotation("activity", value="7030 sleeping;MET 0.95", span=TimeInterval.seconds(0, 30)))
    axis_note = x.annotate(Annotation("axis_note", value="x points along the forearm"))
    record = Record(sources=[source], metadata={"file": "P001.csv.gz"})
    record.annotate(Annotation("subject_ids", value=["P001"]))
    age_band = record.annotate(Annotation("age_band", value="38-52"))
    # A task can select annotations of its dataset, besides those on its inputs.
    dataset = TimeFDataset(metadata=make_dataset().metadata)
    instructions = dataset.annotate(Annotation("instructions", value="Use only the acceleration."))
    task = ClassificationTask(
        inputs=[record],
        scope=TimeInterval.seconds(10, 20),
        targets="sleep",
        label_set=Capture.label_set(),
        input_annotations=[axis_note, age_band, placement, instructions],
        split=Split.TRAIN,
        metadata={"window": 3},
    )
    capture = Capture(task=task, record=record, x=x, y=y, age_band=age_band, dataset=dataset)
    capture.add(task)
    return capture
