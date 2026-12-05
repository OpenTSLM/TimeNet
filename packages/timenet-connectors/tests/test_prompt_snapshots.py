"""Check the prompt fixture and the prompt snapshots of each connector that lists snapshot tasks.

Run ``pytest --update-prompt-snapshots`` or ``timenet-build prompt-snapshots CONNECTOR_DIR`` to
rewrite the snapshots from the fixtures. After a new ``dataset_version``, add ``--refresh-fixture`` to
the command to freeze the tasks again.
"""

from pathlib import Path
import shutil

import pytest

from timenet.prompts import SNAPSHOT_RENDERERS, assert_prompt_snapshot
from timenet.reader import LoadPlan
from timenet.types import Task
from timenet_connectors import datasets
from timenet_connectors.prompt_snapshots import SNAPSHOTS_DIR, SnapshotConnector, find_snapshot_connectors


CONNECTORS = find_snapshot_connectors(Path(datasets.__path__[0]))

each_connector = pytest.mark.parametrize("connector", CONNECTORS, ids=lambda connector: connector.name)


@each_connector
def test_fixture_matches_the_card_version(connector: SnapshotConnector):
    with connector.open_fixture() as reader:
        fixture_version = reader.metadata.dataset_version

    assert fixture_version == connector.card().dataset_version, (
        f"the prompt fixture of {connector.name} comes from {fixture_version}, but the card is at "
        f"{connector.card().dataset_version}; build the new version and run "
        f"`timenet-build prompt-snapshots {connector.directory} --refresh-fixture`"
    )


@each_connector
def test_fixture_holds_exactly_the_listed_tasks(connector: SnapshotConnector):
    with connector.open_fixture() as reader:
        task_ids = reader.read_task_table().column("task_id").to_pylist()

    assert sorted(task_ids) == sorted(connector.task_ids())


@each_connector
def test_prompt_snapshots(connector: SnapshotConnector, update_prompt_snapshots: bool):
    task_ids = connector.task_ids()
    plot_format = connector.plot_format()
    with connector.open_fixture() as reader:
        label = f"{reader.metadata.dataset_id}@{reader.metadata.dataset_version}"
        tasks = reader.get_many(Task, task_ids, load=LoadPlan.ALL_EAGER)
        for key, renderer in SNAPSHOT_RENDERERS.items():
            for task_id, task in zip(task_ids, tasks, strict=True):
                directory = connector.tests / SNAPSHOTS_DIR / key / str(task_id)
                assert_prompt_snapshot(
                    task, renderer, directory, update=update_prompt_snapshots, dataset=label, plot_format=plot_format
                )

    snapshots = connector.tests / SNAPSHOTS_DIR
    expected = {f"{key}/{task_id}" for key in SNAPSHOT_RENDERERS for task_id in task_ids}
    if update_prompt_snapshots:
        # Remove the snapshots of renderers and tasks that are no longer listed.
        for path in snapshots.glob("*/*"):
            if path.is_dir() and path.relative_to(snapshots).as_posix() not in expected:
                shutil.rmtree(path)
    found = {path.relative_to(snapshots).as_posix() for path in snapshots.glob("*/*") if path.is_dir()}
    assert found == expected, f"run pytest with --update-prompt-snapshots to remove {sorted(found - expected)}"
