"""Save and check prompt snapshots for selected connector tasks.

A connector opts in with a test that passes its tasks to the ``check_prompt_snapshots`` fixture of
:mod:`timenet_connectors.pytest_plugin`. Use ``--refresh-prompt-fixture`` to rebuild the fixture from a full local release and update the snapshots.
Use ``--update-prompt-snapshots`` to update snapshots from the saved fixture.
"""

from collections import Counter
from collections.abc import Generator, Iterator, Mapping, Sequence
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path
import re
import shutil
import tempfile

from timenet.dataset import TimeFDataset
from timenet.dataset.edit import mask_outside_task_scopes
from timenet.errors import TimeFNotFoundError, TimeFValidationError
from timenet.prompts import PromptRenderer, VerbosePromptRenderer
from timenet.reader import LoadPlan, TimeFReader
from timenet.registry import open_local_version
from timenet.registry._paths import release_dir  # ruff: ignore[import-private-name]
from timenet.testing import assert_prompt_snapshot, write_prompt_snapshot
from timenet.testing.prompt_snapshots import UPDATE_FLAG
from timenet.types import DatasetMetadata, MissingReason, MissingValues, Task
from timenet.types.reference_keys import ParentAlias
from timenet.types.references import DatasetRef
from timenet.writer import TimeFWriter


FIXTURE_DIR = "prompt_fixture"
"""The folder in a connector's ``tests/`` folder that holds the frozen tasks, as a TimeF release."""
SNAPSHOTS_DIR = "prompt_snapshots"
"""The folder in a connector's ``tests/`` folder that holds a snapshot per renderer and task."""
REFRESH_FLAG = "--refresh-prompt-fixture"
"""The pytest flag that freezes the listed tasks from a full build again."""
FIXTURE_ID_SUFFIX = "-test-fixture"
"""Appended to the dataset ID for the fixture's own ID, such as ``timenet/hello-world-test-fixture``."""
FIXTURE_PARENT_ALIAS = ParentAlias("full_release")
"""The parent alias under which the fixture's card declares the connector's release."""
FIXTURE_MISSING_VALUES = MissingValues(
    reason=MissingReason.REDACTED, description="Removed from the prompt fixture, because no listed task references it."
)
"""The reason given for fixture values removed outside task scopes."""
_RENDERER_CLASS_SUFFIX = "PromptRenderer"
"""The end of a renderer's class name that its snapshot folder leaves out, as in ``VerbosePromptRenderer``."""
_CAMEL_CASE_WORD_START_PATTERN = re.compile(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])")
"""Where a word starts inside a class name: ``TimeSeriesExam`` has ``Time``, ``Series`` and ``Exam``, ``ShortQA`` has
``Short`` and ``QA``."""


@dataclass(frozen=True)
class PromptSnapshot:
    """A task of the connector's release to snapshot, and the renderer that renders it.

    The snapshot goes into ``tests/prompt_snapshots/<renderer>/<task id>/``. ``<renderer>`` is the class name of the
    renderer in snake case without ``PromptRenderer``, such as ``verbose`` or ``time_series_exam``. When an
    earlier snapshot in the list already has that folder, such as one of the same task with another renderer of
    the same class, the task folder gets the suffix ``_02``, ``_03`` and so on.
    """

    task_id: int
    """The ID of the task in the connector's release. The test reads the task with that ID from the prompt fixture."""
    description: str
    """What the snapshot shows, for its reviewer."""
    renderer: PromptRenderer = field(default_factory=VerbosePromptRenderer)
    """The renderer of the snapshot. The default, the verbose renderer, writes everything that a task holds."""

    @property
    def _renderer_folder(self) -> str:
        """The snapshot folder of the renderer: its class name in snake case without ``PromptRenderer``.

        The folder of a private class such as ``_ShortQAPromptRenderer`` is ``short_qa``, without the underscore.
        """
        class_name = type(self.renderer).__name__.lstrip("_")
        words = class_name.removesuffix(_RENDERER_CLASS_SUFFIX) or class_name
        return _CAMEL_CASE_WORD_START_PATTERN.sub("_", words).lower()


