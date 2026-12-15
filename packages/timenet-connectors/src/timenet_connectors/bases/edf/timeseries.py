"""Turn the signals of one recording into :class:`~timenet.dataset.Signal`.

The caller passes the signal-to-spec table, thus this module holds nothing of this dataset.
It reads no sample: each Signal loads its values with :func:`reader.build_signal_loader` when
the writer reads it. Every other attribute comes from the header.
"""

from collections.abc import Mapping
from fractions import Fraction

from timenet.dataset import RegularAxis, Signal
from timenet.errors import TimeFFormatError
from timenet.types import TimeSeriesSpec
from timenet_connectors.bases.edf import reader


def build(
    file: reader.EdfFile,
    specs: Mapping[str, TimeSeriesSpec],
) -> tuple[Signal, ...]:
    """Give one time series for each signal that the header of a recording names.

    Args:
        file: Its open PSG file, from :func:`reader.open_edf`.
        specs: The table of the release, from a signal name to its spec.

    Returns:
        One time series for each signal, in the order of the header.

    Raises:
        TimeFFormatError: If the header names a signal that the spec table does not hold.
    """
    header = file.header
    series = []
    for index, signal in enumerate(header.signals):
        spec = specs.get(signal)
        if spec is None:
            raise TimeFFormatError(f"{file.path}: the header names a signal this release does not record: {signal!r}")

        samples_per_record = header.samples_per_record[index]
        series.append(
            Signal.from_loader(
                spec=spec,
                name=signal,
                # From the header of this file, thus the signals at 1 Hz and the one
                # recording that writes records of 60 s need no special case.
                time_axis=RegularAxis.from_rate_hz(Fraction(samples_per_record) / header.record_duration),
                loader=reader.build_signal_loader(file, index),
                n_values=header.num_records * samples_per_record,
            )
        )
    return tuple(series)
