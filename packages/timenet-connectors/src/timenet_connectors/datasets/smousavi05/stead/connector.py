"""The STEAD connector.

SeisBench publishes STEAD as one metadata table and one waveform file. Each row of the table is one
trace: 60 s of ground motion in three components, of a local earthquake or of noise. Each trace
becomes one record. README.md states what the connector leaves out, and what is known to be wrong
with the labels.
"""

from collections.abc import Iterator
from dataclasses import dataclass
from datetime import UTC
from enum import StrEnum, unique
from functools import partial
from pathlib import Path

from timenet.connectors import BaseConnector
from timenet.dataset import Record, RegularAxis, Signal, Source, TimeFDataset
from timenet.errors import TimeNetConnectorError
from timenet.types import (
    Annotation,
    ClassificationTask,
    Label,
    LabelSet,
    LocalizationMode,
    ScalarPredictionTask,
    Task,
    TemporalLocalizationTask,
    TimeOrigin,
    TimePoint,
    TimeSeriesSpec,
    ureg,
)
from timenet_connectors.datasets.smousavi05.stead.source_data import (
    COMPONENTS,
    N_SAMPLES,
    EarthquakeCells,
    TraceRow,
    WaveformReader,
)
from timenet_connectors.download import Artifact, download_files
from timenet_connectors.sources.readers import CsvDataReader


# The backup server of SeisBench. Its main server, hifis-storage.desy.de, did not answer in December 2026.
_MIRROR_URL = "https://seisbench.gfz.de/mirror/datasets/stead"
_METADATA_SHA256 = "9b9007406ebfef8c182060c8bb4266d29bbc433985f91f7e2dc476c8aca08efe"
_WAVEFORMS_SHA256 = "4d73f567d9ea85fcdea5f2d8bf9cf47fd2e0c25b602793d41f56713efba62b1b"

_SAMPLING_RATE_HZ = 100
_US_PER_SAMPLE = 1_000_000 // _SAMPLING_RATE_HZ
_TIME_AXIS = RegularAxis.from_rate_hz(_SAMPLING_RATE_HZ)
_SEISMOGRAM = TimeSeriesSpec(spec_type="seismogram", name="Ground motion", unit_value=ureg.count)
_SOURCE_NAME = "Seismic station"

# The one trace whose coda end, sample 6000, lies after its last sample, 5999.
_TRACE_WITH_CODA_END_AFTER_LAST_SAMPLE = "TRF.AK_20150225093858_EV"


@unique
class AnnotationKey(StrEnum):
    """Keys of the record annotations. A derived dataset reads the labels of a record by them."""

    P_ARRIVAL = "p_arrival"
    S_ARRIVAL = "s_arrival"
    CODA_END = "coda_end"
    MAGNITUDE = "magnitude"
    MAGNITUDE_SCALE = "magnitude_scale"
    DISTANCE = "distance"
    DEPTH = "depth"
    EARTHQUAKE_ID = "earthquake_id"
    NETWORK_CODE = "network_code"
    STATION_CODE = "station_code"
    CHANNEL_CODE = "channel_code"


_EARTHQUAKE = "earthquake"
_NOISE = "noise"
_TRACE_CATEGORIES = LabelSet(
    [
        Label(name=_EARTHQUAKE, description="The trace holds the P wave and the S wave of a local earthquake."),
        Label(name=_NOISE, description="The trace holds no known earthquake."),
    ],
    annotations=[Annotation("name", value="trace_category")],
)

_CLASSIFICATION_PROMPT = "Does this seismogram show a local earthquake or only noise?"
# The answer gives these keys as names, so the prompt states them.
_LOCALIZATION_PROMPT = (
    f"Locate the P arrival ({AnnotationKey.P_ARRIVAL}) and the S arrival ({AnnotationKey.S_ARRIVAL}) of the earthquake."
)
_MAGNITUDE_PROMPT = "What is the magnitude of the earthquake, on the given scale?"

# The columns that stay in the record metadata as the release states them. The other earthquake
# columns are annotations, except the back azimuth and the distance in degrees (see README.md).
_EARTHQUAKE_METADATA_COLUMNS = {
    "path_p_travel_sec",
    "source_origin_time",
    "source_origin_uncertainty_sec",
    "source_latitude_deg",
    "source_longitude_deg",
    "source_error_sec",
    "source_gap_deg",
    "source_horizontal_uncertainty_km",
    "source_depth_uncertainty_km",
    "source_magnitude_author",
    "source_mechanism_strike_dip_rake",
    "trace_snr_db",
}


@dataclass(frozen=True)
class SteadSource:
    """The fetched files, by path."""

    metadata_path: Path
    """``metadata.csv``: one row for each trace."""
    waveforms_path: Path
    """``waveforms.hdf5``: the samples of every trace."""


def _sample_time_point(sample: float) -> TimePoint:
    """Give the time of a sample position, which can lie between two samples."""
    return TimePoint.micros(round(sample * _US_PER_SAMPLE))


def _build_pick_annotation(key: AnnotationKey, sample: float, status: str, weight: float | None) -> Annotation:
    """Build the annotation of one arrival, with who picked it as its source."""
    return Annotation(
        key,
        span=_sample_time_point(sample),
        source=status,
        occurrence_metadata={} if weight is None else {"weight": weight},
    )


