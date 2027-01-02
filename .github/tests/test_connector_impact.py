from pathlib import Path
import shutil
import subprocess
import sys

import pytest
import yaml


_GITHUB = Path(__file__).resolve().parents[1]
_SCRIPT = _GITHUB / "scripts" / "connector_impact.py"
_ROOT = Path("packages/timenet-connectors/src/timenet_connectors/datasets")


class _Repo:
    def __init__(self, path: Path) -> None:
        self.path = path

    def initialize(self) -> None:
        self.git("init", "--initial-branch=main")
        self.git("config", "user.name", "Impact tests")
        self.git("config", "user.email", "impact@example.test")
        self.git("config", "commit.gpgsign", "false")
        self.git("config", "core.hooksPath", str(self.path / "empty-hooks"))

    def git(self, *args: str) -> str:
        return subprocess.check_output(
            ["git", *args],  # ruff: ignore[start-process-with-partial-path] - Git is resolved on PATH
            cwd=self.path,
            stderr=subprocess.PIPE,
            text=True,
        ).strip()

    def write(self, path: str | Path, text: str) -> None:
        target = self.path / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")

    def connector(self, folder: str, dataset_id: str | None = None, parents: str = "") -> Path:
        root = _ROOT / folder
        self.write(root / "dataset.yaml", f"dataset_id: {dataset_id or folder}\n{parents}")
        self.write(root / "connector.py", "# connector\n")
        return root

    def commit(self) -> str:
        # Include every fixture even if a contributor's global ignore file matches it.
        self.git("add", "--force", "--all")
        self.git("commit", "-m", "Fixture change")
        return self.git("rev-parse", "HEAD")

    def report(self, base: str, *args: str) -> str:
        result = subprocess.run(
            [sys.executable, str(_SCRIPT), f"--base={base}", *args],
            cwd=self.path,
            check=True,
            capture_output=True,
            text=True,
        )
        assert result.stderr == ""
        assert "Advisory only. CI coverage is unchanged." in result.stdout
        return result.stdout


@pytest.fixture
def repo(tmp_path: Path) -> _Repo:
    repo = _Repo(tmp_path)
    repo.initialize()
    return repo


def test_transitive_cards_and_imports_from_committed_trees(repo: _Repo) -> None:
    arf = repo.connector("datadog/arf_bench", "datadog/arf-bench")
    charts = repo.connector("datadog/arf_charts", "datadog/arf-charts")
    qa = repo.connector("questions/qa", parents="parents:\n  charts: datadog/arf-charts@1.2.3\n")
    repo.connector(
        "questions/followup",
        parents="parents:\n  questions: {dataset_id: questions/qa, version: 1.0.0}\n",
    )
    tests = repo.connector("questions/test_consumer", "questions/test-consumer")
    repo.connector("other/independent")
    # These imports must be parsed without executing the files or importing connectors.
    repo.write(charts / "connector.py", "import timenet_connectors.datasets.datadog.arf_bench.connector\n")
    repo.write(tests / "tests/test_import.py", "from ... import qa\n")
    base = repo.commit()
    repo.write(arf / "connector.py", "raise RuntimeError('must never execute')\n")
    head = repo.commit()
    (repo.path / qa / "dataset.yaml").unlink()
    repo.write(arf / "connector.py", "invalid uncommitted Python !\n")
    output = repo.report(base, "--head", head)
    assert "Direct changes\n- datadog/arf-bench\n" in output
    assert "- datadog/arf-charts (imports datadog/arf-bench)" in output
    assert "- questions/qa (declares parent datadog/arf-charts)" in output
    assert "- questions/followup (declares parent questions/qa)" in output
    assert "- questions/test-consumer (imports questions/qa)" in output
    assert "Recommended connectors: 5 of 6." in output


