from _prompt_capture import Capture, make_capture
import pytest


@pytest.fixture
def capture() -> Capture:
    """A CAPTURE-24-like task in a dataset, with helpers to change it and to build Signals and label sets."""
    return make_capture()
