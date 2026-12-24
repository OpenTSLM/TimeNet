"""Describes the files, array layouts and attribute labels of the VerbalTS release (Gu et al., Appendix A)."""

import csv
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

from timenet.types import Annotation, Split
from timenet_connectors.download import Artifact


SPLITS = {"train": Split.TRAIN, "valid": Split.VALIDATION, "test": Split.TEST}


def artifacts(root: Path) -> list[Artifact]:
    """Returns the authors' Google Drive files with the checksums from files.csv."""
    with Path(__file__).with_name("files.csv").open(encoding="utf-8") as pins:
        return [
            Artifact.from_google_drive(row["drive_id"], root / row["path"], sha256=row["sha256"])
            for row in csv.DictReader(pins)
        ]


@dataclass(frozen=True)
class Attribute:
    """An attribute column of the release, with its annotation key and the label of each code."""

    column: str
    key: str
    labels: tuple[str | int, ...]

    def annotations(self) -> tuple[Annotation, ...]:
        """Builds one annotation per label, in the order of the source codes."""
        return tuple(Annotation(self.key, value=label) for label in self.labels)


@dataclass(frozen=True)
class Component:
    """One of the six datasets in the release, with its array layout, channels and attributes.

    ``channels`` is empty if each window holds a single variable. The first attribute then names it.
    """

    name: str
    steps: int
    channels: tuple[str, ...]
    attributes: tuple[Attribute, ...]
    kind: str
    measurement: str
    rate_hz: Fraction | None = None
    captions: int = 1

    @property
    def single_variable(self) -> bool:
        """Whether each window holds a single variable, which the ``var_id`` attribute names."""
        return self.attributes[0].column == "var_id"


def _synthetic(suffix: str) -> tuple[Attribute, ...]:
    return (
        Attribute(f"trend_types{suffix}", "trend_type", ("linear", "quadratic", "exponential", "logistic")),
        Attribute(f"trend_directions{suffix}", "trend_direction", ("up", "down")),
        Attribute(f"season_cycles{suffix}", "season_cycles", (0, 1, 2, 4)),
    )


_SHAPE = (
    Attribute("trend", "trend", ("upward", "downward")),
    # The release stores the index of the Fourier component, so code 0 is one cycle per window.
    Attribute("season", "season_cycles", tuple(range(1, 10))),
    Attribute("skewness", "skewness", ("negative", "positive", "symmetrical")),
    Attribute("kurtosis", "kurtosis", ("low", "normal", "high")),
)
# The Xsens order is published in blindways/BlindWays_vizualisation, visualize_blindways.py.
_JOINTS = (
    "pelvis",
    "L5",
    "L3",
    "T12",
    "T8",
    "neck",
    "head",
    "right_shoulder",
    "right_upper_arm",
    "right_forearm",
    "right_hand",
    "left_shoulder",
    "left_upper_arm",
    "left_forearm",
    "left_hand",
    "right_upper_leg",
    "right_lower_leg",
    "right_foot",
    "right_toe",
    "left_upper_leg",
    "left_lower_leg",
    "left_foot",
    "left_toe",
    "prop",
)
WEATHER = Component(
    "Weather",
    36,
    (
        "p",
        "T",
        "Tpot",
        "Tdew",
        "rh",
        "VPmax",
        "VPact",
        "VPdef",
        "sh",
        "H2OC",
        "rho",
        "wv",
        "max. wv",
        "wd",
        "rain",
        "raining",
        "SWDR",
        "PAR",
        "max. PAR",
        "Tlog",
        "CO2",
    ),
    (
        Attribute("season", "season", ("spring", "summer", "fall", "winter")),
        Attribute("time", "time_of_day", ("early morning", "morning", "afternoon", "evening")),
        Attribute("weather", "weather_condition", ("sunny", "cloudy", "rain", "foggy", "snowy", "unknown")),
        Attribute("temperature", "temperature_trend", ("increase", "decrease", "steady", "unknown")),
        Attribute("wind", "wind_direction", ("S", "N", "W", "E", "SW", "SE", "NW", "NE", "unknown")),
        Attribute("atmospher", "pressure_level", ("low", "average", "high", "unknown")),
        Attribute("humidity", "humidity_level", ("low", "average", "high", "unknown")),
    ),
    "weather",
    "Jena weather variable",
    Fraction(1, 600),
    captions=3,
)

COMPONENTS = (
    Component("synthetic_u", 128, ("variable 1",), _synthetic(""), "synthetic", "Synthetic variable"),
    Component(
        "synthetic_m",
        128,
        ("variable 1", "variable 2"),
        (
            *_synthetic("_0"),
            Attribute("ops_0", "variable_2_rule", ("reverse time", "negate", "shift forward", "shift backward")),
        ),
        "synthetic",
        "Synthetic variable",
    ),
    WEATHER,
    Component(
        "BlindWays",
        600,
        tuple(f"{joint}_{axis}" for joint in _JOINTS for axis in "xyz"),
        (
            Attribute("guide", "guide_method", ("cane", "guide dog")),
            Attribute("hand", "hand", ("left", "right", "unknown")),
        ),
        "pose",
        "BlindWays joint coordinate",
        Fraction(60),
    ),
    Component(
        "ETTm1",
        120,
        (),
        (Attribute("var_id", "variable", ("HUFL", "HULL", "MUFL", "MULL", "LUFL", "LULL", "OT")), *_SHAPE),
        "power",
        "ETTm1 variable",
        Fraction(1, 900),
    ),
    Component(
        "istanbul_traffic",
        144,
        (),
        (Attribute("var_id", "variable", ("TI", "TI_An", "TI_Av")), *_SHAPE),
        "traffic",
        "Istanbul traffic index",
        Fraction(1, 600),
    ),
)
