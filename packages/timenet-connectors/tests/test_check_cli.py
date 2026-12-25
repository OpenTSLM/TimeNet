import shlex
import subprocess

import pytest
from typer.testing import CliRunner

from timenet.errors import ConnectorCardWarning
from timenet_connectors.builder import cli
from timenet_connectors.builder.cli import app


runner = CliRunner()


@pytest.fixture(autouse=True)
def _fake_uv_bin(monkeypatch):
    monkeypatch.setattr(cli, "find_uv_bin", lambda: "uv")


def _make_connector(datasets_dir, *parts, dataset_id=None):
    directory = datasets_dir.joinpath(*parts)
    (directory / "tests").mkdir(parents=True)
    (directory / "dataset.yaml").write_text(f"dataset_id: {dataset_id}\n" if dataset_id else "")
    return directory


@pytest.fixture
def subprocess_calls(monkeypatch):
    calls = []

    def run(command, *, check):
        calls.append(command)
        return subprocess.CompletedProcess(command, 0)

    monkeypatch.setattr(cli.subprocess, "run", run)
    return calls


def test_check_runs_pytest_and_ty_for_each_connector_with_its_requirements(tmp_path, subprocess_calls):
    flat = _make_connector(tmp_path, "flat")
    pinned = _make_connector(tmp_path, "acme", "pinned")
    (pinned / "requirements.txt").touch()
    (tmp_path / "acme" / "no_tests").mkdir()
    (tmp_path / "acme" / "loose" / "tests").mkdir(parents=True)

    result = runner.invoke(app, ["check", str(tmp_path)])

    assert result.exit_code == 0, result.output
    with_requirements = ["uv", "run", "--with-requirements", str(pinned / "requirements.txt")]
    assert subprocess_calls == [
        [*with_requirements, "pytest", str(pinned / "tests"), "-q"],
        [*with_requirements, "ty", "check", str(pinned)],
        ["uv", "run", "pytest", str(flat / "tests"), "-q"],
        ["uv", "run", "ty", "check", str(flat)],
    ]
    assert "=== acme/pinned ===" in result.output
    assert "all connector checks passed" in result.output


def test_check_lists_each_failed_check_and_exits_1(tmp_path, monkeypatch):
    _make_connector(tmp_path, "acme", "widget")

    def run(command, *, check):
        return subprocess.CompletedProcess(command, 1 if "ty" in command else 0)

    monkeypatch.setattr(cli.subprocess, "run", run)

    result = runner.invoke(app, ["check", str(tmp_path)])

    assert result.exit_code == 1
    assert "  - acme/widget: ty" in result.output
    assert "acme/widget: pytest" not in result.output


@pytest.mark.parametrize("directory", ["", "missing"])
def test_check_exits_2_when_no_connector_has_tests(tmp_path, subprocess_calls, directory):
    _make_connector(tmp_path, "acme", "widget").joinpath("tests").rmdir()

    result = runner.invoke(app, ["check", str(tmp_path / directory)])

    assert result.exit_code == 2
    assert subprocess_calls == []


def test_check_selects_declared_ids_in_request_order_and_deduplicates(tmp_path, subprocess_calls):
    flat = _make_connector(tmp_path, "flat_module", dataset_id="flat-id")
    nested = _make_connector(tmp_path, "acme", "nested_module", dataset_id="acme/nested-id")
    for connector in (flat, nested):
        (connector / "__init__.py").write_text("raise RuntimeError('do not import during selection')\n")
        (connector / "requirements.txt").touch()
    _make_connector(tmp_path, "unrelated", dataset_id="other")

    result = runner.invoke(
        app, ["check", str(tmp_path), "--id", "flat-id", "--id", "acme/nested-id", "--id", "flat-id", str(tmp_path)]
    )

    assert result.exit_code == 0, result.output
    expected = []
    for connector in (flat, nested):
        uv_run = ["uv", "run", "--with-requirements", str(connector / "requirements.txt")]
        expected.extend(
            (
                [*uv_run, "pytest", str(connector / "tests"), "-q"],
                [*uv_run, "ty", "check", str(connector)],
            )
        )
    assert subprocess_calls == expected
    assert "Checking 2 connectors" in result.output
    summary = " ".join(result.output.split())
    assert "Dataset Tests Types" in summary
    assert "flat-id Passed Passed" in summary
    assert "acme/nested-id Passed Passed" in summary