def test_flat_and_nested_connectors_use_ids_from_their_cards(repo: _Repo) -> None:
    source = repo.connector("org/source")
    flat = repo.connector("flat_module", "org/flat")
    child = repo.connector("org/child")
    repo.connector("other/independent")
    repo.write(flat / "connector.py", "from timenet_connectors.datasets.org import source\n")
    repo.write(child / "connector.py", "from timenet_connectors.datasets import flat_module\n")
    base = repo.commit()
    repo.write(source / "connector.py", "SERIES = 1\n")
    changed = repo.commit()
    output = repo.report(base)
    assert "- org/flat (imports org/source)" in output
    assert "- org/child (imports org/flat)" in output
    assert "Recommended connectors: 3 of 4." in output

    repo.write(flat / "requirements.txt", "numpy\n")
    repo.commit()
    output = repo.report(changed)
    assert "Direct changes\n- org/flat\n" in output
    assert "Recommended connectors: 2 of 4." in output


def test_overlapping_connector_folders_recommend_the_full_suite(repo: _Repo) -> None:
    repo.connector("org/source")
    base = repo.commit()
    repo.connector("org", "other/flat")
    repo.commit()
    output = repo.report(base)
    assert "full connector suite" in output
    assert "overlapping connector folders" in output


@pytest.mark.parametrize(
    "statement", ["from timenet_connectors.datasets import org", "import timenet_connectors.datasets.org as org"]
)
def test_organization_reexports_cannot_hide_a_dependency(repo: _Repo, statement: str) -> None:
    source = repo.connector("org/source")
    repo.write(source / "connector.py", "SERIES = 1\n")
    repo.write(_ROOT / "org/__init__.py", "from .source.connector import SERIES as SERIES\n")
    consumer = repo.connector("other/consumer")
    repo.write(consumer / "connector.py", f"{statement}\nVALUE = org.SERIES\n")
    base = repo.commit()
    repo.write(source / "connector.py", "SERIES = 2\n")
    repo.commit()
    assert "full connector suite (2 of 2)" in repo.report(base)


def test_moving_a_file_changes_both_connectors(repo: _Repo) -> None:
    first = repo.connector("acme/first")
    second = repo.connector("acme/second")
    repo.connector("acme/untouched")
    repo.git("config", "diff.renames", "true")
    repo.write(first / "shared.py", "NAME = 'shared'\n")
    base = repo.commit()
    repo.git("mv", str(first / "shared.py"), str(second / "shared.py"))
    repo.commit()
    output = repo.report(base)
    assert "Direct changes\n- acme/first\n- acme/second\n" in output
    assert "Recommended connectors: 2 of 3." in output


def test_move_removal_and_id_change_preserve_old_dependency_edges(repo: _Repo) -> None:
    moved = repo.connector("org/old_dir", "org/moved")
    removed = repo.connector("org/removed")
    renamed = repo.connector("org/id_change", "org/old-id")
    consumer = repo.connector(
        "org/consumer",
        parents="parents:\n  parent: org/old-id@1.0.0\n",
    )
    repo.write(consumer / "connector.py", "from ..removed import connector\n")
    base = repo.commit()
    repo.git("mv", str(moved), str(_ROOT / "org/new_dir"))
    shutil.rmtree(repo.path / removed)
    repo.write(renamed / "dataset.yaml", "dataset_id: org/new-id\n")
    repo.write(consumer / "connector.py", "# stale import removed\n")
    new_child = repo.connector("org/new", parents="parents:\n  upstream: org/new-id@1.0.0\n")
    # A cycle should terminate and report each connector once.
    repo.write(renamed / "connector.py", "from ..new import connector\n")
    repo.write(new_child / "connector.py", "from ..id_change import connector\n")
    repo.commit()
    output = repo.report(base)
    assert "Direct changes\n- org/consumer\n- org/moved\n- org/new\n- org/new-id\n" in output
    assert "Removed IDs\n- org/old-id\n- org/removed\n" in output
    assert "Recommended connectors: 4 of 4." in output

    # Against an earlier head, a connector dependent on a removed ID remains a
    # recommendation even when the import cannot resolve in the new tree.
    repo.git("reset", "--hard", base)
    shutil.rmtree(repo.path / removed)
    repo.commit()
    output = repo.report(base)
    assert "- org/consumer (imports org/removed)" in output
    assert "Recommended connectors: 1 of 3." in output


