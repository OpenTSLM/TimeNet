"""Freeze connector tasks and complete source records in independent fixtures.

Use ``check_prompt_snapshots`` for tasks and ``check_record_snapshots`` for records.
Both fixtures support ``--refresh-prompt-fixture`` and ``--update-prompt-snapshots``.
"""

from collections import Counter
from collections.abc import Generator, Iterator, Mapping, Sequence
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path
import re
import shutil
import tempfile

from timenet.dataset import Record, TimeFDataset
from timenet.dataset.edit import mask_outside_task_scopes
from timenet.errors import TimeFNotFoundError, TimeFValidationError
from timenet.prompts import PromptRenderer, VerbosePromptRenderer
from timenet.reader import LoadPlan, TimeFReader
from timenet.registry import open_local_version
from timenet.registry._paths import release_dir  # ruff: ignore[import-private-name]
from timenet.testing import assert_prompt_snapshot, assert_record_snapshot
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


@dataclass(frozen=True)
class _RecordSnapshot:
    record_id: int
    description: str


def assert_connector_record_snapshots(
    connector_dir: Path, record_snapshots: Mapping[int, str], *, update: bool, refresh_from: Path | None
) -> None:
    """Check or update complete records selected by their IDs in the connector release."""
    entries = tuple(_RecordSnapshot(key, text) for key, text in record_snapshots.items())
    _check_snapshots(_ConnectorSnapshots(connector_dir, entries), update=update, refresh_from=refresh_from)


def assert_connector_prompt_snapshots(
    connector_dir: Path,
    prompt_snapshots: Mapping[int, str] | Sequence[PromptSnapshot],
    *,
    update: bool,
    refresh_from: Path | None,
) -> None:
    """Check or update task prompts for a connector.

    A mapping selects tasks by ID with the verbose renderer. A sequence of
    ``PromptSnapshot`` entries can select different renderers for the same task.
    """
    if isinstance(prompt_snapshots, Mapping):
        entries = tuple(PromptSnapshot(key, text) for key, text in prompt_snapshots.items())
    else:
        entries = tuple(prompt_snapshots)
    _check_snapshots(_ConnectorSnapshots(connector_dir, entries), update=update, refresh_from=refresh_from)


def _check_snapshots(snapshots: "_ConnectorSnapshots", *, update: bool, refresh_from: Path | None) -> None:
    if refresh_from is not None:
        _refresh_fixture(snapshots, _release_dir_in(refresh_from, snapshots))
        return
    _check_fixture(snapshots)
    release = snapshots.fixture_release_dir()
    if update:
        with _staging_folder(snapshots) as staging:
            _write_snapshots(snapshots, release, staging / snapshots.snapshots_dir)
            _replace_folders_from_staging(staging, snapshots, (snapshots.snapshots_dir,))
        return
    _compare_snapshots(snapshots, release)


@dataclass(frozen=True)
class _ConnectorSnapshots:
    """The connector card, sample selection, and paths used for snapshots.

    Raises:
        TimeFValidationError: If no samples are selected or a description is blank.
    """

    connector_dir: Path
    """The connector folder, which holds ``dataset.yaml`` and ``tests/``."""
    entries: tuple[PromptSnapshot, ...] | tuple[_RecordSnapshot, ...]

    def __post_init__(self) -> None:
        if not self.entries:
            raise TimeFValidationError(f"{self.connector_dir} lists no task or record for its snapshots")
        blank = [self._id(entry) for entry in self.entries if not entry.description.strip()]
        if blank:
            raise TimeFValidationError(f"the snapshot IDs {blank} of {self.connector_dir} need a description")

    @staticmethod
    def _id(entry: PromptSnapshot | _RecordSnapshot) -> int:
        return entry.record_id if isinstance(entry, _RecordSnapshot) else entry.task_id

    @property
    def records(self) -> bool:
        return isinstance(self.entries[0], _RecordSnapshot)

    @property
    def fixture_dir(self) -> str:
        return "record_fixture" if self.records else FIXTURE_DIR

    @property
    def snapshots_dir(self) -> str:
        return "record_snapshots" if self.records else SNAPSHOTS_DIR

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
        return self.release.dataset_id + ("-record-fixture" if self.records else FIXTURE_ID_SUFFIX)

    @property
    def sample_type(self) -> type[Task] | type[Record]:
        """The class used to look up selected IDs in the release."""
        return Record if self.records else Task

    @property
    def sample_ids(self) -> list[int]:
        """Task or record IDs, each once, in the order selected for review."""
        return list(dict.fromkeys(self._id(entry) for entry in self.entries))

    def fixture_release_dir(self) -> Path:
        """Return the folder of the saved fixture release.

        Raises:
            TimeFValidationError: If the folder does not hold exactly one release.
        """  # ruff: ignore[docstring-extraneous-exception] - raised by _only_release_dir
        return _only_release_dir(self.tests_dir / self.fixture_dir, self)


