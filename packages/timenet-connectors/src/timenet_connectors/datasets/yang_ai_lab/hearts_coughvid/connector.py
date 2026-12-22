"""HEARTS cases built from public COUGHVID recordings."""

from pathlib import Path
from typing import cast

import numpy as np
import pyarrow as pa

from timenet.connectors import BaseConnector
from timenet.connectors.context import BuildContext
from timenet.dataset import Record, RegularAxis, Signal, TimeFDataset
from timenet.errors import TimeFFormatError
from timenet_connectors.datasets.yang_ai_lab.hearts_core.cases import iter_cases
from timenet_connectors.datasets.yang_ai_lab.hearts_core.derived import derived_signal, parent_records
from timenet_connectors.datasets.yang_ai_lab.hearts_core.records import waveform_record
from timenet_connectors.datasets.yang_ai_lab.hearts_core.release import REPO, REVISION, Waveform
from timenet_connectors.datasets.yang_ai_lab.hearts_coughvid.release import TASKS
from timenet_connectors.datasets.yang_ai_lab.hearts_coughvid.tasks import convert_case
from timenet_connectors.sources.huggingface_hub import hub_snapshot


PCM16_SCALE = 32768


class HeartsCoughvidConnector(BaseConnector[list[Path]]):
    """Mono audio is derived from COUGHVID recordings for the HEARTS tasks."""

    async def download_async(self, cache_dir: Path) -> list[Path]:  # ruff: ignore[no-self-use]
        """The COUGHVID cases are downloaded from the fixed HEARTS revision.

        Returns:
            Paths to the downloaded release roots.
        """
        return [await hub_snapshot(REPO, REVISION, cache_dir, ("coughvid/*/*.pkl",))]

    def compose(self, raw_refs: list[Path], context: BuildContext) -> TimeFDataset:
        """The selected recordings are converted using the benchmark's audio settings.

        Returns:
            The HEARTS COUGHVID task dataset with the published answers.
        """
        root = raw_refs[0]
        requested = {f"coughvid-{case.subject()}" for case in iter_cases(root, TASKS)}
        parents = parent_records(context, requested)
        dataset = TimeFDataset(metadata=self.metadata())
        for case in iter_cases(root, TASKS):
            original = parents[f"coughvid-{case.subject()}"]
            waveform = cast("Waveform", case.definition.inputs[0])
            record = waveform_record(case, waveform, subject=case.subject())
            record.sources[0].signals = (_audio(record.signals[0], original),)
            record.metadata.update(
                {"parent_dataset": "epfl/coughvid@1.0.0", "parent_record": original.metadata["source_record_id"]}
            )
            dataset.add_record(record=record)
            dataset.add_tasks(tasks=[convert_case(case, (record,))])
        return dataset


def _audio(expected: Signal, record: Record) -> Signal:
    if not record.signals:
        raise TimeFFormatError(f"{expected.name}: original COUGHVID recording has no decodable audio")
    original = record.signals[0]
    if (
        not isinstance(expected.time_axis, RegularAxis)
        or not isinstance(original.time_axis, RegularAxis)
        or expected.time_axis.period_us != original.time_axis.period_us
    ):
        raise TimeFFormatError(f"{expected.name}: HEARTS audio rate differs from the original COUGHVID recording")

    def load() -> pa.Array:
        values = original.to_numpy()
        if str(record.metadata["filename"]).endswith((".webm", ".ogg")):
            values = np.clip(np.rint(values * PCM16_SCALE), -PCM16_SCALE, PCM16_SCALE - 1) / PCM16_SCALE
        if original.spec.value_shape:
            values = values.mean(axis=1)
        return pa.array(values, type=pa.float32())

    # HEARTS used a PCM16 decoder. Decoder versions can round differently by one PCM16 step.
    signal = derived_signal(expected, original, load, parent="epfl/coughvid@1.0.0", atol=1 / PCM16_SCALE)
    signal.metadata.update(transform="mono; PCM16 for WebM and Ogg", comparison_atol=1 / PCM16_SCALE)
    return signal


CONNECTOR = HeartsCoughvidConnector