def test_old_parent_edge_reaches_surviving_dependents(repo: _Repo) -> None:
    source = repo.connector("org/source", "org/old")
    repo.connector("org/child", parents="parents:\n  source: org/old@1.0.0\n")
    base = repo.commit()
    repo.write(source / "dataset.yaml", "dataset_id: org/new\n")
    repo.commit()
    output = repo.report(base)
    assert "Direct changes\n- org/new\n" in output
    assert "Removed IDs\n- org/old\n" in output
    assert "- org/child (declares parent org/old)" in output


def test_test_only_and_docs_only_changes(repo: _Repo) -> None:
    root = repo.connector("org/upstream")
    repo.connector("org/child", parents="parents:\n  source: org/upstream@1.0.0\n")
    base = repo.commit()
    repo.write(root / "README.md", "Connector documentation.\n")
    repo.write(root / "docs/examples.md", "Connector examples.\n")
    repo.write("packages/timenet/README.md", "Core documentation.\n")
    repo.write("docs/connectors.md", "More documentation.\n")
    repo.write(".agents/skills/add-dataset-connector/SKILL.md", "Connector guide.\n")
    docs = repo.commit()
    assert "Recommended connectors: 0 of 2." in repo.report(base)
    repo.write(root / "tests/prompt_snapshots/task/prompt.md", "Stored test prompt.\n")
    repo.write(root / "tests/test_connector.py", "import pytest\n")
    repo.commit()
    output = repo.report(docs)
    assert "Direct changes\n- org/upstream\n" in output
    assert "Affected dependents\n- None\n" in output
    assert "Recommended connectors: 1 of 2." in output


@pytest.mark.parametrize(
    "statement",
    ["from timenet_connectors.datasets.org.source.tests.release import ROWS", "from ...source.tests import release"],
)
def test_only_changes_to_imported_test_helpers_reach_other_connectors(repo: _Repo, statement: str) -> None:
    source = repo.connector("org/source")
    charts = repo.connector("org/charts")
    repo.connector("org/child", parents="parents:\n  source: org/source@1.0.0\n")
    repo.write(source / "tests/release.py", "ROWS = 1\n")
    repo.write(charts / "tests/test_connector.py", f"{statement}\n")
    repo.write(charts / "connector.py", "from ..source import connector\n")
    base = repo.commit()
    repo.write(source / "tests/test_connector.py", "from .release import ROWS\n")
    tests = repo.commit()
    assert "Recommended connectors: 1 of 3." in repo.report(base)

    repo.git("mv", str(source / "tests/release.py"), str(source / "tests/helpers.py"))
    repo.write(source / "tests/test_connector.py", "from .helpers import ROWS\n")
    repo.commit()
    output = repo.report(tests)
    assert "Direct changes\n- org/source\n" in output
    assert "- org/charts (imports org/source)" in output
    assert "Recommended connectors: 2 of 3." in output


def test_shared_helper_reexported_by_the_test_package(repo: _Repo) -> None:
    source = repo.connector("org/source")
    charts = repo.connector("org/charts")
    repo.write(source / "tests/release.py", "ROWS = 1\n")
    repo.write(source / "tests/__init__.py", "from .release import ROWS as ROWS\n")
    repo.write(charts / "tests/test_connector.py", "from ...source.tests import ROWS\n")
    base = repo.commit()
    repo.write(source / "tests/release.py", "ROWS = 2\n")
    repo.commit()
    assert "- org/charts (imports org/source)" in repo.report(base)


def test_first_connector_in_a_new_organization(repo: _Repo) -> None:
    repo.connector("other/existing")
    base = repo.commit()
    repo.connector("new_org/dataset", "new-org/dataset")
    marker = _ROOT / "new_org/__init__.py"
    repo.write(marker, '"""Datasets published by the new organization."""\n')
    added = repo.commit()
    output = repo.report(base)
    assert "Direct changes\n- new-org/dataset\n" in output
    assert "Recommended connectors: 1 of 2." in output

    repo.write(marker, "import os\n")
    repo.commit()
    assert "full connector suite" in repo.report(base)
    assert "full connector suite" in repo.report(added)

    repo.git("rm", "-r", str(marker.parent))
    repo.commit()
    removed = repo.report(added)
    assert "Removed IDs\n- new-org/dataset\n" in removed
    assert "Recommended connectors: 0 of 1." in removed


