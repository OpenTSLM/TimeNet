import pytest

from timenet_connectors.datasets.physionet.chbmit.channels import select_channels


def test_placeholders_become_no_channel_and_a_repeated_label_is_numbered():
    labels = ("FP1-F7", "-", "T8-P8", ".", "T8-P8")
    channels = select_channels(labels, ("uV",) * len(labels), "chb90_01.edf")
    assert [(channel.index, channel.signal_name) for channel in channels] == [
        (0, "FP1-F7"),
        (2, "T8-P8"),
        (4, "T8-P8 (2)"),
    ]


@pytest.mark.parametrize(
    ("label", "spec_type"),
    [
        ("FT9-FT10", "eeg"),
        ("FC1-Ref", "eeg"),
        ("F7-CS2", "eeg"),
        ("01", "eeg"),
        ("ECG", "ecg"),
    ],
)
def test_each_label_form_of_the_release_maps_to_a_spec(label, spec_type):
    (channel,) = select_channels((label,), ("uV",), "chb90_01.edf")
    assert channel.spec.spec_type == spec_type
