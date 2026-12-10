"""A pytest plugin for the prompt snapshots of connectors.

It adds the flag ``--refresh-prompt-fixture`` and the fixture ``check_prompt_snapshots``. pytest loads it through
the ``pytest11`` entry point of ``timenet-connectors``, so a connector package outside this repository gets it too.
"""

from collections.abc import Callable, Sequence
from pathlib import Path
from typing import TYPE_CHECKING

import pytest

from timenet.client import default_local_registry
from timenet_connectors.prompt_snapshots import REFRESH_FLAG, assert_connector_prompt_snapshots


if TYPE_CHECKING:
    from syrupy.assertion import SnapshotAssertion


_PROMPT_FIXTURE_REGISTRY = pytest.StashKey[Path | None]()
"""The local registry to refresh the prompt fixtures from, or ``None`` without ``--refresh-prompt-fixture``."""


def pytest_addoption(parser: pytest.Parser) -> None:
    """Add ``--refresh-prompt-fixture``, which freezes the listed tasks of a connector's build into its fixture."""
    parser.addoption(
        REFRESH_FLAG,
        action="store_true",
        default=False,
        help="Freeze the listed tasks of each connector from its build in the local registry into its prompt "
        "fixture before the prompt snapshots are checked. Use it with --snapshot-update.",
    )


def pytest_configure(config: pytest.Config) -> None:
    """Remember the local registry when the run starts, before a fixture can point the tests at another one."""
    config.stash[_PROMPT_FIXTURE_REGISTRY] = default_local_registry().root if config.getoption(REFRESH_FLAG) else None


@pytest.fixture
def prompt_fixture_registry(request: pytest.FixtureRequest) -> Path | None:
    """The local registry to refresh the prompt fixtures from, as ``--refresh-prompt-fixture`` asks, else ``None``."""
    return request.config.stash[_PROMPT_FIXTURE_REGISTRY]


@pytest.fixture
def check_prompt_snapshots(
    request: pytest.FixtureRequest, snapshot: "SnapshotAssertion", prompt_fixture_registry: Path | None
) -> Callable[[Sequence[int]], None]:
    """Give a test a function that checks the prompt fixture and the prompt snapshots of the listed task IDs.

    Returns:
        A function of the task IDs. It checks the connector whose ``tests/`` folder holds the test file, as
        :func:`~timenet_connectors.prompt_snapshots.assert_connector_prompt_snapshots` does.
    """
    connector_dir = request.path.parents[1]

    def check(task_ids: Sequence[int]) -> None:
        assert_connector_prompt_snapshots(connector_dir, task_ids, snapshot, refresh_from=prompt_fixture_registry)

    return check
