"""Read ``<name>.edf.seizures``, the WFDB annotation file in which CHB-MIT marks the seizures of one EDF file."""

from pathlib import Path

from timenet.errors import TimeNetConnectorError
from timenet.types import TimeInterval


SEIZURES_SUFFIX = ".seizures"

_ONSET_SYMBOL = "["
_END_SYMBOL = "]"


def read_seizure_intervals(path: Path) -> tuple[TimeInterval, ...]:
    """Read the seizures of one EDF file as intervals from the file start, in onset order."""
    import wfdb  # ruff: ignore[import-outside-top-level]

    try:
        annotation = wfdb.read_annotations(path)
    # wfdb has no single exception type for a damaged file, so catch broadly and re-raise.
    except Exception as exc:
        raise TimeNetConnectorError(f"{path}: wfdb cannot decode the file: {exc!r}") from exc

    if annotation.fs is None or annotation.fs <= 0:
        raise TimeNetConnectorError(f"{path}: states no sampling rate above 0: {annotation.fs!r}")
    sampling_rate_hz = annotation.fs

    # wfdb types both fields as optional. read_annotations fills them, empty for a file with no mark.
    symbols = list(annotation.symbol or ())
    samples = [] if annotation.sample is None else [int(sample) for sample in annotation.sample]
    if not symbols or symbols != [_ONSET_SYMBOL, _END_SYMBOL] * (len(symbols) // 2):
        raise TimeNetConnectorError(f"{path}: its marks are {symbols}, not '[' and ']' in turn")

    seizures: list[TimeInterval] = []
    last_end_sample = 0
    for onset_sample, end_sample in zip(samples[::2], samples[1::2], strict=True):
        if not last_end_sample <= onset_sample < end_sample:
            raise TimeNetConnectorError(
                f"{path}: a seizure from sample {onset_sample} to {end_sample} does not end after its onset, or "
                f"starts before sample {last_end_sample}, where the file starts or the seizure before it ends"
            )

        seizures.append(TimeInterval.seconds(onset_sample / sampling_rate_hz, end_sample / sampling_rate_hz))
        last_end_sample = end_sample

    return tuple(seizures)
