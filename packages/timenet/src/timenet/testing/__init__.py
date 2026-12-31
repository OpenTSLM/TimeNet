"""Deterministic builders, fakes, and assertions shared across TimeNet tests.

This subpackage ships as real code under ``src`` (not test-directory helpers), so tests in both
workspace packages can import them under pytest's ``importlib`` mode.
"""

from timenet.testing.backends import install_backends
from timenet.testing.builders import (
    CountingLoader,
    assert_datasets_equal,
    make_dataset,
    sine_loader,
)
from timenet.testing.prompt_snapshots import (
    SNAPSHOT_RENDERERS,
    assert_prompt_snapshot,
    assert_record_snapshot,
    write_prompt_snapshot,
    write_record_snapshot,
)


__all__ = [
    "SNAPSHOT_RENDERERS",
    "CountingLoader",
    "assert_datasets_equal",
    "assert_prompt_snapshot",
    "assert_record_snapshot",
    "install_backends",
    "make_dataset",
    "sine_loader",
    "write_prompt_snapshot",
    "write_record_snapshot",
]