@pytest.mark.parametrize("card", [b"dataset_id: [invalid]\n", b"\xff"])
def test_check_skips_unreadable_or_malformed_unrelated_cards(tmp_path, subprocess_calls, card):
    _make_connector(tmp_path, "broken").joinpath("dataset.yaml").write_bytes(card)
    _make_connector(tmp_path, "working", dataset_id="working")

    with pytest.warns(ConnectorCardWarning, match="broken"):
        result = runner.invoke(app, ["check", str(tmp_path), "--id", "working"])

    assert result.exit_code == 0, result.output
    assert len(subprocess_calls) == 2
    assert "=== working ===" in result.output


@pytest.mark.parametrize("selected", [False, True])
def test_check_defaults_to_builtin_root(tmp_path, monkeypatch, subprocess_calls, selected):
    connector = _make_connector(tmp_path, "local_module", dataset_id="built-in")
    monkeypatch.setattr(cli.datasets, "__path__", [str(tmp_path)])
    result = runner.invoke(app, ["check", "--id", "built-in"] if selected else ["check"])

    assert result.exit_code == 0, result.output
    assert subprocess_calls == [
        ["uv", "run", "pytest", str(connector / "tests"), "-q"],
        ["uv", "run", "ty", "check", str(connector)],
    ]
    assert ("=== built-in ===" if selected else "=== local_module ===") in result.output
    assert ("Dataset Tests Types" in " ".join(result.output.split())) == selected


@pytest.mark.parametrize(
    ("problem", "message"),
    [
        ("unknown", "Unknown dataset ID"),
        ("ambiguous", "Ambiguous dataset ID"),
        ("no_tests", "has no tests directory"),
    ],
)
def test_check_rejects_bad_ids_before_finding_uv(tmp_path, monkeypatch, subprocess_calls, problem, message):
    def find_uv():
        pytest.fail("The command looked for uv before validating all requested IDs")

    monkeypatch.setattr(cli, "find_uv_bin", find_uv)
    builtin = tmp_path / "builtin"
    external = tmp_path / "external"
    monkeypatch.setattr(cli.datasets, "__path__", [str(builtin)])
    _make_connector(builtin, "requested", dataset_id="requested")
    _make_connector(external, "valid", dataset_id="valid")
    if problem == "ambiguous":
        _make_connector(external, "one", dataset_id="requested")
        _make_connector(external, "org", "two", dataset_id="requested")
    elif problem == "no_tests":
        _make_connector(external, "requested", dataset_id="requested").joinpath("tests").rmdir()

    result = runner.invoke(app, ["check", str(external), "--id", "valid", "--id", "requested"])

    assert result.exit_code == 2, result.output
    assert message in result.output
    assert "requested" in result.output
    assert "--id" in result.output
    assert subprocess_calls == []


def test_check_reports_all_failures_and_quotes_rerun_roots(tmp_path, monkeypatch):
    first_root = tmp_path / "first $root"
    second_root = tmp_path / "second root"
    first = _make_connector(first_root, "first", dataset_id="first-id")
    _make_connector(first_root, "passed", dataset_id="passed-id")
    second = _make_connector(second_root, "second", dataset_id="second-id")
    calls = []

    def run(command, *, check):
        calls.append(command[2])
        failed = str(first / "tests") in command or str(second) in command
        return subprocess.CompletedProcess(command, int(failed))

    monkeypatch.setattr(cli.subprocess, "run", run)
    result = runner.invoke(
        app,
        ["check", str(first_root), str(second_root), "--id", "first-id", "--id", "passed-id", "--id", "second-id"],
    )

    assert result.exit_code == 1, result.output
    assert calls == ["pytest", "ty"] * 3
    summary = " ".join(result.output.split())
    assert "first-id Failed Passed" in summary
    assert "passed-id Passed Passed" in summary
    assert "second-id Passed Failed" in summary
    assert "2 of 3 connector checks failed." in summary
    rerun = shlex.split(result.output.splitlines()[-1])
    assert rerun == [
        "uv",
        "run",
        "timenet-build",
        "check",
        "--id",
        "first-id",
        "--id",
        "second-id",
        "--",
        str(first_root),
        str(second_root),
    ]
    calls.clear()
    assert runner.invoke(app, rerun[3:]).exit_code == 1
    assert calls == ["pytest", "ty"] * 2
