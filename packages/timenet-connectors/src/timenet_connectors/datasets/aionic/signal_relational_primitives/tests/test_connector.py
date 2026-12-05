"""Fixture-free offline tests for the ``aionic/signal-relational-primitives`` connector."""

from __future__ import annotations

import numpy as np

from timenet.dataset import TimeFDataset
from timenet.reader import TimeFReader
from timenet.registry import LocalRegistry, open_local_version
from timenet.types import AnswerTask, Split, read_value
from timenet_connectors.datasets.aionic.signal_relational_primitives import (
    SignalRelationalPrimitivesConnector,
)
from timenet_connectors.datasets.aionic.signal_relational_primitives.generator import (
    CounterfactualRole,
    PrimitiveFamily,
    build_primitive_specs,
    materialize_channels,
)


def test_metadata():
    card = SignalRelationalPrimitivesConnector().metadata()
    assert card.dataset_id == "aionic/signal-relational-primitives"
    assert str(card.license) == "Apache-2.0"
    assert str(card.dataset_version) == "1.0.0"


def test_deterministic_generation_and_counterfactual_difference():
    specs = build_primitive_specs(groups_per_family=4, base_seed=42)
    assert len(specs) == 24
    # Re-generating yields byte-identical arrays.
    first_a = materialize_channels(specs[0])
    first_b = materialize_channels(specs[0])
    assert np.array_equal(first_a, first_b)
    assert first_a.dtype == np.float32

    # Base and counterfactual in the same source group differ in both signal and target.
    base_spec, cf_spec = specs[0], specs[1]
    assert base_spec.source_group == cf_spec.source_group
    assert base_spec.role is CounterfactualRole.BASE
    assert cf_spec.role is CounterfactualRole.COUNTERFACTUAL
    assert base_spec.split is cf_spec.split
    assert base_spec.target != cf_spec.target
    assert not np.array_equal(materialize_channels(base_spec), materialize_channels(cf_spec))


def test_counterfactual_source_groups_never_cross_splits():
    specs = build_primitive_specs(groups_per_family=10, base_seed=7)
    splits_by_group: dict[int, set[Split]] = {}
    for spec in specs:
        splits_by_group.setdefault(spec.source_group, set()).add(spec.split)
    assert all(len(splits) == 1 for splits in splits_by_group.values())
    all_splits = {spec.split for spec in specs}
    assert all_splits == {Split.TRAIN, Split.VALIDATION, Split.TEST}


def test_convert_and_local_registry_round_trip(tmp_path):
    connector = SignalRelationalPrimitivesConnector()
    specs = build_primitive_specs(groups_per_family=4, base_seed=123)
    dataset = connector.convert(specs)
    assert isinstance(dataset, TimeFDataset)
    assert len(dataset.records) == len(specs)
    assert len(dataset.tasks) == len(specs)

    families = {spec.family for spec in specs}
    assert families == {
        PrimitiveFamily.RELATIONAL,
        PrimitiveFamily.SIGNAL_PHYSICS,
        PrimitiveFamily.ANOMALY_LOCALIZATION,
    }

    registry = LocalRegistry(tmp_path / "registry")
    registry.put_dataset(dataset)
    with TimeFReader(open_local_version(registry.root / "aionic/signal-relational-primitives/1.0.0")) as reader:
        loaded = reader.read()
    assert len(loaded.records) == len(specs)
    tasks = [t for t in loaded.tasks if isinstance(t, AnswerTask)]
    assert len(tasks) == len(specs)
    assert all(t.rationale is not None and len(read_value(t.rationale)) > 10 for t in tasks)
    first_sig = loaded.records[0].sources[0].signals[0]
    assert first_sig.n_values == specs[0].length
