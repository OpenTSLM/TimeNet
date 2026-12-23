"""One signal description is requested per retained SLIP pretraining window."""

import json
from pathlib import Path

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import Record, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.reader import TimeFReader
from timenet.types import AnswerTask, Split, read_value
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.leochen085.slip_captions.captions import signal_caption


_PROMPT = (
    "Describe the signal features in this {source} window. Include relevant statistics, trends, noise or "
    "repeating patterns. Use sample positions starting at zero."
)
_BATCH_SIZE = 32_768
_CONSTANT_WINDOWS = Path(__file__).with_name("constant_windows.json")


def _eligible_ids(parent: TimeFReader) -> list[int]:
    # The IDs refer to the pinned parent. Both the source coordinates and the values are checked.
    windows = json.loads(_CONSTANT_WINDOWS.read_text(encoding="utf-8"))
    excluded = {int(key): source for key, source in windows.items()}
    for record in parent.get_many(Record, excluded):
        if (
            record.metadata.get("source_record_id") != excluded[record.id]
            or len(record.signals) != 1
            or record.signals[0].to_numpy().any()
        ):
            raise TimeNetConnectorError(f"Expected an all-zero window at {excluded[record.id]}")
    return [key for key in parent.record_ids() if key not in excluded]


def _task(record: Record) -> AnswerTask:
    captions = [read_value(a.value) for a in record.annotations if a.key == "caption0"]
    if len(captions) != 1 or not isinstance(captions[0], str) or not captions[0].strip():
        raise TimeNetConnectorError(f"Expected one original caption0 on SLIP record {record.id}")
    if len(record.sources) != 1 or not record.signals:
        raise TimeNetConnectorError(f"Expected one signal source on SLIP record {record.id}")
    location = record.metadata.get("source_record_id")
    if not isinstance(location, str) or not location:
        raise TimeNetConnectorError(f"Missing source_record_id on SLIP record {record.id}")
    prompt = _PROMPT.format(source=record.sources[0].name)
    if len(record.signals) > 1:
        # Signals are rendered in name order. The basic renderer omits their names.
        names = ", ".join(sorted(signal.name for signal in record.signals))
        prompt += f" The channels in order are {names}. Name each channel you describe."
    return AnswerTask(
        inputs=(record,),
        prompt=prompt,
        targets=signal_caption(captions[0], location),
        split=Split.TRAIN,
    )


class SlipCaptionsConnector(BaseConnector[None]):
    """The SLIP corpus is reused without copying its signal files or expanding paraphrases."""

    def download(self, cache_dir: Path) -> None:
        """All inputs are supplied by the pinned parent release."""

    # ruff: ignore[unused-method-argument] (all inputs are supplied by the parent)
    def compose(self, source: None, context: BuildContext) -> TimeFDataset:
        """Records are inherited in batches so only one batch of parent objects is needed.

        Returns:
            Training tasks with the parent's signals and cleaned captions.

        Raises:
            TimeNetConnectorError: If the parent has no records.
        """
        parent = context.parents[ParentAlias("corpus")]
        ids = _eligible_ids(parent)
        if not ids:
            raise TimeNetConnectorError("No SLIP pretraining records")
        dataset = TimeFDataset(metadata=self.metadata())
        for start in range(0, len(ids), _BATCH_SIZE):
            dataset.import_from(parent, records=ids[start : start + _BATCH_SIZE])
        records = dataset.records
        dataset.set_task_stream([AnswerTask], lambda: (_task(record) for record in records))
        return dataset


CONNECTOR = SlipCaptionsConnector
