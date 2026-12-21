"""Convert the ARFBench questions and metric series to TimeF.

ARFBench asks 750 multiple-choice questions about 142 metrics from 63 Datadog incidents. A metric is
one monitored quantity, such as the request count of a service. Datadog splits a metric by tags, so
a metric holds one series per tag group, for example one series per host.

Datadog stores a metric at several rollups. A rollup is the metric on a fixed time grid, with one
value per interval of 10, 60, 300, 1800, 3600 or 86400 seconds. The rollups of a metric are
separate exports, not resamplings of one series, and their time ranges and tag groups differ.

Each metric becomes one Record, with one source per tag group and one signal per rollup. A consumer
chooses the rollup. The paper and the charts use the finest one, which the annotation
``finest_interval_s`` names. The release stores naive epochs, and the connector reads them as UTC.
The answer options use the same clock.

Each question becomes one test task over the metric records it cites, and carries the row of the
question as ``question_index`` in its metadata. The connector keeps three oddities of the release
as they are:

- ``query_name`` differs from the metric ID for 122 of the 142 metrics. The release does not
  explain it.
- One end-time answer (row 191, metric 36464_0) is 140 seconds after the end of its series.
- 29 time options are outside every rollup.

:mod:`~timenet_connectors.datasets.datadog.arfbench.series` reads the series files and
:mod:`~timenet_connectors.datasets.datadog.arfbench.questions` reads the question table. The
charts are in ``datadog/arfbench-charts``.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from timenet.dataset import TimeFDataset
from timenet_connectors.bases.huggingface import BaseHuggingFaceConnector
from timenet_connectors.datasets.datadog.arfbench.questions import read_questions
from timenet_connectors.datasets.datadog.arfbench.series import MetricSeriesFiles


if TYPE_CHECKING:
    from collections.abc import Mapping
    from pathlib import Path

REPO = "Datadog/ARFBench"
REVISION = "1cc8ae54e9633f596b755f7c4bce54ccb0cb9f5a"
QA_CSV = "arfbench-qa.csv"
SERIES_DIR = "arfbench-ts-data"  # {metric}_{interval}.parquet: one metric at one rollup interval, in seconds


class ARFBenchConnector(
    BaseHuggingFaceConnector,
    hf_repo=REPO,
    source_revision=REVISION,
    source_files={"questions": QA_CSV, "series": f"{SERIES_DIR}/*.parquet"},
):
    """Connector for the ARFBench questions about the metric series (Hub repo ``Datadog/ARFBench``).

    The values are plain series, so the dataset uses the default Parquet backend.
    """

    def convert(self, files: Mapping[str, Path]) -> TimeFDataset:
        """Create a Record for each metric and a series task for each question.

        Args:
            files: The question table and the series directory.

        Returns:
            The populated dataset.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        metric_records = {
            metric_files.metric: dataset.add_record(metric_files.create_record())
            for metric_files in MetricSeriesFiles.from_series_dir(files["series"])
        }
        for question in read_questions(files["questions"]):
            dataset.add_task(question.create_series_task(metric_records))
        return dataset


CONNECTOR = ARFBenchConnector
