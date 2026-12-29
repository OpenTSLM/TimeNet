"""Forecasting tasks from the weekly influenza laboratory tests of CDC FluView (WHO/NREVSS)."""

from collections.abc import Iterator
from dataclasses import replace
from datetime import datetime, timedelta

import numpy as np
import pyarrow as pa

from timenet.errors import TimeNetConnectorError
from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector, GiftEvalRow
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable


_MISSING = MissingValues(
    reason=MissingReason.NOT_RECORDED,
    description="CDC has no laboratory reports from the area for that week.",
)


def _count(name: str, spec_type: str, title: str, description: str) -> ForecastVariable:
    """Describe a weekly count of specimens."""
    spec = TimeSeriesSpec(spec_type=spec_type, name=title, unit_value=ureg.dimensionless, missing=_MISSING)
    return ForecastVariable(name, spec, f"the weekly number of respiratory specimens {description}")


_AREA = "in the United States or in one part of it"

# CDC weeks start on Sunday. These are the first days of week 40 of 1997 and of 2010.
_AREA_START = datetime(1997, 9, 28)
_STATE_START = datetime(2010, 10, 3)
_AREA_WEEKS = 1359
_STATE_ROWS = 270

# In state series, these rows hold totals of a whole season, mixed with weekly counts of other states.
_SEASON_ROWS = (238, *range(262, 270))
# Up to this row (week 39 of 2008), CDC's file for the HHS regions holds the counts of the nine census divisions.
# Region 1 consists of the same states as the first division, so only its counts are right.
_FIRST_HHS_ROW = 574
# Up to this row (week 39 of 2001), many laboratories did not report in summer, and CDC's files give 0 specimens.
_FIRST_YEAR_ROUND_ROW = 209


class CdcFluViewLabForecastConnector(BaseGiftEvalForecastConnector, source_key="cdc_fluview_who_nrevss"):
    """Convert the weekly influenza tests of the United States, its regions and its states."""

    TARGETS = (
        _count(
            "total_specimens",
            "influenza_specimens_tested",
            "Specimens tested for influenza",
            f"tested for influenza {_AREA}",
        ),
        _count(
            "influenza_a",
            "influenza_a_positive_specimens",
            "Specimens positive for influenza A, without H3N2v",
            f"that tested positive for influenza A {_AREA}, without the variant virus H3N2v",
        ),
        _count(
            "influenza_b",
            "influenza_b_positive_specimens",
            "Specimens positive for influenza B",
            f"that tested positive for influenza B {_AREA}",
        ),
        _count(
            "influenza_a_h3n2v",
            "influenza_a_h3n2v_positive_specimens",
            "Specimens positive for the variant influenza virus A(H3N2)v",
            f"that tested positive for the variant influenza virus A(H3N2)v {_AREA}",
        ),
    )

    def series(self, row: GiftEvalRow) -> Iterator[ForecastSeries]:
        """Yield the series of an area without wrong rows, or none if the area has no reports.

        Args:
            row: One item of the source.

        Yields:
            The series, with null for weeks without reports and with the area in the metadata.

        Raises:
            TimeNetConnectorError: If the series has an unexpected length.
        """
        level, _, area = row.item_id.partition("_")
        counts = np.stack([channel.to_numpy(zero_copy_only=False) for channel in row.targets])
        expected = _STATE_ROWS if level == "states" else _AREA_WEEKS
        if counts.shape[1] != expected:
            raise TimeNetConnectorError(f"item {row.item_id}: expected {expected} rows, found {counts.shape[1]}")

        if level == "states":
            start = _STATE_START
            counts = np.delete(counts, _SEASON_ROWS, axis=1)
            unreported = counts[0] == 0
        else:
            start = _AREA_START
            unreported = (counts[0] == 0) & (np.arange(_AREA_WEEKS) < _FIRST_YEAR_ROUND_ROW)
        if unreported.all():
            return
        first = _FIRST_HHS_ROW if level == "hhs" and area != "Region 1" else 0
        targets = tuple(pa.array(channel[first:], mask=unreported[first:]) for channel in counts)
        corrected = replace(row, start=start + timedelta(weeks=first), targets=targets)
        yield self.to_series(corrected, self.TARGETS, area_level=level, area=area or "United States")


CONNECTOR = CdcFluViewLabForecastConnector
