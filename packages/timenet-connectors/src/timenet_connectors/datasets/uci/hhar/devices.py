"""The twelve devices of the HHAR study, and the devices whose readings arrived late."""

from dataclasses import dataclass
from enum import StrEnum


class Sensor(StrEnum):
    """A motion sensor of a device."""

    ACCELEROMETER = "accelerometer"
    GYROSCOPE = "gyroscope"


PHONE_PLACEMENT = "waist, in a tight pouch"
"""The paper: "All eight smartphones were kept in a tight pouch and carried by the users around their waist"."""
WATCH_PLACEMENT = "arm, worn as a watch"
"""The paper: "two smart watches were worn on each arm". It does not say which watch was on which arm."""


@dataclass(frozen=True)
class Device:
    """One phone or watch."""

    name: str
    """The name in the ``Device`` column, such as ``nexus4_1``."""
    product: str
    placement: str

    @property
    def model(self) -> str:
        """The name in the ``Model`` column, such as ``nexus4``."""
        return self.name.rpartition("_")[0]

    @property
    def sensors(self) -> tuple[Sensor, ...]:
        """The sensors with readings in the release. The Samsung Galaxy S+ has no gyroscope readings."""
        return (Sensor.ACCELEROMETER,) if self.model == "samsungold" else tuple(Sensor)

    @property
    def has_adjusted_clock(self) -> bool:
        """Whether the clock of the readings is set forward and back during a session.

        In the release, 960 of the 972 places where the creation time runs backwards are on the Nexus phones.
        """
        return self.model == "nexus4"


_PHONE_PRODUCTS = {
    "nexus4": "LG Nexus 4",
    "s3": "Samsung Galaxy S3",
    "s3mini": "Samsung Galaxy S3 mini",
    "samsungold": "Samsung Galaxy S+",
}
_WATCH_PRODUCTS = {"gear": "Samsung Galaxy Gear", "lgwatch": "LG G Watch"}

DEVICES = tuple(
    Device(name=f"{model}_{unit}", product=product, placement=placement)
    for products, placement in ((_PHONE_PRODUCTS, PHONE_PLACEMENT), (_WATCH_PRODUCTS, WATCH_PLACEMENT))
    for model, product in products.items()
    for unit in (1, 2)
)


class Delivery(StrEnum):
    """How the readings of a device reached the application that stamped the arrival time and the label."""

    PROMPT = "prompt"
    """Within a fraction of a second."""
    LATE = "late"
    """With a constant delay of several seconds."""
    IN_BATCHES = "in batches"
    """Stored on the watch and sent up to several minutes later."""


_LATE_DEVICES = {
    # Its movement follows that of the phones 12 seconds later, during the whole session.
    ("h", "gear_1"): Delivery.LATE,
    # One watch, or both, of each participant sent its readings in batches. For three of these devices, the
    # release has a single reading and its delay cannot be measured.
    ("a", "lgwatch_2"): Delivery.IN_BATCHES,
    ("b", "lgwatch_2"): Delivery.IN_BATCHES,
    ("c", "lgwatch_2"): Delivery.IN_BATCHES,
    ("d", "lgwatch_2"): Delivery.IN_BATCHES,
    ("e", "lgwatch_2"): Delivery.IN_BATCHES,
    ("f", "lgwatch_2"): Delivery.IN_BATCHES,
    ("g", "lgwatch_1"): Delivery.IN_BATCHES,
    ("g", "lgwatch_2"): Delivery.IN_BATCHES,
    ("h", "lgwatch_1"): Delivery.IN_BATCHES,
    ("h", "lgwatch_2"): Delivery.IN_BATCHES,
    ("i", "lgwatch_1"): Delivery.IN_BATCHES,
    ("i", "lgwatch_2"): Delivery.IN_BATCHES,
}


def get_delivery(participant: str, device: Device) -> Delivery:
    """Return how the readings of a device arrived during the session of a participant."""
    return _LATE_DEVICES.get((participant, device.name), Delivery.PROMPT)