@dataclass(frozen=True)
class _SnapshotSample:
    """A selected task or record and its location in the connector's snapshots."""

    folder: str
    sample: Task | Record
    entry: PromptSnapshot | _RecordSnapshot
    dataset_label: str

    def check(self, root: Path, *, update: bool) -> None:
        """Render the sample under its original ID, which can differ from its fixture ID."""
        directory = root / self.folder
        if isinstance(self.entry, _RecordSnapshot) and isinstance(self.sample, Record):
            assert_record_snapshot(
                self.sample,
                directory,
                update=update,
                title=f"Record {self.entry.record_id}",
                dataset=self.dataset_label,
                description=self.entry.description,
            )
        elif isinstance(self.entry, PromptSnapshot) and isinstance(self.sample, Task):
            assert_prompt_snapshot(
                self.sample,
                self.entry.renderer,
                directory,
                update=update,
                title=f"Task {self.entry.task_id}",
                dataset=self.dataset_label,
                description=self.entry.description,
            )
        else:
            raise TimeFValidationError(f"Unexpected sample type for {self.folder} in {self.dataset_label}")


def _snapshot_samples(snapshots: _ConnectorSnapshots, release_dir: Path) -> Iterator[_SnapshotSample]:
    """Pair the fixture's samples with their original IDs while the reader is open."""
    release = snapshots.release
    ids = snapshots.sample_ids
    with TimeFReader(open_local_version(release_dir)) as reader:
        samples = reader.get_many(snapshots.sample_type, ids, parent=release, load=LoadPlan.ALL_EAGER)
        sample_by_id = dict(zip(ids, samples, strict=True))
        uses: Counter[str] = Counter()
        for entry in snapshots.entries:
            if isinstance(entry, _RecordSnapshot):
                folder = str(entry.record_id)
                sample = sample_by_id[entry.record_id]
            else:
                folder = f"{entry._renderer_folder}/{entry.task_id}"
                uses[folder] += 1
                if uses[folder] > 1:
                    folder = f"{folder}_{uses[folder]:02d}"
                sample = sample_by_id[entry.task_id]
            yield _SnapshotSample(folder, sample, entry, str(release))


def _compare_snapshots(snapshots: _ConnectorSnapshots, release_dir: Path) -> None:
    """Snapshots are compared with the renders for the selected IDs.

    Raises:
        AssertionError: If snapshots are missing, changed, or extra.
    """
    snapshot_dir = snapshots.tests_dir / snapshots.snapshots_dir
    failures = []
    expected = set()
    for item in _snapshot_samples(snapshots, release_dir):
        expected.add(item.folder)
        try:
            item.check(snapshot_dir, update=False)
        except AssertionError as failure:
            failures.append(str(failure))
    found = {
        path.relative_to(snapshot_dir).as_posix()
        for path in snapshot_dir.glob("*" if snapshots.records else "*/*")
        if path.is_dir()
    }
    if found - expected:
        failures.append(
            f"{snapshot_dir} holds snapshots that are not listed: {sorted(found - expected)}. "
            f"Run pytest with {UPDATE_FLAG} to remove them."
        )
    if failures:
        raise AssertionError("\n\n".join(failures))