def assert_connector_prompt_snapshots(
    connector_dir: Path,
    prompt_snapshots: Mapping[int, str] | Sequence[PromptSnapshot],
    *,
    update: bool,
    refresh_from: Path | None,
) -> None:
    """Check the prompt fixture and the prompt snapshots of a connector, or write them again.

    The fixture must have its own ID, come from the card's release and hold exactly the listed tasks. Each listed
    snapshot is in the folder that :class:`PromptSnapshot` names, and no other snapshot folder may be there. The
    check makes every comparison before it fails, so the message names each difference.

    Args:
        connector_dir: The connector folder, which holds ``dataset.yaml`` and ``tests/``.
        prompt_snapshots: The snapshots, in their order. A mapping lists the description of each task by its ID
            in the connector's release, for a snapshot with the verbose renderer.
        update: Render the snapshots again from the fixture instead of comparing them, as
            ``--update-prompt-snapshots`` asks.
        refresh_from: A local registry with a build of the card's release, to freeze the listed tasks from into
            a new fixture and to render the snapshots from it, as ``--refresh-prompt-fixture`` asks. ``None``
            uses the committed fixture.

    Raises:
        TimeFValidationError: If ``prompt_snapshots`` is empty or holds a blank description, if ``refresh_from``
            holds no build of the card's release, or if the fixture does not match the card and the listed
            tasks. The message names the flag that refreshes the fixture.
        AssertionError: If a snapshot differs from the rendered task, or a folder holds a snapshot that is not
            listed.
    """  # ruff: ignore[docstring-extraneous-exception] - TimeFValidationError is raised by the helpers
    snapshots = _ConnectorSnapshots.from_listed(connector_dir, prompt_snapshots)
    if refresh_from is not None:
        _refresh_prompt_fixture(snapshots, _release_dir_in(refresh_from, snapshots))
        return
    _check_prompt_fixture(snapshots)
    release = snapshots.fixture_release_dir()
    if update:
        with _staging_folder(snapshots) as staging:
            _write_snapshots(snapshots, release, staging / SNAPSHOTS_DIR)
            _replace_folders_from_staging(staging, snapshots, (SNAPSHOTS_DIR,))
        return
    _compare_snapshots(snapshots, release)


@dataclass(frozen=True)
class _ConnectorSnapshots:
    """The prompt snapshots of one connector folder: its card, the listed tasks, the fixture and the snapshots.

    Raises:
        TimeFValidationError: If ``prompt_snapshots`` is empty or holds a blank description.
    """

    connector_dir: Path
    """The connector folder, which holds ``dataset.yaml`` and ``tests/``."""
    prompt_snapshots: tuple[PromptSnapshot, ...]
    """The listed snapshots, in their order."""

    def __post_init__(self) -> None:
        if not self.prompt_snapshots:
            raise TimeFValidationError(f"{self.connector_dir} lists no task for its prompt snapshots")
        blank = [snapshot.task_id for snapshot in self.prompt_snapshots if not snapshot.description.strip()]
        if blank:
            raise TimeFValidationError(f"the prompt snapshot tasks {blank} of {self.connector_dir} need a description")

    @classmethod
    def from_listed(
        cls, connector_dir: Path, prompt_snapshots: Mapping[int, str] | Sequence[PromptSnapshot]
    ) -> "_ConnectorSnapshots":
        """Return the snapshots that a test lists, with a verbose snapshot per task for a mapping of descriptions."""
        if isinstance(prompt_snapshots, Mapping):
            listed = tuple(PromptSnapshot(task_id, description) for task_id, description in prompt_snapshots.items())
        else:
            listed = tuple(prompt_snapshots)
        return cls(connector_dir, listed)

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
        return self.release.dataset_id + FIXTURE_ID_SUFFIX

    @property
    def task_ids(self) -> list[int]:
        """The IDs of the listed tasks, each once, in their order."""
        return list(dict.fromkeys(snapshot.task_id for snapshot in self.prompt_snapshots))

    def snapshot_folders(self) -> list[str]:
        """Return the folder of each snapshot below ``tests/prompt_snapshots/``, as :class:`PromptSnapshot` describes."""
        folders = []
        uses_so_far: Counter[str] = Counter()
        for snapshot in self.prompt_snapshots:
            folder = f"{snapshot._renderer_folder}/{snapshot.task_id}"
            uses_so_far[folder] += 1
            folders.append(folder if uses_so_far[folder] == 1 else f"{folder}_{uses_so_far[folder]:02d}")
        return folders

    def fixture_release_dir(self) -> Path:
        """Return the folder of the release in ``tests/prompt_fixture/``.

        Raises:
            TimeFValidationError: If the folder does not hold exactly one release.
        """  # ruff: ignore[docstring-extraneous-exception] - raised by _only_release_dir
        return _only_release_dir(self.tests_dir / FIXTURE_DIR, self)


