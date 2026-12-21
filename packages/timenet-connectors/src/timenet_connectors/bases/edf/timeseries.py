"""Turn the signals of one recording into :class:`~timenet.dataset.Signal`.

The caller passes the signal-to-spec table, or the channels it picked, thus this module holds
nothing of the dataset. It reads no sample: each Signal loads its values with
:func:`reader.build_signal_loader` when the writer reads it. Every other attribute comes from the
header.
"""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from fractions import Fraction

from timenet.dataset import RegularAxis, Signal
from timenet.errors import TimeFFormatError, TimeFValidationError
from timenet.types import TimeSeriesSpec
from timenet_connectors.bases.edf import reader


@dataclass(frozen=True)
class EdfChannel:
    """One signal of an EDF header that becomes a time series.

    ``index`` is its position among the signals of the header, counted from 0 and without EDF+
    annotation signals, and ``label`` the label written there.
    ``signal_name`` is the name of the Signal built from it. The caller derives it from the label
    and gives a label that a header writes more than once a distinct name for each occurrence, so a
    selection by name finds one Signal.
    """

    index: int
    label: str
    signal_name: str
    spec: TimeSeriesSpec


def build(file: reader.EdfFile, specs: Mapping[str, TimeSeriesSpec]) -> tuple[Signal, ...]:
    """Give one time series for each signal of the header, named after its label.

    Args:
        file: Its open PSG file, from :func:`reader.open_edf`.
        specs: The table of the release, from a signal label to its spec.

    Returns:
        One time series for each signal, in the order of the header.

    Raises:
        TimeFFormatError: If the header names a signal that the spec table does not hold.
    """
    channels = []
    for index, label in enumerate(file.header.signals):
        spec = specs.get(label)
        if spec is None:
            raise TimeFFormatError(f"{file.path}: the header names a signal this release does not record: {label!r}")
        channels.append(EdfChannel(index=index, label=label, signal_name=label, spec=spec))
    return build_channels(file, channels)


def build_channels(file: reader.EdfFile, channels: Sequence[EdfChannel], *, offset_us: int = 0) -> tuple[Signal, ...]:
    """Give one time series for each channel, for a release that does not turn every signal into one.

    A release can write channels that hold no measurement, or write one label twice. The caller
    then picks the channels and names them.

    Args:
        file: Its open PSG file, from :func:`reader.open_edf`.
        channels: The channels to build.
        offset_us: Where the file starts on the record's timeline, for a record whose origin
            it shares with other files.

    Returns:
        One time series for each channel, in the order of ``channels``. The metadata of each holds
        its header label (``edf_label``) and ``index`` (``edf_signal_index``).

    Raises:
        TimeFValidationError: If the header holds another label at the position of a channel, or
            no signal at all.
    """
    header = file.header
    series = []
    for channel in channels:
        index = channel.index
        if not 0 <= index < len(header.signals) or header.signals[index] != channel.label:
            raise TimeFValidationError(
                f"{file.path}: holds no signal {channel.label!r} at position {index} of its header"
            )

        samples_per_record = header.samples_per_record[index]
        series.append(
            Signal.from_loader(
                spec=channel.spec,
                name=channel.signal_name,
                # From the header of this file, thus the signals at 1 Hz and the one
                # recording that writes records of 60 s need no special case.
                time_axis=RegularAxis.from_rate_hz(
                    Fraction(samples_per_record) / header.record_duration, offset_us=offset_us
                ),
                loader=reader.build_signal_loader(file, index),
                n_values=header.num_records * samples_per_record,
                # TimeF stores signals by name, so keep where each came from in the header.
                metadata={"edf_label": channel.label, "edf_signal_index": index},
            )
        )
    return tuple(series)
