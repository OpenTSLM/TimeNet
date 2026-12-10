"""A pytest plugin that keeps the stored snapshots of a run in which a test failed.

With ``--snapshot-update``, syrupy deletes each stored snapshot that the run did not check. A test that fails before
its checks, for example because its fixture is out of date, would lose all of its snapshots that way. This plugin
turns that cleanup off for a run in which a test failed. pytest loads it through the ``pytest11`` entry point of
``timenet``.
"""

from collections.abc import Generator

import pytest


@pytest.hookimpl(wrapper=True)
def pytest_sessionfinish(session: pytest.Session) -> Generator[None]:
    """Turn syrupy's cleanup of unchecked snapshots off when a test of the run failed.

    A wrapper runs before every other ``pytest_sessionfinish``, so syrupy sees the change before it cleans up.
    """
    # The option exists only when syrupy is installed.
    if session.testsfailed and hasattr(session.config.option, "no_cleanup"):
        session.config.option.no_cleanup = True
    return (yield)