@dataclass(frozen=True)
class _SnapshotTask:
    """One snapshot to write or to check: a listed task with its renderer."""

    folder: str
    """The snapshot's folder below ``tests/prompt_snapshots/``, such as ``verbose/12``."""
    task: Task
    renderer: PromptRenderer
    title: str
    """The snapshot's title, with the task's ID in the connector's release, such as ``Task 168118``."""
    dataset_label: str
    """The dataset and version for the snapshot's header, such as ``timenet/hello-world@1.0.0``."""
    description: str
    """What the task shows, from the connector's prompt snapshot test."""


def _snapshot_tasks(snapshots: _ConnectorSnapshots, release_dir: Path) -> Iterator[_SnapshotTask]:
    """Yield each listed snapshot with its task from the release.

    The release stays open while the caller iterates, because a task reads its values from it.
    """
    release = snapshots.release
    with TimeFReader(open_local_version(release_dir)) as reader:
        tasks = reader.get_many(Task, snapshots.task_ids, parent=release, load=LoadPlan.ALL_EAGER)
        # A task read from the fixture has the fixture's own ID, not its ID in the release, so pair them by position.
        task_by_id = dict(zip(snapshots.task_ids, tasks, strict=True))
        for snapshot, folder in zip(snapshots.prompt_snapshots, snapshots.snapshot_folders(), strict=True):
            yield _SnapshotTask(
                folder,
                task_by_id[snapshot.task_id],
                snapshot.renderer,
                f"Task {snapshot.task_id}",
                str(release),
                snapshot.description,
            )


def _compare_snapshots(snapshots: _ConnectorSnapshots, release_dir: Path) -> None:
    """Compare each listed snapshot, and check that no other snapshot folder is there.

    Raises:
        AssertionError: If a snapshot differs, or a folder is not listed, naming each one.
    """
    snapshot_dir = snapshots.tests_dir / SNAPSHOTS_DIR
    failures = []
    expected = set()
    for item in _snapshot_tasks(snapshots, release_dir):
        expected.add(item.folder)
        try:
            assert_prompt_snapshot(
                item.task,
                item.renderer,
                snapshot_dir / item.folder,
                update=False,
                title=item.title,
                dataset=item.dataset_label,
                description=item.description,
            )
        except AssertionError as failure:
            failures.append(str(failure))
    found = {path.relative_to(snapshot_dir).as_posix() for path in snapshot_dir.glob("*/*") if path.is_dir()}
    if found - expected:
        failures.append(
            f"{snapshot_dir} holds snapshots that are not listed: {sorted(found - expected)}. "
            f"Run pytest with {UPDATE_FLAG} to remove them."
        )
    if failures:
        raise AssertionError("\n\n".join(failures))


def _refresh_prompt_fixture(snapshots: _ConnectorSnapshots, release_dir: Path) -> None:
    """Save selected tasks from a full build as a fixture and render their prompt snapshots.

    Replace ``tests/prompt_fixture/`` and ``tests/prompt_snapshots/`` after both are ready.
    Mask the Signal values outside the scopes of the selected tasks.

    Raises:
        TimeFValidationError: If the build's release differs from the card's release.
    """  # ruff: ignore[docstring-extraneous-exception] - raised by import_from
    fixture = TimeFDataset(metadata=_fixture_card(snapshots))
    with _staging_folder(snapshots) as staging:
        with TimeFReader(open_local_version(release_dir)) as reader:
            fixture.import_from(reader, tasks=snapshots.task_ids)
            fixture = mask_outside_task_scopes(fixture, missing=FIXTURE_MISSING_VALUES)
            # A compact control.duckdb takes about 300 KB instead of about 4.5 MB.
            with TimeFWriter(
                staging / FIXTURE_DIR, fixture, self_contained=True, optimize_for_small_release=True
            ) as writer:
                writer.write()
        _write_snapshots(snapshots, _only_release_dir(staging / FIXTURE_DIR, snapshots), staging / SNAPSHOTS_DIR)
        _replace_folders_from_staging(staging, snapshots, (FIXTURE_DIR, SNAPSHOTS_DIR))


