"""The tasks made from HARESPOD: ranking segments by altitude, and pairing segments of the same altitude phase."""

from functools import partial

from timenet.dataset import Record
from timenet.errors import TimeNetConnectorError
from timenet.types import Annotation, AnswerTask, TimeSeriesSpec, TSCorrespondenceTask, ureg
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts.corpus import HeartsCorpus, OriginalDataset
from timenet_connectors.datasets.yang_ai_lab.hearts.records import frame_record


def _min_max_scaled(spec_type: str, name: str) -> TimeSeriesSpec:
    return TimeSeriesSpec(
        spec_type=spec_type, name=f"{name} (min-max scaled)", unit_value=ureg.dimensionless, dtype="float64"
    )


_COLUMN_SPECS = {
    "rsp": _min_max_scaled("respiration_norm", "Respiration"),
    "spo": _min_max_scaled("spo2_norm", "Oxygen saturation"),
    "hr": _min_max_scaled("heart_rate_norm", "Heart rate"),
}


def _rank_by_altitude(case: Case, original: OriginalDataset) -> AnswerTask:
    """Asks for the segment names from the highest altitude to the lowest.

    Returns:
        The task. Its answer lists the names, separated by commas.

    Raises:
        TimeNetConnectorError: If the answer does not name each segment once.
    """
    segments = _segments(case, original, "segment_dfs")
    if sorted(case.answer) != list(segments):
        raise TimeNetConnectorError(f"{case.id}: the ranking {case.answer} must name each of {list(segments)} once")
    return AnswerTask(
        targets=(", ".join(case.answer),),
        input_annotations=_name_segments(segments),
        **case.task_fields(*segments.values()),
    )


def _pair_with_respiration(case: Case, original: OriginalDataset, *, candidates_field: str) -> TSCorrespondenceTask:
    """Asks which candidate segment belongs to each respiration segment.

    Returns:
        The task. Its answers are candidates, in the order of the respiration segments.

    Raises:
        TimeNetConnectorError: If the answer does not pair each segment with one candidate.
    """
    segments = _segments(case, original, "respiration_dfs")
    candidates = _segments(case, original, candidates_field)
    if sorted(case.answer) != list(segments) or sorted(case.answer.values()) != list(candidates):
        raise TimeNetConnectorError(f"{case.id}: {case.answer} must pair {list(segments)} with {list(candidates)}")
    return TSCorrespondenceTask(
        candidate_records=tuple(candidates.values()),
        targets=tuple(candidates[case.answer[name]] for name in segments),
        input_annotations=_name_segments(segments),
        **case.task_fields(*segments.values()),
    )


def _segments(case: Case, original: OriginalDataset, field: str) -> dict[str, Record]:
    """Builds a record for each segment in a field of the case.

    Returns:
        The records in the order of their names in the question. The name ``A`` belongs to the
        frame ``A`` or ``respiration_A``.
    """
    segments = {}
    for frame in sorted(case.payload[field]):
        record = frame_record(
            case, {f"{field}.{frame}": (field, frame)}, _COLUMN_SPECS, subject=case.subject(), name=frame
        ).record
        record.metadata.update(original.lineage(f"harespod-{case.subject()}"))
        segments[frame.rpartition("_")[2]] = record
    return segments


def _name_segments(segments: dict[str, Record]) -> tuple[Annotation, ...]:
    description = "The name of the segment in the question."
    return tuple(
        record.annotate(Annotation(key="segment", value=name, description=description))
        for name, record in segments.items()
    )


HARESPOD = HeartsCorpus(
    ParentAlias("harespod"),
    {
        "harespod/altitude_ranking_respiration": _rank_by_altitude,
        "harespod/altitude_ranking_spo2": _rank_by_altitude,
        "harespod/hr_resp_pairing": partial(_pair_with_respiration, candidates_field="hr_dfs"),
        "harespod/spo2_resp_pairing": partial(_pair_with_respiration, candidates_field="spo_dfs"),
    },
)
