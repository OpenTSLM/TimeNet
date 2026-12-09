"""Check the prompt fixture and the prompt snapshots of each connector that lists snapshot tasks.

Run ``pytest --update-prompt-snapshots`` or ``timenet-build prompt-snapshots CONNECTOR_DIR`` to
rewrite the snapshots from the fixtures. After a new ``dataset_version``, add ``--refresh-fixture`` to
the command to freeze the tasks again.
"""

from pathlib import Path
import shutil

import pytest

from timenet.testing import assert_prompt_snapshot
from timenet_connectors import datasets
from timenet_connectors.prompt_snapshots import (
    SNAPSHOTS_DIR,
    ConnectorSnapshots,
    check_prompt_fixture,
    find_connector_snapshots,
    snapshot_tasks,
)


CONNECTOR_SNAPSHOTS = find_connector_snapshots(Path(datasets.__path__[0]))

each_connector = pytest.mark.parametrize("snapshots", CONNECTOR_SNAPSHOTS, ids=lambda snapshots: snapshots.dataset_id)


@each_connector
def test_fixture_is_current(snapshots: ConnectorSnapshots):
    check_prompt_fixture(snapshots)


@each_connector
def test_prompt_snapshots(snapshots: ConnectorSnapshots, update_prompt_snapshots: bool):
    snapshot_dir = snapshots.tests_dir / SNAPSHOTS_DIR
    expected = set()
    for item in snapshot_tasks(snapshots, snapshots.fixture_release_dir()):
        expected.add(item.folder)
        assert_prompt_snapshot(
            item.task,
            item.renderer,
            snapshot_dir / item.folder,
            update=update_prompt_snapshots,
            dataset=item.dataset_label,
            title=item.title,
            description=item.description,
        )

    if update_prompt_snapshots:
        # Remove the snapshots of renderers and tasks that are no longer listed.
        for path in snapshot_dir.glob("*/*"):
            if path.is_dir() and path.relative_to(snapshot_dir).as_posix() not in expected:
                shutil.rmtree(path)
    found = {path.relative_to(snapshot_dir).as_posix() for path in snapshot_dir.glob("*/*") if path.is_dir()}
    assert found == expected, f"run pytest with --update-prompt-snapshots to remove {sorted(found - expected)}"
