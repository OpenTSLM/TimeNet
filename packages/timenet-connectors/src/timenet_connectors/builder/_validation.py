"""Select connectors and run their checks for the build CLI."""

from dataclasses import dataclass
from difflib import get_close_matches
import json
from pathlib import Path
import subprocess  # ruff: ignore[suspicious-subprocess-import] - fixed arguments, no shell
from tempfile import TemporaryDirectory

from uv import find_uv_bin

from timenet.errors import TimeFValidationError, TimeNetIsolationError
from timenet_connectors import datasets
from timenet_connectors.discovery import find_card_paths, iter_declared_cards


@dataclass(frozen=True)
class CheckResult:
    """Exit codes for the two tools, with None for a tool that could not start."""

    pytest: int | None
    ty: int | None
    environment_error: str | None = None

    @property
    def failed(self) -> bool:
        """Whether either tool failed or could not start."""
        return self.pytest != 0 or self.ty != 0


def select_connectors(dataset_ids: list[str] | None, datasets_dirs: list[Path] | None) -> list[tuple[str, Path]]:
    """Find connectors with tests, optionally using their declared IDs in request order.

    Returns:
        The connector names and their directories.

    Raises:
        TimeFValidationError: If no connectors are found or a requested ID cannot be selected.
    """
    roots = datasets_dirs or [Path(datasets.__path__[0])]
    if dataset_ids:
        return _select_by_id(dataset_ids, roots)
    connectors = [
        (str(card_path.parent.relative_to(root)), card_path.parent)
        for root in roots
        for card_path in find_card_paths(root)
        if (card_path.parent / "tests").is_dir()
    ]
    if not connectors:
        raise TimeFValidationError(f"found no connectors with a tests directory under {', '.join(map(str, roots))}")
    return connectors


def _select_by_id(dataset_ids: list[str], roots: list[Path]) -> list[tuple[str, Path]]:
    directories_by_id: dict[str, set[Path]] = {}
    for root in dict.fromkeys(path.resolve() for path in roots):
        for dataset_id, card_path in iter_declared_cards(root):
            directories_by_id.setdefault(dataset_id, set()).add(card_path.parent.resolve())

    selected = []
    for dataset_id in dict.fromkeys(dataset_ids):
        matches = directories_by_id.get(dataset_id)
        if not matches:
            candidates = [
                name
                for name, paths in directories_by_id.items()
                if len(paths) == 1 and (next(iter(paths)) / "tests").is_dir()
            ]
            suggestions = get_close_matches(dataset_id, candidates, n=1, cutoff=0.8)
            hint = f"Did you mean {suggestions[0]!r}?" if suggestions else f"Searched {', '.join(map(str, roots))}."
            raise TimeFValidationError(f"Unknown dataset ID {dataset_id!r}. {hint}")
        if len(matches) > 1:
            directories = ", ".join(map(str, sorted(matches)))
            raise TimeFValidationError(f"Ambiguous dataset ID {dataset_id!r} matches {directories}.")
        (directory,) = matches
        if not (directory / "tests").is_dir():
            raise TimeFValidationError(f"Dataset {dataset_id!r} has no tests directory at {directory / 'tests'}.")
        selected.append((dataset_id, directory))
    return selected


def find_check_uv() -> str:
    """Find the uv executable for connector checks.

    Returns:
        The path to the uv executable.

    Raises:
        TimeNetIsolationError: If the uv executable is missing.
    """
    try:
        return find_uv_bin()
    except FileNotFoundError as exc:
        raise TimeNetIsolationError("cannot run connector checks: no uv executable found.") from exc


def run_connector_checks(uv: str, connector_dir: Path) -> CheckResult:
    """Run both tools with one uv environment and read the helper's results."""
    command = [uv, "run"]
    if (requirements := connector_dir / "requirements.txt").is_file():
        command += ["--with-requirements", str(requirements)]

    with TemporaryDirectory() as temp_dir:
        result_file = Path(temp_dir) / "checks.json"
        helper = Path(__file__).with_name("_check_runner.py")
        try:
            # Only the helper writes results. uv and the tools keep their usual output streams.
            # ruff: ignore[subprocess-without-shell-equals-true]
            process = subprocess.run(
                [*command, "python", str(helper), str(connector_dir), str(result_file)], check=False
            )
        except OSError as exc:
            return CheckResult(None, None, f"Could not launch uv: {exc}")
        # A completed helper returns zero even if a tool failed. Only its result file carries
        # the individual tool statuses.
        if process.returncode:
            return CheckResult(None, None, f"uv could not complete the check runner (exit {process.returncode}).")
        try:
            tests, types = json.loads(result_file.read_text(encoding="utf-8"))
        except (OSError, ValueError, TypeError) as exc:
            return CheckResult(None, None, f"Could not read the connector check results: {exc}")
    error = "Could not launch all check tools." if tests is None or types is None else None
    return CheckResult(tests, types, error)
