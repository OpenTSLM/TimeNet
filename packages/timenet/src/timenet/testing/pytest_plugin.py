"""A pytest plugin with the flag ``--update-prompt-snapshots`` and the fixture ``update_prompt_snapshots``.

Load it in a ``conftest.py`` with ``pytest_plugins = ["timenet.testing.pytest_plugin"]`` to update the prompt
snapshots that :func:`~timenet.testing.assert_prompt_snapshot` checks. The plugin of ``timenet-connectors`` loads it
too.
"""

import pytest

from timenet.testing.prompt_snapshots import UPDATE_FLAG


def pytest_addoption(parser: pytest.Parser) -> None:
    """Add ``--update-prompt-snapshots``, which rewrites prompt snapshots instead of comparing them."""
    parser.addoption(
        UPDATE_FLAG,
        action="store_true",
        default=False,
        help="Rewrite the prompt snapshots (prompt.md and SVG plots) instead of comparing them.",
    )


@pytest.fixture
def update_prompt_snapshots(request: pytest.FixtureRequest) -> bool:
    """Whether the run rewrites prompt snapshots, as ``--update-prompt-snapshots`` asks."""
    return bool(request.config.getoption(UPDATE_FLAG))
