"""Which EDF channels of CHB-MIT become signals, and what each one measures.

The montage changes between files, so the connector reads the channels of each file from its own
header and maps each label here. The placeholders ``-`` and ``.`` become no signal. When a file
writes ``T8-P8`` twice, both become signals: the first keeps the label, and the second is named
``T8-P8 (2)``. ``README.md`` says why. A label this module does not know stops the build.
"""

from collections import Counter
import re

from timenet.errors import TimeNetConnectorError
from timenet.types import TimeSeriesSpec, ureg
from timenet_connectors.bases.edf.timeseries import EdfChannel


# Labels that name no electrode, written where the recording software leaves a channel empty.
_PLACEHOLDER_LABELS = frozenset({"-", "."})

# The unit every channel of the release states.
_UNIT = "uV"

_EEG = TimeSeriesSpec(spec_type="eeg", name="Scalp EEG", unit_value=ureg.microvolt)
_ECG = TimeSeriesSpec(spec_type="ecg", name="ECG", unit_value=ureg.microvolt)
_EOG = TimeSeriesSpec(spec_type="eog", name="EOG", unit_value=ureg.microvolt)
_VNS = TimeSeriesSpec(spec_type="vns", name="Vagus nerve stimulator channel", unit_value=ureg.microvolt)
# For ``EKG1-CHIN`` and ``LUE-RAE``, which the release does not document. Each pairs two electrodes
# on the body, so it is a biopotential, and no more can be said about it.
_OTHER = TimeSeriesSpec(spec_type="biopotential", name="Other biopotential", unit_value=ureg.microvolt)

# Every non-EEG label the release writes.
_NON_EEG_SPECS = {
    "ECG": _ECG,
    "EKG1-EKG2": _ECG,
    "LOC-ROC": _EOG,  # left outer canthus to right outer canthus
    "VNS": _VNS,
    "EKG1-CHIN": _OTHER,
    "LUE-RAE": _OTHER,
}

# The scalp electrodes the release records. chb12 writes ``01`` in place of ``O1`` in some
# files. The connector keeps the label as the release writes it, so ``01`` is listed here too.
_ELECTRODES = frozenset(
    {
        "FP1", "FP2", "F3", "F4", "F7", "F8", "FZ",
        "FC1", "FC2", "FC5", "FC6", "FT9", "FT10",
        "C2", "C3", "C4", "C6", "CZ", "T7", "T8",
        "CP1", "CP2", "CP4", "CP5", "CP6",
        "P3", "P4", "P7", "P8", "PZ",
        "O1", "O2", "OZ", "01",
    }
)  # fmt: skip

# An EEG label is an electrode, alone or against a second electrode or a named reference:
# FP1-F7, F7-CS2, FC1-Ref, CZ, or 01 (chb12's O1).
_EEG_LABEL = re.compile(r"(?P<first>[A-Z0-9]+)(?:-(?P<second>[A-Z0-9]+|Ref))?")
_REFERENCES = frozenset({"Ref", "CS2"})


def select_channels(labels: tuple[str, ...], units: tuple[str, ...], file_name: str) -> tuple[EdfChannel, ...]:
    """Give the channels of one file that become signals, in header order.

    Args:
        labels: The signal labels of the EDF header.
        units: The physical unit of each signal, from the same header.
        file_name: The file, for the error messages.

    Returns:
        One channel for each label that names a measurement. The second occurrence of a label is
        named ``<label> (2)``, the third ``<label> (3)``.

    Raises:
        TimeNetConnectorError: If a label names no known channel, or a channel states another unit.
    """
    selected: list[EdfChannel] = []
    occurrences: Counter[str] = Counter()
    for index, (label, unit) in enumerate(zip(labels, units, strict=True)):
        if label in _PLACEHOLDER_LABELS:
            continue

        if unit != _UNIT:
            raise TimeNetConnectorError(f"{file_name}: channel {label!r} states the unit {unit!r}, not {_UNIT!r}")

        occurrences[label] += 1
        count = occurrences[label]
        signal_name = label if count == 1 else f"{label} ({count})"
        selected.append(
            EdfChannel(index=index, label=label, signal_name=signal_name, spec=_spec_for_label(label, file_name))
        )
    return tuple(selected)


def _spec_for_label(label: str, file_name: str) -> TimeSeriesSpec:
    """Give the spec of one channel label.

    Args:
        label: The label as the EDF header writes it.
        file_name: The file, for the error message.

    Returns:
        The spec of what the channel measures.

    Raises:
        TimeNetConnectorError: If the label is neither a known non-EEG channel nor an EEG derivation of
            known electrodes.
    """
    if label in _NON_EEG_SPECS:
        return _NON_EEG_SPECS[label]

    match = _EEG_LABEL.fullmatch(label)
    if match is not None and match["first"] in _ELECTRODES:
        second = match["second"]
        if second is None or second in _ELECTRODES or second in _REFERENCES:
            return _EEG

    raise TimeNetConnectorError(f"{file_name}: the channel label {label!r} names no channel this release records")
