"""The tasks made from COUGHVID recordings: cough detection, diagnosis and audio features."""

from functools import partial

from timenet.dataset import Record
from timenet.types import ClassificationTask, LabelSet, ScalarPredictionTask
from timenet.types.reference_keys import ParentAlias
from timenet_connectors.datasets.yang_ai_lab.hearts.cases import Case
from timenet_connectors.datasets.yang_ai_lab.hearts.corpus import HeartsCorpus, OriginalDataset, named_label_set
from timenet_connectors.datasets.yang_ai_lab.hearts.records import audio_record


_DIAGNOSIS = named_label_set(
    "diagnosis", "upper_infection", "lower_infection", "obstructive_disease", "COVID-19", "healthy_cough"
)


def _recording(case: Case, original: OriginalDataset) -> Record:
    record = audio_record(case, ("audio",), rate_hz=case.payload["sr"], subject=case.subject())
    record.metadata.update(original.lineage(f"coughvid-{case.subject()}"))
    return record


def _answer_yes_or_no(case: Case, original: OriginalDataset, *, labels: LabelSet) -> ClassificationTask:
    return ClassificationTask(
        targets=("true" if case.answer else "false",),
        label_set=labels,
        **case.task_fields(_recording(case, original)),
    )


def _diagnose(case: Case, original: OriginalDataset) -> ClassificationTask:
    return ClassificationTask(
        targets=(case.answer,), label_set=_DIAGNOSIS, **case.task_fields(_recording(case, original))
    )


def _calculate_mfcc_statistics(case: Case, original: OriginalDataset) -> ScalarPredictionTask:
    """Asks for the mean values of the 13 coefficients, followed by their standard deviations."""
    return ScalarPredictionTask(
        targets=(*case.answer["mfcc_mean"], *case.answer["mfcc_std"]),
        target_name="mfcc_mean_std",
        **case.task_fields(_recording(case, original)),
    )


_detect_cough = partial(_answer_yes_or_no, labels=named_label_set("has_cough", "true", "false"))

COUGHVID = HeartsCorpus(
    ParentAlias("coughvid"),
    {
        "coughvid/cough_detection_good_qual": _detect_cough,
        "coughvid/cough_detection_poor_qual": _detect_cough,
        "coughvid/covid_status_classification": partial(
            _answer_yes_or_no, labels=named_label_set("is_covid", "true", "false")
        ),
        "coughvid/diagnosis_classification": _diagnose,
        "coughvid/health_status_classification": partial(
            _answer_yes_or_no, labels=named_label_set("is_healthy", "true", "false")
        ),
        "coughvid/mfcc_mean_std": _calculate_mfcc_statistics,
    },
)
