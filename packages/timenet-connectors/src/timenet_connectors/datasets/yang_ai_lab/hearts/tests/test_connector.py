"""Round-trip tests for HEARTS records and their references to parent signal data."""

import numpy as np

from timenet.dataset import Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.engine import open_parents, store_dataset
from timenet.reader import TimeFReader
from timenet.registry import LocalRegistry
from timenet.types import AnswerTask, Split, TimeSeriesSpec, read_values
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.yang_ai_lab.hearts import HeartsConnector


def test_import_preserves_case_order_and_matching_parent_values(tmp_path):
    connector = HeartsConnector()
    card = connector.metadata()
    corpora = ("cgmacros", "coswara", "coughvid", "harespod", "vctk")
    for index, corpus in enumerate(corpora, start=1):
        ref = card.parents[ParentAlias(corpus)]
        parent = TimeFDataset(
            metadata=card.model_copy(
                update={"dataset_id": ref.dataset_id, "dataset_version": ref.version, "parents": {}}
            )
        )
        signal = Signal(
            name="reading",
            spec=TimeSeriesSpec(spec_type="example", name="Reading", dtype="float32", unit_value=None),
            data=np.array([index, -index], dtype=np.float32),
            time_axis=RegularAxis.from_rate_hz(1),
        )
        record = Record(sources=(Source(name="Sensor", signals=(signal,)),))
        parent.add_record(record)
        for question in ("first", "second"):
            parent.add_task(
                AnswerTask(inputs=(record,), prompt=question, targets=(f"{corpus}-{question}",), split=Split.TEST)
            )
        store_dataset(parent, tmp_path)

    with open_parents(card, LocalRegistry(tmp_path)) as context:
        combined = connector.compose(connector.download(tmp_path), context)
        path = store_dataset(combined, tmp_path)
    with TimeFReader.open(path) as reader:
        tasks = list(reader.iter_tasks())
        assert len(reader.record_ids()) == len(corpora)
        assert [read_values(task.targets) for task in tasks] == [
            (f"{corpus}-{question}",) for corpus in corpora for question in ("first", "second")
        ]
        for index, task in enumerate(tasks):
            value = index // 2 + 1
            assert task.inputs[0].signals[0].to_numpy().tolist() == [value, -value]