@pytest.mark.parametrize(
    ("path", "reason"),
    [
        ("packages/timenet/src/timenet/reader.py", "TimeNet core changed."),
        ("packages/timenet-connectors/src/timenet_connectors/discovery.py", "Shared connector code"),
        (str(_ROOT / "org/__init__.py"), "A dataset path is shared"),
        (str(_ROOT / "org/no_card/connector.py"), "has no identifiable connector"),
        ("uv.lock", "Workspace dependencies"),
        (".github/workflows/test.yml", "CI or shared test configuration"),
        ("unknown/path.txt", "A changed path could not be classified."),
    ],
)
def test_full_suite_for_broad_or_unknown_changes(repo: _Repo, path: str, reason: str) -> None:
    repo.connector("org/source")
    base = repo.commit()
    repo.write(path, "change\n")
    repo.commit()
    output = repo.report(base)
    assert "Recommendation: full connector suite (1 of 1)." in output
    assert reason in output


def test_explicit_card_values_override_yaml_merge_defaults(repo: _Repo) -> None:
    source = repo.connector("org/source")
    repo.connector("org/other")
    base = repo.commit()
    repo.write(source / "dataset.yaml", "<<: {name: Default}\ndataset_id: org/source\nname: Source\n")
    repo.commit()
    assert "Recommended connectors: 1 of 2." in repo.report(base)


@pytest.mark.parametrize(
    ("card", "reason"),
    [
        ("dataset_id: [broken", "could not be parsed"),
        ("dataset_id: org/source\n!!seq key: value\n", "could not be parsed"),
        ("dataset_id: org/other\ndataset_id: org/source\n", "duplicate keys"),
        ("<<: {dataset_id: org/other, dataset_id: org/source}\n", "duplicate keys"),
        ("dataset_id: org/other\n", "duplicate dataset IDs"),
        ("dataset_id: org/source\nparents: {alias: org/other}\n", "invalid parent version"),
        ("dataset_id: '[click](https://example.test)'\n", "missing a valid dataset ID"),
    ],
)
def test_malformed_cards_never_expose_yaml_in_summary(repo: _Repo, card: str, reason: str) -> None:
    source = repo.connector("org/source")
    repo.connector("org/other")
    base = repo.commit()
    repo.write(source / "dataset.yaml", card)
    repo.commit()
    output = repo.report(base, "--markdown")
    assert output.startswith("## Connector impact\n")
    assert "full connector suite (total unknown)" in output
    assert reason in output
    assert "example.test" not in output


def test_git_symlink_and_binary_python_are_conservative(repo: _Repo) -> None:
    source = repo.connector("org/source")
    base = repo.commit()
    (repo.path / source / "dataset.yaml").unlink()
    (repo.path / source / "dataset.yaml").symlink_to("/nonexistent")
    repo.commit()
    assert "not a regular Git file" in repo.report(base)
    repo.git("reset", "--hard", base)
    (repo.path / source / "connector.py").write_bytes(b"\x00\xff\x00")
    repo.commit()
    output = repo.report(base)
    assert "full connector suite (1 of 1)" in output
    assert "Python file could not be parsed" in output


def test_markdown_and_weird_git_paths(repo: _Repo) -> None:
    source = repo.connector("org/source", "_org/_source_")
    base = repo.commit()
    (repo.path / source / "é\n## <test>\t`file`").write_bytes(b"\x00\xff")
    repo.commit()
    output = repo.report(base, "--markdown")
    assert "### Direct changes\n- `_org/_source_`\n" in output
    assert "Recommended connectors: 1 of 1." in output
    assert "<test>" not in output
    assert output == repo.report(base, "--markdown")


def test_report_is_the_same_in_a_subdirectory(repo: _Repo) -> None:
    repo.git("config", "diff.relative", "true")
    source = repo.connector("org/source")
    repo.connector("org/other")
    base = repo.commit()
    repo.write(source / "connector.py", "SERIES = 1\n")
    repo.commit()
    output = repo.report(base)
    assert "Recommended connectors: 1 of 2." in output
    assert _Repo(repo.path / "packages").report(base) == output