def _build_earthquake_annotations(trace_name: str, earthquake: EarthquakeCells) -> list[Annotation]:
    """Build the annotations that only an earthquake trace has."""
    annotations = [
        _build_pick_annotation(
            AnnotationKey.P_ARRIVAL,
            earthquake.trace_p_arrival_sample,
            earthquake.trace_p_status,
            earthquake.trace_p_weight,
        ),
        _build_pick_annotation(
            AnnotationKey.S_ARRIVAL,
            earthquake.trace_s_arrival_sample,
            earthquake.trace_s_status,
            earthquake.trace_s_weight,
        ),
        Annotation(AnnotationKey.MAGNITUDE, value=earthquake.source_magnitude),
        Annotation(AnnotationKey.DISTANCE, value=earthquake.source_distance_km, unit="km"),
        Annotation(AnnotationKey.EARTHQUAKE_ID, value=earthquake.source_id),
    ]
    if trace_name != _TRACE_WITH_CODA_END_AFTER_LAST_SAMPLE:
        annotations.append(
            Annotation(AnnotationKey.CODA_END, span=_sample_time_point(earthquake.trace_coda_end_sample))
        )
    if earthquake.source_magnitude_type is not None:
        annotations.append(Annotation(AnnotationKey.MAGNITUDE_SCALE, value=earthquake.source_magnitude_type))
    if earthquake.source_depth_km is not None:
        annotations.append(Annotation(AnnotationKey.DEPTH, value=earthquake.source_depth_km, unit="km"))
    return annotations


def _build_record(row: TraceRow, reader: WaveformReader) -> Record:
    """Build the record of one trace: its three components, lazily read, and what the release states about it."""
    annotations = [
        Annotation(AnnotationKey.STATION_CODE, value=row.station_code),
        Annotation(AnnotationKey.CHANNEL_CODE, value=row.trace_channel),
    ]
    if row.station_network_code is not None:
        annotations.append(Annotation(AnnotationKey.NETWORK_CODE, value=row.station_network_code))
    metadata = {
        "trace_name": row.trace_name_original,
        "seisbench_trace_name": row.trace_name,
        **row.model_dump(include={"station_latitude_deg", "station_longitude_deg", "station_elevation_m"}),
    }
    if row.earthquake is not None:
        annotations += _build_earthquake_annotations(row.trace_name_original, row.earthquake)
        metadata |= row.earthquake.model_dump(include=_EARTHQUAKE_METADATA_COLUMNS, exclude_none=True)

    signals = [
        Signal.from_loader(
            name=component,
            spec=_SEISMOGRAM,
            time_axis=_TIME_AXIS,
            n_values=N_SAMPLES,
            null_count=0,
            loader=partial(reader.read_component, row.trace_name, component),
        )
        for component in COMPONENTS
    ]
    return Record(
        sources=[Source(_SOURCE_NAME, signals=signals)],
        start_time=TimeOrigin(row.trace_start_time.replace(tzinfo=UTC)),
        annotations=annotations,
        metadata=metadata,
    )


def _iter_record_tasks(record: Record) -> Iterator[Task]:
    """Give the tasks of one trace. A noise trace has only the classification task."""
    annotations = {annotation.key: annotation for annotation in record.annotations}
    yield ClassificationTask(
        inputs=[record],
        prompt=_CLASSIFICATION_PROMPT,
        targets=_EARTHQUAKE if AnnotationKey.P_ARRIVAL in annotations else _NOISE,
        label_set=_TRACE_CATEGORIES,
    )
    if AnnotationKey.P_ARRIVAL in annotations:
        yield TemporalLocalizationTask(
            inputs=[record],
            prompt=_LOCALIZATION_PROMPT,
            # The coda end is no target: a fifth of them are limits of the algorithm (see README.md).
            target_annotations=[annotations[AnnotationKey.P_ARRIVAL], annotations[AnnotationKey.S_ARRIVAL]],
            # Some traces hold a second earthquake that the release does not mark (see README.md).
            mode=LocalizationMode.SPARSE,
        )
    if AnnotationKey.MAGNITUDE_SCALE in annotations:
        yield ScalarPredictionTask(
            inputs=[record],
            prompt=_MAGNITUDE_PROMPT,
            input_annotations=[annotations[AnnotationKey.MAGNITUDE_SCALE]],
            target_annotations=[annotations[AnnotationKey.MAGNITUDE]],
            target_name="magnitude",
        )


class SteadConnector(BaseConnector[SteadSource]):
    """Connector for STEAD, the Stanford Earthquake Dataset, from its SeisBench copy."""

    async def download_async(self, cache_dir: Path) -> SteadSource:  # ruff: ignore[no-self-use]
        """Get the metadata table (403 MB) and the waveform file (91 GB)."""
        metadata_path, waveforms_path = await download_files(
            [
                Artifact(f"{_MIRROR_URL}/{name}", cache_dir / name, sha256=sha256)
                for name, sha256 in (("metadata.csv", _METADATA_SHA256), ("waveforms.hdf5", _WAVEFORMS_SHA256))
            ]
        )
        return SteadSource(metadata_path=metadata_path, waveforms_path=waveforms_path)

    def convert(self, source: SteadSource) -> TimeFDataset:
        """Build one record for each trace, and stream its tasks.

        Returns:
            The dataset, with lazy signals.

        Raises:
            TimeNetConnectorError: If a row does not fit the table's schema, or two rows name the same trace.
        """
        dataset = TimeFDataset(metadata=self.metadata())
        reader = WaveformReader(source.waveforms_path)
        seen_trace_names: set[str] = set()
        for row in CsvDataReader(source.metadata_path, TraceRow).iter_rows():
            if row.trace_name in seen_trace_names:
                raise TimeNetConnectorError(f"{source.metadata_path}: two rows name the trace {row.trace_name!r}")
            seen_trace_names.add(row.trace_name)
            dataset.add_record(_build_record(row, reader))

        dataset.set_task_stream(
            (ClassificationTask, TemporalLocalizationTask, ScalarPredictionTask),
            lambda: (task for record in dataset.records for task in _iter_record_tasks(record)),
        )
        return dataset


CONNECTOR = SteadConnector
