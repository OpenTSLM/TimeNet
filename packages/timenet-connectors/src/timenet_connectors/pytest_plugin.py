"""A pytest plugin for the prompt snapshots of connectors.

It adds the flag ``--refresh-prompt-fixture`` and the fixture ``check_prompt_snapshots``, and it loads
:mod:`timenet.testing.pytest_plugin` for ``--update-prompt-snapshots``. pytest loads it through the ``pytest11``
entry point of ``timenet-connectors``, so a connector package outside the TimeNet repository gets it too.
"""

from collections.abc import Mapping
from pathlib import Path
from typing import Protocol

import pytest

from timenet.client import default_local_registry
from timenet.prompts import PromptRenderer
from timenet_connectors.prompt_snapshots import REFRESH_FLAG, assert_connector_prompt_snapshots


pytest_plugins = ["timenet.testing.pytest_plugin"]

_PROMPT_FIXTURE_REGISTRY = pytest.StashKey[Path | None]()
"""The local registry to refresh the prompt fixtures from, or ``None`` without ``--refresh-prompt-fixture``."""


class PromptSnapshotCheck(Protocol):
    """The function that the ``check_prompt_snapshots`` fixture gives a test."""

    def __call__(
        self, descriptions: Mapping[int, str], *, renderers: Mapping[str, PromptRenderer] | None = None
    ) -> None:
        """Check the prompt fixture and the prompt snapshots of the listed tasks.

        Args:
            descriptions: What each listed task shows, by the task's ID in the connector's release.
            renderers: Extra renderers, such as one that the connector ships, by the name of their snapshot folder.
        """


def pytest_addoption(parser: pytest.Parser) -> None:
    """Add ``--refresh-prompt-fixture``, which freezes the listed tasks of a connector's build into its fixture."""
    parser.addoption(
        REFRESH_FLAG,
        action="store_true",
        default=False,
        help="Freeze the listed tasks of each connector from its build in the local registry into its prompt "
        "fixture, and render its prompt snapshots from it.",
    )


def pytest_configure(config: pytest.Config) -> None:
    """Remember the local registry when the run starts, before a fixture can point the tests at another one."""
    config.stash[_PROMPT_FIXTURE_REGISTRY] = default_local_registry().root if config.getoption(REFRESH_FLAG) else None


@pytest.fixture
def check_prompt_snapshots(request: pytest.FixtureRequest, update_prompt_snapshots: bool) -> PromptSnapshotCheck:
    """Give a test a function that checks the prompt fixture and the prompt snapshots of the listed tasks.

    Returns:
        A function of the description of each listed task, by the task's ID in the connector's release, and of
        optional extra renderers. It checks the connector whose ``tests/`` folder holds the test file, as
        :func:`~timenet_connectors.prompt_snapshots.assert_connector_prompt_snapshots` does, with the flags of
        the run.
    """
    connector_dir = request.path.parent.parent
    registry = request.config.stash[_PROMPT_FIXTURE_REGISTRY]

    def check(descriptions: Mapping[int, str], *, renderers: Mapping[str, PromptRenderer] | None = None) -> None:
        assert_connector_prompt_snapshots(
            connector_dir, descriptions, update=update_prompt_snapshots, refresh_from=registry, renderers=renderers
        )

    return check
