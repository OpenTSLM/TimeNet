"""Prompt snapshots of connectors: hand-picked tasks, frozen from a full build, and their rendered prompts.

A connector opts in with ``tests/prompt_snapshots.yaml``, which lists a few representative tasks,
each with a description. ``timenet-build prompt-snapshots --refresh-fixture`` reads those tasks from a
full local build, imports them into a small, self-contained release in ``tests/prompt_fixture/``,
and renders them with each renderer in
:data:`~timenet.testing.SNAPSHOT_RENDERERS` into ``tests/prompt_snapshots/``. Without the flag, the
command renders again from the fixture. A generic test checks the fixture and the snapshots of every
connector that opts in.

The fixture has a dataset ID of its own, such as ``timenet/hello-world-test-fixture``. Its card declares
the connector's release as its parent, so its manifest records where the tasks come from, and a read
finds each task by the ID that the release gives it.
"""

from collections.abc import Generator, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
import shutil
import tempfile
from typing import Any

import yaml

from timenet.dataset import TimeFDataset
from timenet.errors import TimeFNotFoundError, TimeFValidationError
from timenet.prompts import PromptRenderer
from timenet.reader import LoadPlan, TimeFReader
from timenet.registry import open_local_version
from timenet.testing import SNAPSHOT_RENDERERS, write_prompt_snapshot
from timenet.types import DatasetMetadata, Task
from timenet.types.reference_keys import ParentAlias
from timenet.types.references import DatasetRef
from timenet.writer import TimeFWriter
from timenet_connectors.discovery import find_card_paths


TASKS_FILE = "prompt_snapshots.yaml"
"""The file in a connector's ``tests/`` folder that lists the tasks to snapshot."""
FIXTURE_DIR = "prompt_fixture"
"""The folder in a connector's ``tests/`` folder that holds the frozen tasks, as a TimeF release."""
SNAPSHOTS_DIR = "prompt_snapshots"
"""The folder in a connector's ``tests/`` folder that holds a snapshot per renderer and task."""
REFRESH_FLAG = "--refresh-fixture"
"""The flag of ``timenet-build prompt-snapshots`` that freezes the tasks from a full build again."""
FIXTURE_ID_SUFFIX = "-test-fixture"
"""Appended to the dataset ID for the fixture's own ID, such as ``timenet/hello-world-test-fixture``."""
FIXTURE_PARENT_ALIAS = ParentAlias("full_release")
"""The parent alias under which the fixture's card declares the connector's release."""


@dataclass(frozen=True)
class ListedTask:
    """A task that ``tests/prompt_snapshots.yaml`` lists."""

    task_id: int
    description: str
    """What the task shows, for a reviewer of its snapshot."""


@dataclass(frozen=True)
class ConnectorSnapshots:
    """The prompt snapshots of one connector folder: its card, the listed tasks, the fixture and the snapshots."""

    connector_dir: Path
    """The connector folder, which holds ``dataset.yaml`` and ``tests/``."""

    @property
    def dataset_id(self) -> str:
        """The dataset ID of the connector, for test IDs and messages."""
        return self.card().dataset_id

    @property
    def tests_dir(self) -> Path:
        """The connector's ``tests/`` folder."""
        return self.connector_dir / "tests"

    def card(self) -> DatasetMetadata:
        """Return the connector's dataset card."""
        return DatasetMetadata.from_yaml(self.connector_dir / "dataset.yaml")

    @property
    def release(self) -> DatasetRef:
        """The connector's release that the card describes, such as ``timenet/hello-world@1.0.0``."""
        card = self.card()
        return DatasetRef(dataset_id=card.dataset_id, version=card.dataset_version)

    @property
    def fixture_dataset_id(self) -> str:
        """The dataset ID of the fixture, such as ``timenet/hello-world-test-fixture``."""
        return self.dataset_id + FIXTURE_ID_SUFFIX

    def listed_tasks(self) -> list[ListedTask]:
        """Return the tasks that ``tests/prompt_snapshots.yaml`` lists, in its order.

        Raises:
            TimeFValidationError: If the file does not hold a non-empty list ``tasks``, with a distinct integer
                ``id`` and a non-empty ``description`` for each task.
        """
        path = self.tests_dir / TASKS_FILE
        entries = self._read_settings_file().get("tasks")
        if not isinstance(entries, list) or not entries or not all(_is_task_entry(entry) for entry in entries):
            raise TimeFValidationError(
                f"{path} must hold a non-empty list 'tasks', each with an integer 'id' and a 'description'"
            )
        listed = [ListedTask(entry["id"], entry["description"]) for entry in entries]
        task_ids = [task.task_id for task in listed]
        if len(set(task_ids)) != len(task_ids):
            raise TimeFValidationError(f"{path} lists a task ID more than once: {task_ids}")
        return listed

    def task_ids(self) -> list[int]:
        """Return the IDs of the listed tasks, in the order of ``tests/prompt_snapshots.yaml``.

        Raises:
            TimeFValidationError: If the file does not list the tasks as :meth:`listed_tasks` needs.
        """  # ruff: ignore[docstring-extraneous-exception] - raised by listed_tasks
        return [task.task_id for task in self.listed_tasks()]

    def _read_settings_file(self) -> dict[str, Any]:
        """Return the content of ``tests/prompt_snapshots.yaml``, or an empty dict if it holds no mapping."""
        content = yaml.safe_load((self.tests_dir / TASKS_FILE).read_text(encoding="utf-8"))
        return content if isinstance(content, dict) else {}

    def fixture_release_dir(self) -> Path:
        """Return the folder of the release in ``tests/prompt_fixture/``.

        Raises:
            TimeFValidationError: If the folder does not hold exactly one release.
        """  # ruff: ignore[docstring-extraneous-exception] - raised by _only_release_dir
        return _only_release_dir(self.tests_dir / FIXTURE_DIR, self)

    @contextmanager
    def open_fixture(self) -> Generator[TimeFReader]:
        """Open the fixture release."""
        with TimeFReader(open_local_version(self.fixture_release_dir())) as reader:
            yield reader


