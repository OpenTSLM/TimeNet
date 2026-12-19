"""Save and check prompt snapshots for selected connector tasks.

A connector opts in with a test that passes its tasks to the ``check_prompt_snapshots`` fixture of
:mod:`timenet_connectors.pytest_plugin`. Use ``--refresh-prompt-fixture`` to rebuild the fixture from a full local release and update the snapshots.
Use ``--update-prompt-snapshots`` to update snapshots from the saved fixture.
"""

from collections.abc import Generator, Iterator, Mapping
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
import shutil
import tempfile

from timenet.dataset import Record, TimeFDataset
from timenet.dataset.edit import mask_outside_task_scopes
from timenet.errors import TimeFNotFoundError, TimeFValidationError
from timenet.prompts import PromptRenderer
from timenet.reader import LoadPlan, TimeFReader
from timenet.registry import open_local_version
from timenet.registry._paths import release_dir  # ruff: ignore[import-private-name]
from timenet.testing import SNAPSHOT_RENDERERS, assert_prompt_snapshot, write_prompt_snapshot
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


def assert_connector_prompt_snapshots(
    connector_dir: Path,
    descriptions: Mapping[int, str],
    *,
    update: bool,
    refresh_from: Path | None,
    records: bool = False,
) -> None:
    """Check the prompt fixture and the prompt snapshots of a connector, or write them again.

    The fixture must have its own ID, come from the card's release and hold exactly the listed tasks. Each listed
    task has a snapshot per snapshot renderer in ``tests/prompt_snapshots/<renderer>/<task id>/``, and no other
    snapshot folder may be there. The check makes every comparison before it fails, so the message names each
    difference.

    Args:
        connector_dir: The connector folder, which holds ``dataset.yaml`` and ``tests/``.
        descriptions: What each listed task shows, for a reviewer of its snapshot, by the task's ID in the
            connector's release. The snapshots follow its order.
        records: Select records by ID for a dataset without tasks.
        update: Render the snapshots again from the fixture instead of comparing them, as
            ``--update-prompt-snapshots`` asks.
        refresh_from: A local registry with a build of the card's release, to freeze the listed tasks from into
            a new fixture and to render the snapshots from it, as ``--refresh-prompt-fixture`` asks. ``None``
            uses the committed fixture.

    Raises:
        TimeFValidationError: If ``descriptions`` is empty or holds a blank description, if ``refresh_from``
            holds no build of the card's release, or if the fixture does not match the card and the listed
            tasks. The message names the flag that refreshes the fixture.
        AssertionError: If a snapshot differs from the rendered task, or a folder holds the snapshot of a sample
            or renderer that is not listed.
    """  # ruff: ignore[docstring-extraneous-exception] - TimeFValidationError is raised by the helpers
    snapshots = _ConnectorSnapshots(connector_dir, descriptions, records)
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
        TimeFValidationError: If ``descriptions`` is empty or holds a blank description.
    """

    connector_dir: Path
    """The connector folder, which holds ``dataset.yaml`` and ``tests/``."""
    descriptions: Mapping[int, str]
    """What each listed task or record shows, by its ID in the release."""
    records: bool = False
    """Whether the IDs refer to source records without tasks."""

    def __post_init__(self) -> None:
        if not self.descriptions:
            raise TimeFValidationError(f"{self.connector_dir} lists no task or record for its prompt snapshots")
        blank = [task_id for task_id, text in self.descriptions.items() if not text.strip()]
        if blank:
            raise TimeFValidationError(f"the prompt snapshot IDs {blank} of {self.connector_dir} need a description")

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
    def sample_type(self) -> type[Task] | type[Record]:
        """The object type determines which IDs are looked up in the release."""
        return Record if self.records else Task

    @property
    def sample_ids(self) -> list[int]:
        """The selected task or record IDs in review order."""
        return list(self.descriptions)

    def fixture_release_dir(self) -> Path:
        """Return the folder of the release in ``tests/prompt_fixture/``.

        Raises:
            TimeFValidationError: If the folder does not hold exactly one release.
        """  # ruff: ignore[docstring-extraneous-exception] - raised by _only_release_dir
        return _only_release_dir(self.tests_dir / FIXTURE_DIR, self)


@dataclass(frozen=True)
class _SnapshotSample:
    """One selected task or record and its renderer."""

    folder: str
    """The snapshot's folder below ``tests/prompt_snapshots/``: ``<renderer name>/<task id>``."""
    sample: Task | Record
    renderer: PromptRenderer
    title: str
    """The snapshot's title, with the task's ID in the connector's release, such as ``Task 168118``."""
    dataset_label: str
    """The dataset and version for the snapshot's header, such as ``timenet/hello-world@1.0.0``."""
    description: str
    """What the task shows, from the connector's prompt snapshot test."""


