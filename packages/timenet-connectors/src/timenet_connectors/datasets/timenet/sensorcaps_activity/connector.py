"""Classify activities from the six SensorCaps signals without exposing the source summary."""

from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.reader import Loading, LoadPlan
from timenet.types import ClassificationTask, EntityId, LabelSet, Split, read_value
from timenet.types.reference_keys import ParentAlias


_ACTIVITIES = ("biking", "climbing stairs", "descending stairs", "jogging", "lying", "sitting", "standing", "walking")
_EXPECTED_WINDOWS = 26_254
_LABELS = LabelSet(_ACTIVITIES)
_CORPORA = {"hhar", "motion", "shoaib", "uci"}
_CHANNELS = ("accelerometer_x", "accelerometer_y", "accelerometer_z", "gyroscope_x", "gyroscope_y", "gyroscope_z")


@dataclass(frozen=True, slots=True)
class _Window:
    record_id: EntityId
    activity: str


def _unique_windows(records: Iterable[Record]) -> list[_Window]:
    seen: dict[bytes, _Window] = {}
    for record in records:
        fields = {
            annotation.key: read_value(annotation.value)
            for annotation in record.annotations
            if annotation.key in {"source_dataset", "activity_summary"}
        }
        corpus = fields.get("source_dataset")
        if corpus == "pamap2":
            continue
        if not isinstance(corpus, str) or corpus not in _CORPORA:
            raise TimeNetConnectorError(f"SensorCaps record {record.id}: unexpected corpus {corpus!r}")
        activity = fields.get("activity_summary")
        if not isinstance(activity, str) or activity not in _ACTIVITIES:
            raise TimeNetConnectorError(f"SensorCaps record {record.id}: invalid activity {activity!r}")
        if tuple(signal.name for signal in record.signals) != _CHANNELS:
            raise TimeNetConnectorError(f"SensorCaps record {record.id}: unexpected channels")
        # Every parent channel contains 60 float32 readings on the same relative
        # time axis. The six concatenated buffers therefore identify a whole window.
        key = b"".join(signal.to_numpy().tobytes() for signal in record.signals)
        first = seen.setdefault(key, _Window(record.id, activity))
        if first.activity != activity:
            raise TimeNetConnectorError(
                f"Conflicting activities on SensorCaps records {first.record_id} and {record.id}"
            )
    return list(seen.values())


class SensorCapsActivityConnector(BaseConnector[None]):
    """Build training tasks from the activity labels on SensorCaps records."""

    def download(self, cache_dir: Path) -> None:
        """Use the recordings already supplied by the parent."""

    # ruff: ignore[unused-method-argument] (all data come from the parent)
    def compose(self, source: None, context: BuildContext) -> TimeFDataset:
        """Select distinct windows and ask for the recorded activity.

        Returns:
            One training task per selected record.

        Raises:
            TimeNetConnectorError: If the parent inventory has changed.
        """
        parent = context.parents[ParentAlias("sensorcaps")]
        windows = _unique_windows(parent.iter_records(load=LoadPlan(signal_values=Loading.EAGER)))
        if len(windows) != _EXPECTED_WINDOWS:
            raise TimeNetConnectorError(
                f"Expected {_EXPECTED_WINDOWS:,} distinct SensorCaps windows, found {len(windows)}"
            )
        dataset = TimeFDataset(metadata=self.metadata())
        imported = dataset.import_from(parent, records=[window.record_id for window in windows])
        for window in windows:
            dataset.add_task(
                ClassificationTask(
                    inputs=(imported.records[window.record_id],),
                    prompt="Which activity is the person performing?",
                    label_set=_LABELS,
                    targets=window.activity,
                    split=Split.TRAIN,
                )
            )
        return dataset


CONNECTOR = SensorCapsActivityConnector
