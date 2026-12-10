"""Give each test an empty TimeNet store, registry and cache."""

import os
from pathlib import Path

import pytest

from timenet.client import default_local_registry
from timenet.config import TimeNetSettings


_PROMPT_FIXTURE_REGISTRY = pytest.StashKey[Path | None]()
"""The local registry to refresh the prompt fixtures from, or ``None`` without ``--refresh-prompt-fixture``."""


def pytest_addoption(parser: pytest.Parser) -> None:
    """Add ``--refresh-prompt-fixture``, which copies the listed tasks of a connector's build into its fixture."""
    parser.addoption(
        "--refresh-prompt-fixture",
        action="store_true",
        default=False,
        help="Copy the listed tasks of each connector from its build in the local registry into its prompt fixture "
        "before the prompt snapshots are checked. Use it with --snapshot-update.",
    )


def pytest_configure(config: pytest.Config) -> None:
    """Remember the local registry before ``_timenet_state`` points each test at an empty one."""
    refresh = config.getoption("--refresh-prompt-fixture")
    config.stash[_PROMPT_FIXTURE_REGISTRY] = default_local_registry().root if refresh else None


@pytest.fixture
def prompt_fixture_registry(request: pytest.FixtureRequest) -> Path | None:
    """The local registry to refresh the prompt fixtures from, as ``--refresh-prompt-fixture`` asks, else ``None``."""
    return request.config.stash[_PROMPT_FIXTURE_REGISTRY]


@pytest.fixture(autouse=True)
def _timenet_state(tmp_path_factory, monkeypatch):
    """Set up an empty store, registry and cache for each test.

    Clear existing ``TIMENET_*`` variables and ignore the ``.env`` file.
    """
    for name in [name for name in os.environ if name.startswith("TIMENET_")]:
        monkeypatch.delenv(name)
    monkeypatch.setitem(TimeNetSettings.model_config, "env_file", None)
    root = tmp_path_factory.mktemp("timenet-state")
    monkeypatch.setenv("TIMENET_LOCAL_REGISTRY", str(root / "store"))
    monkeypatch.setenv("TIMENET_REMOTE_REGISTRY", str(root / "remote"))
    monkeypatch.setenv("TIMENET_CACHE", str(root / "cache"))
