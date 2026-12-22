"""HEARTS cases built from public COUGHVID recordings."""

from collections.abc import Mapping

import numpy as np
import pyarrow as pa
from typing_extensions import override

from timenet.dataset import Record, RegularAxis, Signal, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts.corpus import HeartsCorpus
from timenet_connectors.datasets.yang_ai_lab.hearts.coughvid.release import TASKS, CoughvidTaskDef
from timenet_connectors.datasets.yang_ai_lab.hearts.coughvid.tasks import convert_case
from timenet_connectors.datasets.yang_ai_lab.hearts.derived import (
    ParentRecords,
    benchmark_signal_checked_against_original,
)
from timenet_connectors.datasets.yang_ai_lab.hearts.records import waveform_record


PCM16_SCALE = 32768


class CoughvidCorpus(HeartsCorpus[CoughvidTaskDef]):
    """Mono audio is derived from COUGHVID recordings for the HEARTS tasks.

    WebM and Ogg recordings use the benchmark's 16-bit PCM conversion. The resulting samples
    are checked against the benchmark with a tolerance of one PCM step.
    """

    parent_alias = ParentAlias("coughvid")

    def __init__(self, tasks: Mapping[str, CoughvidTaskDef] = TASKS) -> None:
        super().__init__(tasks)

    @override
    def parent_record_ids_of_case(self, case: Case[CoughvidTaskDef]) -> tuple[str]:
        """The recording of the case is requested."""
        return (_recording_record_id(case),)

    @override
    def add_case_to_dataset(self, dataset: TimeFDataset, case: Case[CoughvidTaskDef], parent: ParentRecords) -> None:
        """The selected recording is converted using the benchmark's audio settings."""
        original = parent.record_with_source_id(_recording_record_id(case))
        record = waveform_record(case, case.definition.waveform, subject=case.subject())
        record.sources[0].signals = (_audio(record.signals[0], original, parent),)
        record.metadata.update(parent.lineage_of_copy(original))
        dataset.add_record(record=record)
        dataset.add_tasks(tasks=[convert_case(case, (record,))])


def _recording_record_id(case: Case[CoughvidTaskDef]) -> str:
    return f"coughvid-{case.subject()}"


def _audio(expected: Signal, record: Record, parent: ParentRecords) -> Signal:
    if not record.signals:
        raise TimeNetConnectorError(f"{expected.name}: original COUGHVID recording has no decodable audio")
    original = record.signals[0]
    if (
        not isinstance(expected.time_axis, RegularAxis)
        or not isinstance(original.time_axis, RegularAxis)
        or expected.time_axis.period_us != original.time_axis.period_us
    ):
        raise TimeNetConnectorError(f"{expected.name}: HEARTS audio rate differs from the original COUGHVID recording")

    def load() -> pa.Array:
        values = original.to_numpy()
        if str(record.metadata["filename"]).endswith((".webm", ".ogg")):
            values = np.clip(np.rint(values * PCM16_SCALE), -PCM16_SCALE, PCM16_SCALE - 1) / PCM16_SCALE
        if original.spec.value_shape:
            values = values.mean(axis=1)
        return pa.array(values, type=pa.float32())

    # HEARTS used a PCM16 decoder. Decoder versions can round differently by one PCM16 step.
    signal = benchmark_signal_checked_against_original(
        expected, original, load, parent=parent.release, atol=1 / PCM16_SCALE
    )
    signal.metadata.update(transform="mono; PCM16 for WebM and Ogg", comparison_atol=1 / PCM16_SCALE)
    return signal