def _release_dir_in(registry: Path, snapshots: _ConnectorSnapshots) -> Path:
    """Return the folder of the card's release in a local registry.

    Raises:
        TimeFValidationError: If the registry holds no build of the card's release.
    """
    release = snapshots.release
    folder = release_dir(registry, release)
    if not (folder / "manifest.json").is_file():
        raise TimeFValidationError(
            f"the local registry {registry} holds no build of {release}; run `timenet-build build {release}` first"
        )
    return folder


def _fixture_card(snapshots: _ConnectorSnapshots) -> DatasetMetadata:
    """Return the fixture's card: the connector's card with the fixture's ID, name and description.

    Its only parent is the connector's release, under :data:`FIXTURE_PARENT_ALIAS`.
    """
    card = snapshots.card()
    return card.model_copy(
        update={
            "dataset_id": snapshots.fixture_dataset_id,
            "name": f"{card.name} (test fixture)",
            "description": f"The tasks of {snapshots.release} that its prompt snapshot test lists.",
            "parents": {FIXTURE_PARENT_ALIAS: snapshots.release},
        }
    )


def _check_prompt_fixture(snapshots: _ConnectorSnapshots) -> None:
    """Check that the fixture has its own ID, comes from the card's release, and holds exactly the listed tasks.

    Raises:
        TimeFValidationError: If there is no fixture, or it has another ID, or its parent is another release
            than the card's, or it holds other tasks than the listed ones. The message names the flag that
            refreshes the fixture.
    """
    hint = _refresh_hint(snapshots)
    release = snapshots.release
    with TimeFReader(open_local_version(snapshots.fixture_release_dir())) as reader:
        fixture_id = reader.metadata.dataset_id
        if fixture_id != snapshots.fixture_dataset_id:
            raise TimeFValidationError(
                f"the prompt fixture of {release.dataset_id} is {fixture_id}, not {snapshots.fixture_dataset_id}; "
                f"{hint}"
            )
        fixture_parents = {alias: str(ref) for alias, ref in reader.metadata.parents.items()}
        if fixture_parents != {FIXTURE_PARENT_ALIAS: str(release)}:
            raise TimeFValidationError(
                f"the prompt fixture of {release.dataset_id} comes from {fixture_parents}, but the card is "
                f"{release}; {hint}"
            )
        try:
            reader.get_many(Task, snapshots.task_ids, parent=release)
        except TimeFNotFoundError as error:
            raise TimeFValidationError(
                f"the prompt fixture of {release.dataset_id} lacks a listed task: {error}; {hint}"
            ) from error
        fixture_task_count = reader.read_task_table().num_rows
    if fixture_task_count != len(snapshots.task_ids):
        raise TimeFValidationError(
            f"the prompt fixture of {release.dataset_id} holds {fixture_task_count} tasks, but "
            f"{len(snapshots.task_ids)} are listed; {hint}"
        )


@contextmanager
def _staging_folder(snapshots: _ConnectorSnapshots) -> Generator[Path]:
    """Yield a new folder in ``tests/`` for the output of a run, and remove it afterwards."""
    staging = Path(tempfile.mkdtemp(prefix=".prompt-snapshots-", dir=snapshots.tests_dir))
    try:
        yield staging
    finally:
        shutil.rmtree(staging, ignore_errors=True)


def _replace_folders_from_staging(staging: Path, snapshots: _ConnectorSnapshots, names: tuple[str, ...]) -> None:
    """Replace each named folder in ``tests/`` with the one in the staging folder."""
    for name in names:
        shutil.rmtree(snapshots.tests_dir / name, ignore_errors=True)
        (staging / name).rename(snapshots.tests_dir / name)


def _write_snapshots(snapshots: _ConnectorSnapshots, release_dir: Path, target: Path) -> None:
    """Write each listed snapshot, from the release, into ``target``."""
    for item in _snapshot_tasks(snapshots, release_dir):
        write_prompt_snapshot(
            item.task,
            item.renderer,
            target / item.folder,
            title=item.title,
            dataset=item.dataset_label,
            description=item.description,
        )


def _refresh_hint(snapshots: _ConnectorSnapshots) -> str:
    """Return the instruction to freeze the fixture again, for an error message."""
    return f"run the prompt snapshot test of {snapshots.connector_dir} with {REFRESH_FLAG}"


def _only_release_dir(folder: Path, snapshots: _ConnectorSnapshots) -> Path:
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
