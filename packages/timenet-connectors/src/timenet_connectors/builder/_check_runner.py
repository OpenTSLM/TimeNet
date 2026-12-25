"""Run connector checks inside the environment prepared by uv."""

import json
from pathlib import Path
import shutil
import subprocess  # ruff: ignore[suspicious-subprocess-import] - fixed commands, no shell
import sys


def main(connector_dir: Path, result_file: Path) -> None:
    """Run both checks and write their exit codes separately from their output."""
    pytest = shutil.which("pytest")
    ty = shutil.which("ty")
    if pytest is None or ty is None:
        missing = [tool for tool, executable in (("pytest", pytest), ("ty", ty)) if executable is None]
        sys.exit(f"Missing check executables: {', '.join(missing)}")

    results = []
    for command in (
        [pytest, str(connector_dir / "tests"), "-q"],
        [ty, "check", str(connector_dir)],
    ):
        try:
            # ruff: ignore[subprocess-without-shell-equals-true]
            status = subprocess.run(command, check=False).returncode
        except OSError as exc:
            print(f"Could not start {Path(command[0]).name}: {exc}", file=sys.stderr)
            status = None
        results.append(status)
    pending = result_file.with_suffix(".tmp")
    pending.write_text(json.dumps(results), encoding="utf-8")
    pending.replace(result_file)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
