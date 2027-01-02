"""Exercise the pull request workflow without contacting GitHub."""

from itertools import product
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
from unittest.mock import MagicMock, Mock

import pytest
import yaml


_GITHUB = Path(__file__).resolve().parents[1]
_REPORT = _GITHUB / "scripts" / "ci_report.py"
_MARKER = "<!-- timenet-ci-report -->"
_HEAD = "a" * 40


@pytest.fixture(scope="module")
def jobs():
    workflow = _GITHUB / "workflows" / "pre-commit-hooks.yaml"
    return yaml.safe_load(workflow.read_text(encoding="utf-8"))["jobs"]


def test_workspace_installs_preserve_the_committed_lockfile(jobs):
    for name in ("quick", "tests", "tests_min"):
        install = next(step for step in jobs[name]["steps"] if step["name"] == "Install dependencies")
        assert install["run"] == "UV_LOCKED=1 make sync", name


def test_reporting_cannot_block_the_required_check(jobs):
    check = jobs["check"]
    assert set(check["needs"]) == {"quick", "tests", "tests_min"}
    assert check["permissions"] == {}
    assert all("uses" not in step for step in check["steps"])
    summary = next(step for step in check["steps"] if step["name"] == "Summarize checks")
    assert summary["continue-on-error"] is True
    report = jobs["report"]
    assert report["continue-on-error"] is True
    assert "github.event.pull_request.head.repo.full_name == github.repository" in report["if"]
    checkout = next(step for step in report["steps"] if step.get("uses", "").startswith("actions/checkout@"))
    assert checkout["with"]["ref"] == "refs/heads/${{ github.event.repository.default_branch }}"
    update = next(step["run"] for step in report["steps"] if "ci_report.py" in step.get("run", ""))
    assert "--locked" in update.split()


@pytest.fixture
def bash():
    bash = shutil.which("bash")
    if bash is None:
        pytest.skip("The GitHub Actions runner uses Bash")
    return bash


def test_verdict_requires_all_three_jobs_to_succeed(jobs, tmp_path, bash):
    script = next(step["run"] for step in jobs["check"]["steps"] if step["name"] == "Verdict")
    for results in product(("success", "failure", "cancelled", "skipped", ""), repeat=3):
        env = dict(zip(("QUICK", "TESTS", "TESTS_MIN"), results, strict=True))
        verdict = subprocess.run([bash, "-e", "-c", script], cwd=tmp_path, env=env, capture_output=True, check=False)
        assert verdict.returncode == (0 if results == ("success",) * 3 else 1), results


def test_summary_distinguishes_failed_checks_from_skips(jobs, tmp_path, bash):
    script = next(step["run"] for step in jobs["check"]["steps"] if step["name"] == "Summarize checks")
    summary = tmp_path / "summary.md"
    env = {
        "GITHUB_STEP_SUMMARY": str(summary),
        "QUICK": "failure",
        "TESTS": "skipped",
        "TESTS_MIN": "skipped",
        "LINT": "failure",
        "UNIT": "success",
    }
    subprocess.run([bash, "-e", "-c", script], cwd=tmp_path, env=env, check=True)
    text = summary.read_text(encoding="utf-8")
    assert "| Failed | `make check-ci` |" in text
    assert "| Passed | `make test-unit` |" in text
    assert "| Did not run | `make test-connectors` |" in text
    assert text.count("| Did not run |") == 4


@pytest.fixture
def pull(monkeypatch):
    github = MagicMock()
    monkeypatch.setitem(sys.modules, "github", github)
    pull = github.Github.return_value.__enter__.return_value.get_repo.return_value.get_pull.return_value
    pull.head.sha = _HEAD
    pull.get_issue_comments.return_value = []
    for key, value in {
        "GITHUB_SERVER_URL": "https://github.com",
        "GITHUB_REPOSITORY": "example/project",
        "GITHUB_RUN_ID": "42",
        "GITHUB_RUN_NUMBER": "7",
        "GITHUB_TOKEN": "unused",
        "PR": "9",
        "HEAD_SHA": _HEAD,
        "QUICK": "success",
        "TESTS": "success",
        "TESTS_MIN": "success",
    }.items():
        monkeypatch.setenv(key, value)
    return pull


def test_first_success_leaves_no_comment(pull):
    runpy.run_path(str(_REPORT), run_name="__main__")
    pull.create_issue_comment.assert_not_called()


def test_failure_creates_a_comment_without_editing_other_authors(pull, monkeypatch):
    monkeypatch.setenv("TESTS", "failure")
    comments = [
        Mock(body=_MARKER, user=Mock(type="User", login="contributor")),
        Mock(body=_MARKER, user=Mock(type="Bot", login="other[bot]")),
        Mock(body="Another report", user=Mock(type="Bot", login="github-actions[bot]")),
    ]
    pull.get_issue_comments.return_value = comments
    runpy.run_path(str(_REPORT), run_name="__main__")
    for comment in comments:
        comment.edit.assert_not_called()
    pull.create_issue_comment.assert_called_once()
    body = pull.create_issue_comment.call_args.args[0]
    assert body.startswith(_MARKER)
    assert "CI checks failed" in body
    assert "make test-connectors" in body


def test_recovery_updates_the_marked_actions_comment(pull):
    comment = Mock(body=_MARKER + "\nPrevious failure", user=Mock(type="Bot", login="github-actions[bot]"))
    pull.get_issue_comments.return_value = [comment]
    runpy.run_path(str(_REPORT), run_name="__main__")
    pull.create_issue_comment.assert_not_called()
    comment.edit.assert_called_once()
    assert "CI checks passed" in comment.edit.call_args.args[0]


def test_rerun_for_an_old_commit_does_not_post_or_edit(pull, monkeypatch):
    monkeypatch.setenv("QUICK", "failure")
    pull.head.sha = "b" * 40
    runpy.run_path(str(_REPORT), run_name="__main__")
    pull.get_issue_comments.assert_not_called()
    pull.create_issue_comment.assert_not_called()
