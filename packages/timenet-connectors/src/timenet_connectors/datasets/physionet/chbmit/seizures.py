"""Read ``<name>.edf.seizures``, the WFDB annotation file in which CHB-MIT marks the seizures of one EDF file."""

from pathlib import Path

from timenet.errors import TimeNetConnectorError
from timenet.types import TimeInterval


SEIZURES_SUFFIX = ".seizures"

_ONSET_SYMBOL = "["
_END_SYMBOL = "]"


def read_seizure_intervals(path: Path) -> tuple[TimeInterval, ...]:
    """Read the seizures of one EDF file as intervals from the file start, in onset order.

    Args:
        path: The ``.seizures`` file.

    Returns:
        One interval for each seizure. None of them overlap.

    Raises:
        TimeNetConnectorError: If ``wfdb`` cannot decode the file, it states no sampling rate, or its marks are not
            pairs of an onset and a later end at whole seconds, in order.
    """
    # timenet/chbmit-seizure-detection imports this package for SEIZURE_KEY and builds without wfdb.
    import wfdb  # ruff: ignore[import-outside-top-level]

    try:
        annotation = wfdb.read_annotations(path)
    # wfdb has no single exception type for a damaged file, so catch broadly and re-raise.
    except Exception as exc:
        raise TimeNetConnectorError(f"{path}: wfdb cannot decode the file: {exc!r}") from exc

    # The marks are sample numbers at the rate the file states, so a file without one cannot be read.
    if annotation.fs is None or annotation.fs <= 0:
        raise TimeNetConnectorError(f"{path}: states no sampling rate above 0: {annotation.fs!r}")
    sampling_rate_hz = annotation.fs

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
        onset_s, end_s = int(onset_sample // sampling_rate_hz), int(end_sample // sampling_rate_hz)
        if not last_end_s <= onset_s < end_s:
            raise TimeNetConnectorError(
                f"{path}: a seizure from {onset_s} s to {end_s} s does not end after its onset, or starts before "
                f"{last_end_s} s, where the file starts or the seizure before it ends"
            )

        seizures.append(TimeInterval.seconds(onset_s, end_s))
        last_end_s = end_s

    return tuple(seizures)
