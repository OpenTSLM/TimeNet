"""The 12 channels of a MotionSense recording.

An iPhone recorded them with Apple's Core Motion framework, which computes them from its accelerometer and
gyroscope (https://developer.apple.com/documentation/coremotion/cmdevicemotion). The units and the axes come from
the documentation of Core Motion.
"""

from collections.abc import Iterator
from dataclasses import dataclass

from timenet.types import TimeSeriesSpec, ureg


ATTITUDE = TimeSeriesSpec(spec_type="attitude", name="Attitude", unit_value=ureg.radian, dtype="float64")
GRAVITY = TimeSeriesSpec(spec_type="gravity", name="Gravity", unit_value=ureg.standard_gravity, dtype="float64")
ANGULAR_VELOCITY = TimeSeriesSpec(
    spec_type="angular_velocity", name="Angular velocity", unit_value=ureg.radian / ureg.second, dtype="float64"
)
LINEAR_ACCELERATION = TimeSeriesSpec(
    spec_type="linear_acceleration",
    name="Acceleration without gravity",
    unit_value=ureg.standard_gravity,
    dtype="float64",
)

_DIRECTION_OF_AXIS = {
    "x": "to the right edge of the screen",
    "y": "to the top edge of the screen",
    "z": "out of the screen",
}


@dataclass(frozen=True)
class Channel:
    """One column of the source files."""

    column: str
    """The column name, such as ``rotationRate.x``."""
    name: str
    """The name of the Signal, such as ``gyroscope_x``."""
    spec: TimeSeriesSpec
    description: str


def _create_axis_channels(sensor: str, name: str, spec: TimeSeriesSpec, quantity: str, note: str) -> Iterator[Channel]:
    """Create the x, y and z channels of a sensor.

    Yields:
        One channel for each axis of the phone.
    """
    for axis, direction in _DIRECTION_OF_AXIS.items():
        yield Channel(
            column=f"{sensor}.{axis}",
            name=f"{name}_{axis}",
            spec=spec,
            description=f"{quantity} the {axis} axis of the phone, which points {direction}. {note}",
        )


CHANNELS = (
    Channel(
        "attitude.roll", "attitude_roll", ATTITUDE, "Roll of the phone: its rotation around its long axis (the y axis)"
    ),
    Channel(
        "attitude.pitch",
        "attitude_pitch",
        ATTITUDE,
        "Pitch of the phone: its rotation around its short axis (the x axis). 0 means that the long axis is horizontal",
    ),
    Channel(
        "attitude.yaw",
        "attitude_yaw",
        ATTITUDE,
        "Yaw of the phone: its rotation around the vertical. The study does not say which direction is 0",
    ),
    *_create_axis_channels(
        "gravity",
        "gravity",
        GRAVITY,
        "Part of gravity along",
        "Gravity points down, so the value is 1 g when this axis points to the ground",
    ),
    *_create_axis_channels(
        "rotationRate",
        "gyroscope",
        ANGULAR_VELOCITY,
        "Angular velocity around",
        "Positive values follow the right-hand rule. The bias of the gyroscope is removed",
    ),
    *_create_axis_channels(
        "userAcceleration",
        "linear_acceleration",
        LINEAR_ACCELERATION,
        "Acceleration without gravity along",
        "The sign is opposite to the motion: a phone that speeds up along this axis has a negative value",
    ),
)
"""The channels in the order of the columns."""