def test_stacked_base_and_diverged_history(repo: _Repo) -> None:
    first = repo.connector("org/first")
    second = repo.connector("org/second")
    initial = repo.commit()
    repo.git("checkout", "-b", "lower")
    repo.write(first / "connector.py", "# lower PR\n")
    lower = repo.commit()
    repo.git("checkout", "-b", "upper")
    repo.write(second / "connector.py", "# upper PR\n")
    head = repo.commit()
    repo.git("checkout", "lower")
    repo.write("Makefile", "# later work on lower branch\n")
    repo.commit()

    assert "Recommended connectors: 2 of 2." in repo.report(initial, "--head", head)
    output = repo.report("lower", "--head", head)
    assert "Direct changes\n- org/second\n" in output
    assert "Recommended connectors: 1 of 2." in output
    assert "Recommended connectors: 0 of 2." in repo.report(lower, "--head", lower)


def test_quick_job_uses_the_pr_base_without_gating_checks() -> None:
    workflow = yaml.safe_load((_GITHUB / "workflows/pre-commit-hooks.yaml").read_text(encoding="utf-8"))
    steps = workflow["jobs"]["quick"]["steps"]
    checkout = next(step for step in steps if step.get("uses", "").startswith("actions/checkout@"))
    depth = checkout.get("with", {}).get("fetch-depth", 1)
    assert depth == 0 or depth >= 2  # The merge commit alone cannot identify its base.
    report = next(step for step in steps if "connector_impact.py" in step.get("run", ""))
    assert report["continue-on-error"] is True
    assert report["env"]["BASE_SHA"] == "${{ github.event.pull_request.base.sha }}"
    assert '--base "$BASE_SHA"' in report["run"]
    assert '"$GITHUB_STEP_SUMMARY"' in report["run"]


def test_depth_two_merge_and_missing_history(tmp_path: Path) -> None:
    origin_dir = tmp_path / "origin"
    origin_dir.mkdir()
    origin = _Repo(origin_dir)
    origin.initialize()
    source = origin.connector("org/source")
    initial = origin.commit()
    origin.git("checkout", "-b", "pr")
    origin.write(source / "connector.py", "# PR work\n")
    origin.commit()
    origin.git("checkout", "main")
    origin.write("docs/connectors.md", "# Base work\n")
    base = origin.commit()
    origin.git("merge", "--no-ff", "pr", "-m", "Simulated CI merge commit")
    clone_dir = tmp_path / "checkout"
    origin.git("clone", "--depth=2", origin_dir.as_uri(), str(clone_dir))
    shallow = _Repo(clone_dir)
    assert "Recommended connectors: 1 of 1." in shallow.report(base)
    for ref in (initial, "--help", "<missing>"):
        output = shallow.report(ref)
        assert "full connector suite (1 of 1)" in output
        assert "checkout depth" in output
        assert "<missing>" not in output
    output = shallow.report(base, "--head", "missing-head")
    assert "full connector suite (total unknown)" in output


def test_unresolved_connector_import_recommends_full_suite(repo: _Repo) -> None:
    root = repo.connector("org/source")
    base = repo.commit()
    repo.write(root / "connector.py", "from ..unknown import connector\n")
    repo.commit()
    output = repo.report(base)
    assert "full connector suite (1 of 1)" in output
    assert "static import under the datasets package has no identifiable connector" in output


@pytest.mark.parametrize("folder", ["org/source", "flat_source"])
def test_card_removal_leaving_orphaned_source_recommends_full_suite(repo: _Repo, folder: str) -> None:
    root = repo.connector(folder, "org/source")
    repo.connector("org/remaining")
    base = repo.commit()
    (repo.path / root / "dataset.yaml").unlink()
    repo.commit()
    output = repo.report(base)
    assert "Removed IDs\n- org/source\n" in output
    assert "full connector suite (1 of 1)" in output
    assert "former connector folder still has files but no dataset card" in output
