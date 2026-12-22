"""Records and tasks built from the TSQA release files."""

from collections.abc import Mapping
import os
from pathlib import Path

from pydantic import TypeAdapter, ValidationError

from timenet.dataset import TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.datasets.time_mqa.tsqa.anomaly_detection import AnomalyDetectionRow
from timenet_connectors.datasets.time_mqa.tsqa.classification import ClassificationRow
from timenet_connectors.datasets.time_mqa.tsqa.forecasting import parse_forecasting_row
from timenet_connectors.datasets.time_mqa.tsqa.imputation import ImputationRow
from timenet_connectors.datasets.time_mqa.tsqa.open_ended import MalformedQuestion, parse_open_ended
from timenet_connectors.datasets.time_mqa.tsqa.release import ReleaseFileSpec


ANOMALY_DETECTION = ReleaseFileSpec(
    "anomaly_detection",
    "Anomaly_Detection/anomaly_detection.csv",
    {"anomaly detection": AnomalyDetectionRow.from_release_row},
)
CLASSIFICATION = ReleaseFileSpec(
    "classification", "Classification/classification.csv", {"classification": ClassificationRow.from_release_row}
)
_FORECAST_PARSERS = {"forecasting": parse_forecasting_row, "imputation": ImputationRow.from_release_row}
FORECASTING_IMPUTATION_1 = ReleaseFileSpec(
    "forecasting_imputation_1",
    "Forecasting+Imputation/Forecasting+Imputation_1/forecasting_imputation1.csv",
    _FORECAST_PARSERS,
)
FORECASTING_IMPUTATION_2 = ReleaseFileSpec(
    "forecasting_imputation_2",
    "Forecasting+Imputation/Forecasting+Imputation_2/forecasting_imputation2.csv",
    _FORECAST_PARSERS,
)
OPEN_ENDED_QA = ReleaseFileSpec(
    "open_ended_qa",
    "Open_Ended_QA/open_ended_QA.csv",
    dict.fromkeys(("open_ended_question", "multiple_choice", "true/false", "True/False"), parse_open_ended),
    columns=("application_domain", "task_type", "question_format", "QA_list"),
    empty_rows=frozenset(
        {1383, 3912, 4721, 9429, 9608, 16757, 19059, 19381, 22781, 25262, 25644, 25775, 33694, 33984, 37050, 37380}
    ),
)
_FILES = {
    spec.key: spec
    for spec in (
        ANOMALY_DETECTION,
        CLASSIFICATION,
        FORECASTING_IMPUTATION_1,
        FORECASTING_IMPUTATION_2,
        OPEN_ENDED_QA,
    )
}


class TimeMqaConnector(
    BaseHuggingFaceConnector,
    hf_repo="Time-MQA/TSQA",
    source_revision="a7f9e95667b695d2647b9eff92bb6a38b5183a34",
    source_files={key: spec.filename for key, spec in _FILES.items()},
):
    """Connector for the ``Time-MQA/TSQA`` release on Hugging Face."""

    def convert(self, files: Mapping[str, Path], *, remove_malformed: bool | None = None) -> TimeFDataset:
        """Source rows are sent to the parser for their task family.

        Args:
            files: Local paths of the downloaded CSV files.
            remove_malformed: If true, only blocklisted open-ended questions are omitted.
                By default, TIMENET_TSQA_REMOVE_MALFORMED is used. It defaults to false.

        Returns:
            The dataset populated with records and tasks.

        Raises:
            TimeNetConnectorError: If the removal option is invalid.
        """
        if remove_malformed is None:
            try:
                remove_malformed = TypeAdapter(bool).validate_python(os.getenv("TIMENET_TSQA_REMOVE_MALFORMED", "0"))
            except ValidationError as exc:
                raise TimeNetConnectorError("TIMENET_TSQA_REMOVE_MALFORMED must be a boolean") from exc
        dataset = TimeFDataset(metadata=self.metadata())
        for part, path in files.items():
            spec = _FILES[part]
            blocked = MalformedQuestion.load_blocklist() if remove_malformed and spec is OPEN_ENDED_QA else {}
            for row in spec.read_rows(path):
                if row.number in blocked and blocked[row.number].matches(row.question):
                    continue
                spec.parse(row).add_records_and_task_to(dataset)
        return dataset


CONNECTOR = TimeMqaConnector