def _refresh_fixture(snapshots: _ConnectorSnapshots, release_dir: Path) -> None:
    """The fixture and snapshots are rebuilt from the selected tasks or records.

    Selected records are copied in full. For tasks, values outside their scopes are masked.
    Both folders are replaced after the new fixture and snapshots are ready.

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
                staging / snapshots.fixture_dir,
                fixture,
                self_contained=True,
                optimize_for_small_release=True,
                # A single long recording is split so each file stays below the repository size limit.
                chunk_max_bytes=128 * 1024,
                row_group_target_bytes=128 * 1024,
                shard_target_bytes=256 * 1024,
            ) as writer:
                writer.write()
        _write_snapshots(
            snapshots, _only_release_dir(staging / snapshots.fixture_dir, snapshots), staging / snapshots.snapshots_dir
        )
        _replace_folders_from_staging(staging, snapshots, (snapshots.fixture_dir, snapshots.snapshots_dir))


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
    kind = "records" if snapshots.records else "tasks"
    return card.model_copy(
        update={
            "dataset_id": snapshots.fixture_dataset_id,
            "name": f"{card.name} (test fixture)",
            "description": f"The {kind} of {snapshots.release} that its snapshot test lists.",
            "parents": {FIXTURE_PARENT_ALIAS: snapshots.release},
        }
    )


def _check_fixture(snapshots: _ConnectorSnapshots) -> None:
    """Check that the fixture has its own ID, comes from the card's release, and holds exactly the listed samples.

    Raises:
        TimeFValidationError: If there is no fixture, or it has another ID, or its parent is another release
            than the card's, or its samples differ from the selection. The message names the flag that
            refreshes the fixture.
    """
    hint = _refresh_hint(snapshots)
    release = snapshots.release
    with TimeFReader(open_local_version(snapshots.fixture_release_dir())) as reader:
        fixture_id = reader.metadata.dataset_id
        if fixture_id != snapshots.fixture_dataset_id:
            raise TimeFValidationError(
                f"the fixture of {release.dataset_id} is {fixture_id}, not {snapshots.fixture_dataset_id}; {hint}"
            )
        fixture_parents = {alias: str(ref) for alias, ref in reader.metadata.parents.items()}
        if fixture_parents != {FIXTURE_PARENT_ALIAS: str(release)}:
            raise TimeFValidationError(
                f"the fixture of {release.dataset_id} comes from {fixture_parents}, but the card is {release}; {hint}"
            )
        try:
            reader.get_many(snapshots.sample_type, snapshots.sample_ids, parent=release)
        except TimeFNotFoundError as error:
            raise TimeFValidationError(
                f"the fixture of {release.dataset_id} lacks a listed task or record: {error}; {hint}"
            ) from error
        fixture_count = len(reader.record_ids()) if snapshots.records else reader.read_task_table().num_rows
    if fixture_count != len(snapshots.sample_ids):
        raise TimeFValidationError(
            f"the fixture of {release.dataset_id} holds {fixture_count} samples, but "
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
        destination = snapshots.tests_dir / name
        if destination.exists():
            shutil.rmtree(destination)
        (staging / name).rename(destination)


def _write_snapshots(snapshots: _ConnectorSnapshots, release_dir: Path, target: Path) -> None:
    """Write each listed snapshot, from the release, into ``target``."""
    for item in _snapshot_samples(snapshots, release_dir):
        item.check(target, update=True)


def _refresh_hint(snapshots: _ConnectorSnapshots) -> str:
    """Return the instruction to freeze the fixture again, for an error message."""
    return f"run the snapshot test of {snapshots.connector_dir} with {REFRESH_FLAG}"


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
