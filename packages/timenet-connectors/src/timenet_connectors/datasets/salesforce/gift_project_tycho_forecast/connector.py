"""Forecasting tasks from the weekly disease reports of Project Tycho, for US states and cities."""

from collections.abc import Iterator
from dataclasses import dataclass, replace
from datetime import datetime, timedelta
import re

import numpy as np
import pyarrow as pa

from timenet.errors import TimeNetConnectorError
from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg
from timenet_connectors.bases.gift_eval import BaseGiftEvalForecastConnector, GiftEvalRow
from timenet_connectors.sources.forecasting import ForecastSeries, ForecastVariable


_ITEM_ID = re.compile(
    r"(?P<state>[A-Z]{2})_(?P<place>.+)_(?P<level>STATE|CITY)_(?P<disease>.+)_(?P<event>CASES|DEATHS)"
)

_PLACES = {"STATE": "one US state or other state-level area", "CITY": "one US city"}

_DISEASES = {
    "ANTHRAX": "anthrax",
    "CHICKENPOX [VARICELLA]": "chickenpox",
    "CHLAMYDIA": "chlamydia",
    "COCCIDIOIDOMYCOSIS": "coccidioidomycosis",
    "CRYPTOSPORIDIOSIS": "cryptosporidiosis",
    "DIPHTHERIA": "diphtheria",
    "DYSENTERY": "dysentery",
    "GIARDIASIS": "giardiasis",
    "GONORRHEA": "gonorrhea",
    "HEPATITIS A": "hepatitis A",
    "INFLUENZA": "influenza",
    "LEPROSY": "leprosy",
    "LYME DISEASE": "Lyme disease",
    "MEASLES": "measles",
    "MENINGITIS": "meningitis",
    "MUMPS": "mumps",
    "PELLAGRA": "pellagra",
    "PNEUMONIA": "pneumonia",
    "PNEUMONIA AND INFLUENZA": "pneumonia and influenza",
    "POLIOMYELITIS": "poliomyelitis",
    "RABIES IN ANIMALS": "rabies in animals",
    "RUBELLA": "rubella",
    "SALMONELLOSIS": "salmonellosis",
    "SCARLET FEVER": "scarlet fever",
    "SHIGELLOSIS": "shigellosis",
    "SMALLPOX": "smallpox",
    "STREPTOCOCCAL DISEASE, INVASIVE GROUP A": "invasive group A streptococcal disease",
    "STREPTOCOCCAL SORE THROAT": "streptococcal sore throat",
    "TUBERCULOSIS [PHTHISIS PULMONALIS]": "tuberculosis",
    "TYPHOID FEVER [ENTERIC FEVER]": "typhoid fever",
    "TYPHUS FEVER": "typhus fever",
    "WHOOPING COUGH [PERTUSSIS]": "whooping cough",
}
"""The plain name of each disease in the item identifiers."""

_MISSING = MissingValues(
    reason=MissingReason.NOT_RECORDED,
    description=(
        "The source has no count for that week, or its value was removed because it is not a report of that "
        "week. A week with a report of no cases or deaths has the value 0."
    ),
)
_CASES = TimeSeriesSpec(
    spec_type="tycho_weekly_disease_cases",
    name="Reported cases of a disease",
    unit_value=ureg.dimensionless,
    missing=_MISSING,
)
_DEATHS = TimeSeriesSpec(
    spec_type="tycho_weekly_disease_deaths",
    name="Reported deaths from a disease",
    unit_value=ureg.dimensionless,
    missing=_MISSING,
)


@dataclass(frozen=True)
class _WrongWeeks:
    """Weeks in which some series hold values that are not reports of these weeks."""

    item_suffix: str
    """The end of the identifiers of the series."""
    first: datetime
    """The first day of the first week."""
    last: datetime
    """The first day of the last week."""


# The README gives the evidence for each entry.
_WRONG_WEEKS = (
    # The population of the city.
    _WrongWeeks("ME_PORTLAND_CITY_CHICKENPOX [VARICELLA]_CASES", datetime(1925, 4, 5), datetime(1925, 4, 5)),
    _WrongWeeks("IA_WATERLOO_CITY_CHICKENPOX [VARICELLA]_CASES", datetime(1927, 10, 9), datetime(1927, 10, 9)),
    # The chlamydia cases of the same week.
    _WrongWeeks("_STATE_GIARDIASIS_CASES", datetime(2006, 8, 27), datetime(2006, 8, 27)),
    # 287 cases in 15 states, in a year with at most 5 in any other week.
    _WrongWeeks("_STATE_SMALLPOX_CASES", datetime(1948, 9, 5), datetime(1948, 9, 5)),
    # Estimates that CDC printed in place of missing reports.
    _WrongWeeks("IL_CHICAGO_CITY_PNEUMONIA AND INFLUENZA_DEATHS", datetime(1984, 11, 18), datetime(1990, 12, 23)),
    _WrongWeeks("TX_HOUSTON_CITY_PNEUMONIA AND INFLUENZA_DEATHS", datetime(1987, 3, 1), datetime(1990, 11, 11)),
    _WrongWeeks("KS_WICHITA_CITY_PNEUMONIA AND INFLUENZA_DEATHS", datetime(1988, 7, 3), datetime(1988, 11, 20)),
)


class ProjectTychoForecastConnector(BaseGiftEvalForecastConnector, source_key="project_tycho"):
    """Convert weekly counts of cases or deaths, each for one disease in one US state or city."""

    def series(self, row: GiftEvalRow) -> Iterator[ForecastSeries]:
        """Yield the series of an item, with null for wrong values and with its place and disease in the metadata.

        Args:
            row: One item of the source.

        Yields:
            The series.

        Raises:
            TimeNetConnectorError: If the identifier does not name a state, a place, a known disease and an event.
        """
        match = _ITEM_ID.fullmatch(row.item_id)
        if match is None or match["disease"] not in _DISEASES:
            raise TimeNetConnectorError(f"project_tycho: cannot read the item identifier {row.item_id!r}")
        disease, place = _DISEASES[match["disease"]], _PLACES[match["level"]]
        if match["event"] == "CASES":
            variable = ForecastVariable("cases", _CASES, f"the weekly number of reported cases of {disease} in {place}")
        else:
            variable = ForecastVariable(
                "deaths", _DEATHS, f"the weekly number of reported deaths from {disease} in {place}"
            )
        yield self.to_series(
            replace(row, targets=tuple(_without_wrong_weeks(row, counts) for counts in row.targets)),
            (variable,),
            state=match["state"],
            place=match["place"],
            place_level=match["level"].lower(),
            disease=disease,
        )


def _without_wrong_weeks(row: GiftEvalRow, counts: pa.Array) -> pa.Array:
    """Return the counts of an item with NaN in its weeks of :data:`_WRONG_WEEKS`."""
    values = counts.to_numpy(zero_copy_only=False).copy()
    for wrong in _WRONG_WEEKS:
        if row.item_id.endswith(wrong.item_suffix):
            first, last = ((day - row.start) // timedelta(weeks=1) for day in (wrong.first, wrong.last))
            values[max(first, 0) : max(last + 1, 0)] = np.nan
    return pa.array(values)


CONNECTOR = ProjectTychoForecastConnector
