"""Read ``<name>.edf.seizures``, the WFDB annotation file in which CHB-MIT marks the seizures of one EDF file.

An EDF file with a seizure has one beside it. It holds a ``[`` at each onset and a ``]`` at each
end, and states its times as sample numbers at 256 Hz, the sampling rate of the EDF files. Every
mark of the release is at a whole second. ``wfdb`` decodes the file.
"""

from pathlib import Path

from timenet.errors import TimeNetConnectorError
from timenet.types import US_PER_S, TimeInterval


SEIZURES_SUFFIX = ".seizures"

_ONSET_SYMBOL = "["
_END_SYMBOL = "]"


def read_seizure_intervals(path: Path, sampling_rate_hz: int, duration_us: int) -> tuple[TimeInterval, ...]:
    """Read the seizures of one EDF file as intervals from the file start, in onset order.

    Args:
        path: The ``.seizures`` file.
        sampling_rate_hz: The sampling rate that the header of the EDF file states.
        duration_us: The length of the EDF file.

    Returns:
        One interval for each seizure. None of them overlap.

    Raises:
        TimeNetConnectorError: If ``wfdb`` cannot decode the file, it states another rate than the EDF file, or its
            marks are not pairs of an onset and a later end at whole seconds inside the file.
    """
    # timenet/chbmit-seizure-detection imports this package for SEIZURE_KEY and builds without wfdb.
    import wfdb  # ruff: ignore[import-outside-top-level]

    try:
        annotation = wfdb.read_annotations(path)
    # wfdb has no single exception type for a damaged file, so catch broadly and re-raise.
    except Exception as exc:
        raise TimeNetConnectorError(f"{path}: wfdb cannot decode the file: {exc!r}") from exc

    # Every file of the release states its rate, so a file without one is not from it.
    if annotation.fs != sampling_rate_hz:
        stated_rate = "no rate" if annotation.fs is None else f"the rate {annotation.fs:g} Hz"
        raise TimeNetConnectorError(f"{path}: states {stated_rate}, and its EDF file is at {sampling_rate_hz} Hz")

    # wfdb types both fields as optional. read_annotations fills them, empty for a file with no mark.
    symbols = list(annotation.symbol or ())
    samples = [] if annotation.sample is None else [int(sample) for sample in annotation.sample]
    if not symbols or symbols != [_ONSET_SYMBOL, _END_SYMBOL] * (len(symbols) // 2):
        raise TimeNetConnectorError(f"{path}: its marks are {symbols}, not '[' and ']' in turn")

    if any(sample % sampling_rate_hz for sample in samples):
        raise TimeNetConnectorError(f"{path}: a mark is not at a whole second: the samples {samples}")

    seizures: list[TimeInterval] = []
    last_end_s = 0
    for onset_sample, end_sample in zip(samples[::2], samples[1::2], strict=True):
        onset_s, end_s = onset_sample // sampling_rate_hz, end_sample // sampling_rate_hz
        if not last_end_s <= onset_s < end_s:
            raise TimeNetConnectorError(
                f"{path}: a seizure from {onset_s} s to {end_s} s does not end after its onset, or starts before "
                f"{last_end_s} s, where the file starts or the seizure before it ends"
            )

        seizures.append(TimeInterval.seconds(onset_s, end_s))
        last_end_s = end_s

    if last_end_s * US_PER_S > duration_us:
        raise TimeNetConnectorError(
            f"{path}: ends a seizure at {last_end_s} s, after the EDF file ends at {duration_us / US_PER_S} s"
        )

    return tuple(seizures)
