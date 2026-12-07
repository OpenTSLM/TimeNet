"""Check the prompt fixture and the prompt snapshots of each connector that lists snapshot tasks.

Run ``pytest --update-prompt-snapshots`` or ``timenet-build prompt-snapshots CONNECTOR_DIR`` to
rewrite the snapshots from the fixtures. After a new ``dataset_version``, add ``--refresh-fixture`` to
the command to freeze the tasks again.
"""

from pathlib import Path
import shutil

import pytest

from timenet.reader import LoadPlan
from timenet.testing import SNAPSHOT_RENDERERS, assert_prompt_snapshot
from timenet.types import Task
from timenet_connectors import datasets
from timenet_connectors.prompt_snapshots import (
    SNAPSHOTS_DIR,
    ConnectorSnapshots,
    check_prompt_fixture,
    find_connector_snapshots,
)


CONNECTOR_SNAPSHOTS = find_connector_snapshots(Path(datasets.__path__[0]))

each_connector = pytest.mark.parametrize("snapshots", CONNECTOR_SNAPSHOTS, ids=lambda snapshots: snapshots.name)


@each_connector
def test_fixture_is_current(snapshots: ConnectorSnapshots):
    check_prompt_fixture(snapshots)


@each_connector
def test_prompt_snapshots(snapshots: ConnectorSnapshots, update_prompt_snapshots: bool):
    task_ids = snapshots.task_ids()
    with snapshots.open_fixture() as reader:
        label = f"{reader.metadata.dataset_id}@{reader.metadata.dataset_version}"
        tasks = reader.get_many(Task, task_ids, load=LoadPlan.ALL_EAGER)
        for key, renderer in SNAPSHOT_RENDERERS.items():
            for task_id, task in zip(task_ids, tasks, strict=True):
                directory = snapshots.tests / SNAPSHOTS_DIR / key / str(task_id)
                assert_prompt_snapshot(task, renderer, directory, update=update_prompt_snapshots, dataset=label)

    snapshot_dir = snapshots.tests / SNAPSHOTS_DIR
    expected = {f"{key}/{task_id}" for key in SNAPSHOT_RENDERERS for task_id in task_ids}
    if update_prompt_snapshots:
        # Remove the snapshots of renderers and tasks that are no longer listed.
        for path in snapshot_dir.glob("*/*"):
            if path.is_dir() and path.relative_to(snapshot_dir).as_posix() not in expected:
                shutil.rmtree(path)
    found = {path.relative_to(snapshot_dir).as_posix() for path in snapshot_dir.glob("*/*") if path.is_dir()}
    assert found == expected, f"run pytest with --update-prompt-snapshots to remove {sorted(found - expected)}"