def _is_task_entry(entry: object) -> bool:
    """Return whether one entry of ``tasks`` has an integer ``id`` and a non-empty string ``description``."""
    if not isinstance(entry, dict):
        return False
    task_id, description = entry.get("id"), entry.get("description")
    return (
        isinstance(task_id, int)
        and not isinstance(task_id, bool)
        and isinstance(description, str)
        and bool(description)
    )


def find_connector_snapshots(datasets_dir: Path) -> list[ConnectorSnapshots]:
    """Return the connectors under ``datasets_dir`` that list tasks for prompt snapshots."""
    return [
        ConnectorSnapshots(card.parent)
        for card in find_card_paths(datasets_dir)
        if (card.parent / "tests" / TASKS_FILE).is_file()
    ]


@dataclass(frozen=True)
class SnapshotTask:
    """One snapshot to write or to check: a listed task with one snapshot renderer."""

    folder: str
    """The snapshot's folder below ``tests/prompt_snapshots/``: ``<renderer name>/<task id>``."""
    task: Task
    renderer: PromptRenderer
    title: str
    """The snapshot's title, with the task's ID in the connector's release, such as ``Task 168118``."""
    dataset_label: str
    """The dataset and version for the snapshot's header, such as ``timenet/hello-world@1.0.0``."""
    description: str
    """What the task shows, from ``tests/prompt_snapshots.yaml``."""


def snapshot_tasks(snapshots: ConnectorSnapshots, release_dir: Path) -> Iterator[SnapshotTask]:
    """Yield each listed task of the release with each snapshot renderer.

    The release stays open while the caller iterates, because a task reads its values from it.
    """
    listed = snapshots.listed_tasks()
    release = snapshots.release
    with TimeFReader(open_local_version(release_dir)) as reader:
        tasks = reader.get_many(Task, [item.task_id for item in listed], parent=release, load=LoadPlan.ALL_EAGER)
        for renderer_name, renderer in SNAPSHOT_RENDERERS.items():
            for item, task in zip(listed, tasks, strict=True):
                yield SnapshotTask(
                    f"{renderer_name}/{item.task_id}",
                    task,
                    renderer,
                    f"Task {item.task_id}",
                    str(release),
                    item.description,
                )


def refresh_prompt_fixture(snapshots: ConnectorSnapshots, release_dir: Path) -> None:
    """Freeze the listed tasks of a full build into the fixture, and render the snapshots from it.

    Both ``tests/prompt_fixture/`` and ``tests/prompt_snapshots/`` are replaced. The call writes them
    into a staging folder first, so a failure leaves the old ones as they were.

    Args:
        snapshots: The prompt snapshots of the connector.
        release_dir: The folder of the full build, such as ``<registry>/<dataset id>/<version>``.

    Raises:
        TimeFValidationError: If the build is of another release than the card's.
    """  # ruff: ignore[docstring-extraneous-exception] - raised by import_from
    fixture = TimeFDataset(metadata=_fixture_card(snapshots))
    with _staging_folder(snapshots) as staging:
        with TimeFReader(open_local_version(release_dir)) as reader:
            fixture.import_from(reader, tasks=snapshots.task_ids())
            # A compact control.duckdb takes about 300 KB instead of about 4.5 MB.
            with TimeFWriter(
                staging / FIXTURE_DIR, fixture, self_contained=True, optimize_for_small_release=True
            ) as writer:
                writer.write()
        _write_snapshots(snapshots, _only_release_dir(staging / FIXTURE_DIR, snapshots), staging / SNAPSHOTS_DIR)
        _replace_folders_from_staging(staging, snapshots, (FIXTURE_DIR, SNAPSHOTS_DIR))