def _snapshot_samples(snapshots: _ConnectorSnapshots, release_dir: Path) -> Iterator[_SnapshotSample]:
    """Yield each selected task or record with each snapshot renderer.

    The release stays open while the caller iterates, because a task reads its values from it.
    """
    release = snapshots.release
    with TimeFReader(open_local_version(release_dir)) as reader:
        samples = reader.get_many(snapshots.sample_type, snapshots.sample_ids, parent=release, load=LoadPlan.ALL_EAGER)
        for renderer_name, renderer in SNAPSHOT_RENDERERS.items():
            for (sample_id, description), sample in zip(snapshots.descriptions.items(), samples, strict=True):
                yield _SnapshotSample(
                    f"{renderer_name}/{sample_id}",
                    sample,
                    renderer,
                    f"{snapshots.sample_type.__name__} {sample_id}",
                    str(release),
                    description,
                )


def _compare_snapshots(snapshots: _ConnectorSnapshots, release_dir: Path) -> None:
    """Compare the snapshot of each listed task and renderer, and check that no other snapshot folder is there.

    Raises:
        AssertionError: If a snapshot differs, or a folder is not listed, naming each one.
    """
    snapshot_dir = snapshots.tests_dir / SNAPSHOTS_DIR
    failures = []
    expected = set()
    for item in _snapshot_samples(snapshots, release_dir):
        expected.add(item.folder)
        try:
            assert_prompt_snapshot(
                item.sample,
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
            f"{snapshot_dir} holds snapshots of samples or renderers that are not listed: {sorted(found - expected)}. "
            f"Run pytest with {UPDATE_FLAG} to remove them."
        )
    if failures:
        raise AssertionError("\n\n".join(failures))


def _refresh_prompt_fixture(snapshots: _ConnectorSnapshots, release_dir: Path) -> None:
    """Save selected tasks or records from a full build and render their snapshots.

    Replace ``tests/prompt_fixture/`` and ``tests/prompt_snapshots/`` after both are ready.
    Values outside task scopes are masked. Selected records are kept whole.

    Raises:
        TimeFValidationError: If the build's release differs from the card's release.
    """  # ruff: ignore[docstring-extraneous-exception] - raised by import_from
    fixture = TimeFDataset(metadata=_fixture_card(snapshots))
    with _staging_folder(snapshots) as staging:
        with TimeFReader(open_local_version(release_dir)) as reader:
            if snapshots.records:
                fixture.import_from(reader, records=snapshots.sample_ids)
            else:
                fixture.import_from(reader, tasks=snapshots.sample_ids)
                fixture = mask_outside_task_scopes(fixture, missing=FIXTURE_MISSING_VALUES)
            # A compact control.duckdb takes about 300 KB instead of about 4.5 MB.
            with TimeFWriter(
                staging / FIXTURE_DIR,
                fixture,
                self_contained=True,
                optimize_for_small_release=True,
                # A single long recording is split so each file stays below the repository size limit.
                chunk_max_bytes=128 * 1024,
                row_group_target_bytes=128 * 1024,
                shard_target_bytes=256 * 1024,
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
            "description": f"The {'records' if snapshots.records else 'tasks'} of {snapshots.release} that its prompt snapshot test lists.",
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
            reader.get_many(snapshots.sample_type, snapshots.sample_ids, parent=release)
        except TimeFNotFoundError as error:
            raise TimeFValidationError(
                f"the prompt fixture of {release.dataset_id} lacks a listed task or record: {error}; {hint}"
            ) from error
        fixture_count = len(reader.record_ids()) if snapshots.records else reader.read_task_table().num_rows
    if fixture_count != len(snapshots.sample_ids):
        raise TimeFValidationError(
            f"the prompt fixture of {release.dataset_id} holds {fixture_count} samples, but "
            f"{len(snapshots.sample_ids)} are listed; {hint}"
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
    """Write a snapshot per listed task and snapshot renderer, from the release, into ``target``."""
    for item in _snapshot_samples(snapshots, release_dir):
        write_prompt_snapshot(
            item.sample,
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
