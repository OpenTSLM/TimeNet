# /// script
# requires-python = ">=3.11"
# dependencies = ["PyGithub>=2.9"]
#
# [tool.ty.rules]
# unresolved-import = "ignore"
# ///
"""Upsert the single sticky CI comment on a pull request.

The ``report`` job in ``.github/workflows/pre-commit-hooks.yaml`` runs this script from the
default branch and passes the tier results through the environment.

The script looks for :data:`MARKER` in comments from the GitHub Actions bot. A failure opens a
comment if none exists. Later runs edit that comment in place.

After changing inline dependencies, run ``uv lock --script .github/scripts/ci_report.py``
and commit the adjacent lockfile.
"""

from __future__ import annotations

import os

from github import Auth, Github


MARKER = "<!-- timenet-ci-report -->"
"""Hidden marker that identifies our comment among all the comments on a PR."""

_LABELS = {"success": "✅ Passed", "failure": "❌ Failed", "cancelled": "Cancelled"}

_REPRODUCE = """```bash
UV_PYTHON=3.13 UV_LOCKED=1 make sync
make check-ci   # the hooks, plus ty on 3.13 and 3.11
make test-unit  # the quick job's tests
UV_PYTHON=3.13 make test
make test-connectors
make license-check
UV_PYTHON=3.11 UV_LOCKED=1 make sync test
```"""


def _label(result: str) -> str:
    """Render one job result as a table cell.

    Args:
        result: A GitHub job result (``success``, ``failure``, ``cancelled``, ``skipped``).

    Returns:
        The human-readable status, defaulting to "did not run" for unknown or skipped results.
    """
    return _LABELS.get(result, "⏭️ Did not run")


def render(results: dict[str, str], head_sha: str, run_url: str, run_number: str) -> str:
    """Render the report body.

    Args:
        results: Ordered mapping of display name to GitHub job result.
        head_sha: Head commit of the pull request.
        run_url: Link to the workflow run.
        run_number: The run's display number.

    Returns:
        The Markdown body, marker included.
    """
    failed = any(result != "success" for result in results.values())
    rows = "\n".join(f"| {name} | {_label(result)} |" for name, result in results.items())
    detail = f"\nFull output is in the [job logs]({run_url}). Reproduce locally:\n\n{_REPRODUCE}\n" if failed else ""
    return (
        f"{MARKER}\n"
        f"## {'⚠️ CI checks failed' if failed else '✅ CI checks passed'}\n\n"
        f"| Check | Status |\n| --- | --- |\n{rows}\n"
        f"{detail}\n"
        f"<sub>Updated for `{head_sha[:7]}` · [run #{run_number}]({run_url})</sub>\n"
    )


def main() -> None:
    """Render the report and update the sticky PR comment."""
    env = os.environ
    run_url = f"{env['GITHUB_SERVER_URL']}/{env['GITHUB_REPOSITORY']}/actions/runs/{env['GITHUB_RUN_ID']}"

    results = {
        "Quick checks": env["QUICK"],
        "Tests (Python 3.13)": env["TESTS"],
        "Tests (Python 3.11)": env["TESTS_MIN"],
    }
    body = render(results, env["HEAD_SHA"], run_url, env["GITHUB_RUN_NUMBER"])

    with Github(auth=Auth.Token(env["GITHUB_TOKEN"])) as github:
        # Go through the pull request, not get_issue(): fetching the issue object needs an `issues`
        # permission, while the workflow only grants `pull-requests: write`.
        pull = github.get_repo(env["GITHUB_REPOSITORY"]).get_pull(int(env["PR"]))
        # A rerun keeps the original event, even after the contributor pushes a new commit.
        if pull.head.sha != env["HEAD_SHA"]:
            return
        for comment in pull.get_issue_comments():
            if not comment.body.startswith(MARKER):
                continue
            author = comment.user
            if author is not None and author.type == "Bot" and author.login == "github-actions[bot]":
                comment.edit(body)
                return
        if any(result != "success" for result in results.values()):
            pull.create_issue_comment(body)


if __name__ == "__main__":
    main()
