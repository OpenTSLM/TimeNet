"""Give each test an empty TimeNet store, registry and cache."""

import os

import pytest

from timenet.config import TimeNetSettings


def pytest_addoption(parser: pytest.Parser) -> None:
    """Add ``--update-prompt-snapshots``, which rewrites prompt snapshots instead of comparing them."""
    parser.addoption(
        "--update-prompt-snapshots",
        action="store_true",
        default=False,
        help="Rewrite the prompt snapshots (prompt.md and SVG plots) instead of comparing them.",
    )


@pytest.fixture
def update_prompt_snapshots(request: pytest.FixtureRequest) -> bool:
    """Whether the run rewrites prompt snapshots, as ``--update-prompt-snapshots`` asks."""
    return bool(request.config.getoption("--update-prompt-snapshots"))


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
