"""Check connector prompts and source records with independent fixtures and shared pytest flags."""

from collections.abc import Callable, Mapping, Sequence
from pathlib import Path

import pytest

from timenet.client import default_local_registry
from timenet_connectors.prompt_snapshots import (
    REFRESH_FLAG,
    PromptSnapshot,
    assert_connector_prompt_snapshots,
    assert_connector_record_snapshots,
)


pytest_plugins = ["timenet.testing.pytest_plugin"]

_PROMPT_FIXTURE_REGISTRY = pytest.StashKey[Path | None]()
"""The local registry to refresh the fixtures from, or ``None`` without ``--refresh-prompt-fixture``."""


def pytest_addoption(parser: pytest.Parser) -> None:
    """Add ``--refresh-prompt-fixture``, which freezes the listed tasks or records of a connector's build into its fixture."""
    parser.addoption(
        REFRESH_FLAG,
        action="store_true",
        default=False,
        help="Refresh selected tasks and records from local releases and render their snapshots.",
    )


def pytest_configure(config: pytest.Config) -> None:
    """Remember the local registry when the run starts, before a fixture can point the tests at another one."""
    config.stash[_PROMPT_FIXTURE_REGISTRY] = default_local_registry().root if config.getoption(REFRESH_FLAG) else None


@pytest.fixture
def check_prompt_snapshots(
    request: pytest.FixtureRequest, update_prompt_snapshots: bool
) -> Callable[[Mapping[int, str] | Sequence[PromptSnapshot]], None]:
    """Provide a checker for task descriptions keyed by task ID or a list of prompt snapshots."""

    def check(prompt_snapshots: Mapping[int, str] | Sequence[PromptSnapshot]) -> None:
        assert_connector_prompt_snapshots(
            request.path.parent.parent,
            prompt_snapshots,
            update=update_prompt_snapshots,
            refresh_from=request.config.stash[_PROMPT_FIXTURE_REGISTRY],
        )

    return check


@pytest.fixture
def check_record_snapshots(
    request: pytest.FixtureRequest, update_prompt_snapshots: bool
) -> Callable[[Mapping[int, str]], None]:
    """Provide a checker for source record descriptions keyed by record ID."""

    def check(record_snapshots: Mapping[int, str]) -> None:
        assert_connector_record_snapshots(
            request.path.parent.parent,
            record_snapshots,
            update=update_prompt_snapshots,
            refresh_from=request.config.stash[_PROMPT_FIXTURE_REGISTRY],
        )

    return check
