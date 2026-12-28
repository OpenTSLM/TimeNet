"""Offline TimeNet connector for ``aionic/signal-relational-primitives``."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pyarrow as pa

from timenet.connectors import BaseConnector
from timenet.dataset import OrdinalAxis, Record, Signal, Source, TimeFDataset
from timenet.types import Annotation, AnswerTask, TimeSeriesSpec, ureg
from timenet_connectors.datasets.aionic.signal_relational_primitives.generator import (
    PrimitiveSpec,
    build_primitive_specs,
    materialize_channels,
)


_AXIS = OrdinalAxis()
_SPEC = TimeSeriesSpec(
    spec_type="synthetic_primitive_channel",
    name="Synthetic primitive channel",
    unit_value=ureg.dimensionless,
    dtype="float32",
)


def _channel_loader(spec: PrimitiveSpec, channel_index: int) -> Callable[[], pa.Array]:
    """Build a deterministic lazy Arrow loader for one channel of ``spec``.

    Args:
        spec: The primitive specification.
        channel_index: Zero-based channel index to extract.

    Returns:
        Zero-argument callable returning the float32 Arrow array for that channel.
    """

    def _load() -> pa.Array:
        matrix = materialize_channels(spec)
        return pa.array(matrix[channel_index], type=pa.float32())

    return _load


class SignalRelationalPrimitivesConnector(BaseConnector[list[PrimitiveSpec]]):
    """Deterministic offline connector for ``aionic/signal-relational-primitives``."""

    # ruff: ignore[unused-method-argument, no-self-use]
    def download(self, cache_dir: Path) -> list[PrimitiveSpec]:
        """Return deterministic primitive specifications without network I/O.

        Args:
            cache_dir: Unused because the dataset is generated deterministically offline.

        Returns:
            Planned :class:`PrimitiveSpec` entries across all three families.
        """
        return build_primitive_specs()

    def convert(self, specs: list[PrimitiveSpec]) -> TimeFDataset:
        """Convert planned primitive specifications into a lazy :class:`TimeFDataset`.

        Args:
            specs: Planned entries from :meth:`download`.

        Returns:
            The populated :class:`~timenet.dataset.TimeFDataset`.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        for spec in specs:
            signals = [
                Signal.from_loader(
                    spec=_SPEC,
                    name=f"ch_{idx}",
                    time_axis=_AXIS,
                    loader=_channel_loader(spec, idx),
                    n_values=spec.length,
                )
                for idx in range(spec.n_channels)
            ]
            record = Record(
                sources=[Source("Synthetic primitives", signals=signals)],
                annotations=[
                    Annotation("family", value=spec.family.value),
                    Annotation("task_kind", value=spec.task_kind),
                    Annotation("counterfactual_role", value=spec.role.value),
                ],
                metadata={
                    "source_group": spec.source_group,
                    "seed": spec.seed,
                },
            )
            dataset.add_record(record)
            dataset.add_task(
                AnswerTask(
                    inputs=[record],
                    prompt=spec.prompt,
                    targets=spec.target,
                    rationale=spec.rationale,
                    split=spec.split,
                )
            )
        return dataset


CONNECTOR = SignalRelationalPrimitivesConnector
