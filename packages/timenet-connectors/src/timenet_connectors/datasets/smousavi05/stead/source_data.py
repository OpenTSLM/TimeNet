"""Read the two files of the SeisBench copy of STEAD: the metadata table and the waveforms."""

from datetime import datetime
from functools import cached_property, lru_cache
from pathlib import Path
import re
from typing import Annotated, Literal

import h5py
from jaxtyping import Float32
import numpy as np
import pyarrow as pa
from pydantic import Field, field_validator, model_validator

from timenet.errors import TimeNetConnectorError
from timenet_connectors.sources.readers import DataRow


N_SAMPLES = 6000
"""The number of samples in each trace: 60 s at 100 Hz."""

COMPONENTS = ("Z", "N", "E")
"""The components in the order that the waveform file stores them (its ``component_order``)."""

PickStatus = Literal["manual", "automatic", "autopicker"]
"""Who picked an arrival: an analyst, the software of a seismic network, or the authors' PhaseNet model."""

PickWeight = Annotated[float, Field(ge=0, le=1)]
"""The quality of a picked arrival."""

_EMPTY_CELLS = frozenset({"", "None", "none"})
"""How the metadata table writes a missing value."""

_WAVEFORM_LOCATION = re.compile(rf"(?P<bucket>bucket\d+)\$(?P<row>\d+),:{len(COMPONENTS)},:{N_SAMPLES}")
"""A SeisBench trace name, such as ``bucket228$998,:3,:6000``: an HDF5 dataset, a row in it, and the trace's shape."""


class EarthquakeCells(DataRow):
    """The cells that only an earthquake trace fills. The units are in the column names."""

    trace_p_arrival_sample: float
    trace_p_status: PickStatus
    trace_p_weight: PickWeight | None = None
    path_p_travel_sec: float
    trace_s_arrival_sample: float
    trace_s_status: PickStatus
    trace_s_weight: PickWeight | None = None
    source_id: str
    source_origin_time: str
    source_origin_uncertainty_sec: float | None = None
    source_latitude_deg: float
    source_longitude_deg: float
    source_error_sec: float | None = None
    source_gap_deg: float | None = None
    source_horizontal_uncertainty_km: float | None = None
    source_depth_km: float | None = None
    source_depth_uncertainty_km: float | None = None
    source_magnitude: float
    source_magnitude_type: str | None = None
    source_magnitude_author: str | None = None
    source_mechanism_strike_dip_rake: str | None = None
    source_distance_deg: float
    source_distance_km: float
    path_back_azimuth_deg: float
    trace_snr_db: str
    trace_coda_end_sample: float

    @field_validator("trace_coda_end_sample", mode="before")
    @classmethod
    def _strip_array_brackets(cls, cell: str) -> str:
        """Turn the printed NumPy array ``[[2896.]]`` into ``2896.``."""
        return cell.removeprefix("[[").removesuffix("]]")

    @model_validator(mode="after")
    def _check_p_arrives_before_s_in_the_trace(self) -> "EarthquakeCells":
        if not 0 <= self.trace_p_arrival_sample < self.trace_s_arrival_sample < N_SAMPLES:
            raise ValueError("the P wave must arrive before the S wave, and both inside the trace")
        return self


class TraceRow(DataRow):
    """One row of ``metadata.csv``: a trace, and its earthquake unless it is noise."""

    trace_name: str
    trace_name_original: str
    trace_category: Literal["earthquake_local", "noise"]
    trace_start_time: datetime
    trace_channel: str
    station_network_code: str | None = None
    station_code: str
    station_latitude_deg: float
    station_longitude_deg: float
    station_elevation_m: float
    split: str
    earthquake: EarthquakeCells | None = None

    @model_validator(mode="before")
    @classmethod
    def _nest_earthquake_cells(cls, cells: dict[str, str]) -> dict[str, object]:
        """Drop the empty cells and move the earthquake's cells into their own mapping."""
        filled = {column: cell for column, cell in cells.items() if cell not in _EMPTY_CELLS}
        earthquake = {column: filled.pop(column) for column in EarthquakeCells.model_fields if column in filled}
        return {**filled, "earthquake": earthquake} if earthquake else dict(filled)

    @model_validator(mode="after")
    def _check_category_matches_cells(self) -> "TraceRow":
        if (self.trace_category == "noise") != (self.earthquake is None):
            raise ValueError(f"a {self.trace_category} trace has the wrong cells for its category")
        return self


class WaveformReader:
    """Read traces from ``waveforms.hdf5`` for lazy signals, caching the last trace for its three components."""

    def __init__(self, path: Path) -> None:
        self._path = path
        self._cached_trace = lru_cache(maxsize=1)(self._read_trace)

    @cached_property
    def _buckets(self) -> h5py.Group:
        """The open waveform file. It closes when this reader is garbage-collected."""
        return h5py.File(self._path, "r")["data"]

    def read_component(self, trace_name: str, component: str) -> pa.Array:
        """Read the samples of one component of a trace, named as SeisBench names it."""
        return pa.array(self._cached_trace(trace_name)[COMPONENTS.index(component)], type=pa.float32())

    def has_identical_components(self, trace_name: str) -> bool:
        """Tell whether the three components of a trace hold the same samples."""
        samples = self._cached_trace(trace_name)
        return bool((samples == samples[0]).all())

    def _read_trace(self, trace_name: str) -> Float32[np.ndarray, "3 6000"]:
        location = _WAVEFORM_LOCATION.fullmatch(trace_name)
        if location is None:
            raise TimeNetConnectorError(f"{self._path}: {trace_name!r} does not name a trace of the waveform file")
        try:
            samples = np.asarray(self._buckets[location["bucket"]][int(location["row"])], dtype=np.float32)
        except (KeyError, IndexError, ValueError, OSError) as exc:
            raise TimeNetConnectorError(f"{self._path}: cannot read trace {trace_name!r}: {exc}") from exc
        if samples.shape != (len(COMPONENTS), N_SAMPLES) or not np.isfinite(samples).all():
            raise TimeNetConnectorError(
                f"{self._path}: trace {trace_name!r} is not {len(COMPONENTS)} x {N_SAMPLES} finite samples"
            )
        return samples