def _fixture_card(snapshots: ConnectorSnapshots) -> DatasetMetadata:
    """Return the fixture's card: the connector's card with the fixture's ID, name and description.

    Its only parent is the connector's release, under :data:`FIXTURE_PARENT_ALIAS`.
    """
    card = snapshots.card()
    return card.model_copy(
        update={
            "dataset_id": snapshots.fixture_dataset_id,
            "name": f"{card.name} (test fixture)",
            "description": f"The tasks of {snapshots.release} that {TASKS_FILE} lists, for the prompt snapshot tests.",
            "parents": {FIXTURE_PARENT_ALIAS: snapshots.release},
        }
    )


def check_prompt_fixture(snapshots: ConnectorSnapshots) -> None:
    """Check that the fixture has its own ID, comes from the card's release, and holds exactly the listed tasks.

    Raises:
        TimeFValidationError: If there is no fixture, or it has another ID, or its parent is another release
            than the card's, or it holds other tasks than the listed ones. The message names the command that
            refreshes the fixture.
    """
    hint = _refresh_hint(snapshots)
    release = snapshots.release
    with snapshots.open_fixture() as reader:
        fixture_id = reader.metadata.dataset_id
        if fixture_id != snapshots.fixture_dataset_id:
            raise TimeFValidationError(
                f"the prompt fixture of {snapshots.dataset_id} is {fixture_id}, not {snapshots.fixture_dataset_id}; "
                f"{hint}"
            )
        fixture_parents = {alias: str(ref) for alias, ref in reader.metadata.parents.items()}
        if fixture_parents != {FIXTURE_PARENT_ALIAS: str(release)}:
            raise TimeFValidationError(
                f"the prompt fixture of {snapshots.dataset_id} comes from {fixture_parents}, but the card is "
                f"{release}; {hint}"
            )
        task_ids = snapshots.task_ids()
        try:
            reader.get_many(Task, task_ids, parent=release)
        except TimeFNotFoundError as error:
            raise TimeFValidationError(
                f"the prompt fixture of {snapshots.dataset_id} lacks a task that {TASKS_FILE} lists: {error}; {hint}"
            ) from error
        fixture_task_count = reader.read_task_table().num_rows
    if fixture_task_count != len(task_ids):
        raise TimeFValidationError(
            f"the prompt fixture of {snapshots.dataset_id} holds {fixture_task_count} tasks, but {TASKS_FILE} lists "
            f"{len(task_ids)}; {hint}"
        )


def render_prompt_snapshots(snapshots: ConnectorSnapshots) -> None:
    """Render the snapshots again from the fixture.

    ``tests/prompt_snapshots/`` is replaced only when every snapshot rendered.

    Raises:
        TimeFValidationError: If the fixture does not pass :func:`check_prompt_fixture`.
    """  # ruff: ignore[docstring-extraneous-exception] - raised by check_prompt_fixture
    check_prompt_fixture(snapshots)
    release_dir = snapshots.fixture_release_dir()
    with _staging_folder(snapshots) as staging:
        _write_snapshots(snapshots, release_dir, staging / SNAPSHOTS_DIR)
        _replace_folders_from_staging(staging, snapshots, (SNAPSHOTS_DIR,))


@contextmanager
def _staging_folder(snapshots: ConnectorSnapshots) -> Generator[Path]:
    """Yield a new folder in ``tests/`` for the output of a run, and remove it afterwards."""
    staging = Path(tempfile.mkdtemp(prefix=".prompt-snapshots-", dir=snapshots.tests_dir))
    try:
        yield staging
    finally:
        shutil.rmtree(staging, ignore_errors=True)


def _replace_folders_from_staging(staging: Path, snapshots: ConnectorSnapshots, names: tuple[str, ...]) -> None:
    """Replace each named folder in ``tests/`` with the one in the staging folder."""
    for name in names:
        shutil.rmtree(snapshots.tests_dir / name, ignore_errors=True)
        (staging / name).rename(snapshots.tests_dir / name)


def _write_snapshots(snapshots: ConnectorSnapshots, release_dir: Path, target: Path) -> None:
    """Write a snapshot per listed task and snapshot renderer, from the release, into ``target``."""
    for item in snapshot_tasks(snapshots, release_dir):
        write_prompt_snapshot(
            item.task,
            item.renderer,
            target / item.folder,
            title=item.title,
            dataset=item.dataset_label,
            description=item.description,
        )


def _refresh_hint(snapshots: ConnectorSnapshots) -> str:
    """Return the instruction to freeze the fixture again, for an error message."""
    return f"run `timenet-build prompt-snapshots {snapshots.connector_dir} {REFRESH_FLAG}`"


def _only_release_dir(folder: Path, snapshots: ConnectorSnapshots) -> Path:
    """Return the folder of the one release under ``folder``.

    Raises:
        TimeFValidationError: If the folder does not hold exactly one release.
    """
    manifests = sorted(folder.glob("**/manifest.json"))
    if len(manifests) != 1:
        raise TimeFValidationError(
            f"{folder} must hold exactly one release, found {len(manifests)}; {_refresh_hint(snapshots)}"
        )
    return manifests[0].parent
