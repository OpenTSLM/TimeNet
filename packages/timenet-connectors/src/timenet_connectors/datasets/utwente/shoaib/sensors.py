"""The phones of the Shoaib dataset, where they were worn, and what they measured."""

from dataclasses import dataclass

from timenet.types import TimeSeriesSpec, ureg


DEVICE = "Samsung Galaxy S II (i9100) smartphone"


@dataclass(frozen=True)
class Position:
    """A place on the body where participants wore a phone."""

    header: str
    """The title of the columns of this phone in the first header line of a file."""
    placement: str


POSITIONS = (
    Position("Left_pocket", "left jeans pocket, phone in portrait orientation"),
    Position("Right_pocket", "right jeans pocket, phone in portrait orientation"),
    Position("Wrist", "right wrist, phone in portrait orientation"),
    Position("Upper_arm", "right upper arm, phone in portrait orientation"),
    Position("Belt", "belt clip towards the right leg, phone in landscape orientation"),
)
"""The positions in the order of their columns."""


@dataclass(frozen=True)
class Channel:
    """One axis of one sensor."""

    name: str
    header: str
    """The name of the column in the second header line of a file."""
    spec: TimeSeriesSpec
    description: str


@dataclass(frozen=True)
class _Sensor:
    name: str
    header: str
    spec: TimeSeriesSpec
    description: str
    """What a sensor measures, with a placeholder for the direction of the axis."""


_SENSORS = (
    _Sensor(
        name="accelerometer",
        header="A",
        spec=TimeSeriesSpec(
            spec_type="acceleration", name="Acceleration", unit_value=ureg.meter / ureg.second**2, dtype="float64"
        ),
        description="Acceleration of the phone, including gravity, along {axis}.",
    ),
    _Sensor(
        name="linear_acceleration",
        header="L",
        spec=TimeSeriesSpec(
            spec_type="linear_acceleration",
            name="Linear acceleration",
            unit_value=ureg.meter / ureg.second**2,
            dtype="float64",
        ),
        description="Acceleration of the phone without gravity, as the phone estimated it, along {axis}.",
    ),
    _Sensor(
        name="gyroscope",
        header="G",
        spec=TimeSeriesSpec(
            spec_type="angular_velocity",
            name="Angular velocity",
            unit_value=ureg.radian / ureg.second,
            dtype="float64",
        ),
        description="Rotation rate of the phone around {axis}.",
    ),
    _Sensor(
        name="magnetometer",
        header="M",
        spec=TimeSeriesSpec(
            spec_type="magnetic_field", name="Magnetic field", unit_value=ureg.microtesla, dtype="float64"
        ),
        description="Magnetic field at the phone along {axis}.",
    ),
)

_AXES = {
    "x": "its x axis, which points to the right of the screen",
    "y": "its y axis, which points to the top of the screen",
    "z": "its z axis, which points out of the screen",
}
"""The axes of an Android phone in portrait orientation. They stay fixed to the phone when it turns."""

CHANNELS = tuple(
    Channel(
        name=f"{sensor.name}_{axis}",
        header=f"{sensor.header}{axis}",
        spec=sensor.spec,
        description=sensor.description.format(axis=direction),
    )
    for sensor in _SENSORS
    for axis, direction in _AXES.items()
)
"""The channels of each phone in the order of their columns."""
