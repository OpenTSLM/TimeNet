from collections import Counter

from timenet.engine import store_dataset
from timenet.reader import TimeFReader
from timenet.registry import open_local_version
from timenet.types import AnswerTask, Split, TextHandle
from timenet_connectors.alignment.references import AlignmentFamily, AlignmentReference
from timenet_connectors.alignment.synthetic import SYNTHETIC_FAMILIES, BoundedSeriesRecording
from timenet_connectors.datasets.aionic.direct_alignment_synthetic.connector import DirectAlignmentSyntheticConnector


def test_complete_source_plan_counts():
    counts = Counter(
        (recording.split, recording.family) for recording in DirectAlignmentSyntheticConnector.recordings()
    )
    assert all(counts[Split.TRAIN, family] == 80000 for family in SYNTHETIC_FAMILIES)
    assert sum(count for (split, _), count in counts.items() if split is Split.VALIDATION) == 4000
    assert sum(count for (split, _), count in counts.items() if split is Split.TEST) == 8000


def test_stored_values_references_and_splits_round_trip(tmp_path):
    recipes = [
        BoundedSeriesRecording(family, split, 3) for family in SYNTHETIC_FAMILIES for split in (Split.TRAIN, Split.TEST)
    ]
    dataset = DirectAlignmentSyntheticConnector().convert(recipes)
    path = store_dataset(dataset, tmp_path)
    with TimeFReader(open_local_version(path)) as reader:
        restored = reader.read()
        assert len(restored.tasks) == len(recipes)
        for original, loaded in zip(dataset.iter_tasks(), restored.tasks, strict=True):
            assert isinstance(loaded, AnswerTask)
            assert loaded.targets is not None
            assert original.split == loaded.split
            reference = AlignmentReference.model_validate(loaded.metadata["alignment"])
            target = loaded.targets[0]
            assert isinstance(target, TextHandle)
            assert reference.description() == target.read()
            assert original.metadata == loaded.metadata
            for source_signal, stored_signal in zip(original.inputs[0].signals, loaded.inputs[0].signals, strict=True):
                assert source_signal.to_arrow().equals(stored_signal.to_arrow())


def test_training_descriptions_and_held_out_questions_have_no_answer_leakage():
    dataset = DirectAlignmentSyntheticConnector().convert(
        [BoundedSeriesRecording(AlignmentFamily.SCALAR, split, 11) for split in (Split.TRAIN, Split.TEST)]
    )
    for task in dataset.iter_tasks():
        assert task.prompt is not None
        reference = AlignmentReference.model_validate(task.metadata["alignment"])
        assert reference.answers[0].value not in task.prompt.read()
        assert task.prompt.read().startswith("What are") == (task.split is Split.TEST)


def test_long_references_stream_and_replay_without_materializing_all_tasks(monkeypatch):
    calls = []
    original = BoundedSeriesRecording.reference

    def reference(recording):
        calls.append(recording.group_id)
        return original(recording)

    monkeypatch.setattr(BoundedSeriesRecording, "reference", reference)
    recipes = [BoundedSeriesRecording(AlignmentFamily.FORWARD, Split.TRAIN, index) for index in range(8)]
    dataset = DirectAlignmentSyntheticConnector().convert(iter(recipes))
    assert not calls
    first = next(dataset.iter_tasks())
    assert len(calls) == 1
    again = next(dataset.iter_tasks())
    assert first.metadata == again.metadata
    assert len(calls) == 2
    assert str(dataset.metadata.dataset_version) == "3.0.0"
