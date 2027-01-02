import json
from pathlib import Path
import shlex
import subprocess

import pytest
from typer.testing import CliRunner

from timenet.errors import ConnectorCardWarning
from timenet_connectors.builder import _check_runner, _validation
from timenet_connectors.builder.cli import app


runner = CliRunner()


@pytest.fixture(autouse=True)
def _fake_uv_bin(monkeypatch):
    monkeypatch.setattr(_validation, "find_uv_bin", lambda: "uv")


def _make_connector(datasets_dir, *parts, dataset_id=None):
    directory = datasets_dir.joinpath(*parts)
    (directory / "tests").mkdir(parents=True)
    (directory / "dataset.yaml").write_text(f"dataset_id: {dataset_id}\n" if dataset_id else "")
    return directory


@pytest.fixture
def check_process(monkeypatch):
    calls = []
    outcomes = {}

    def run(command, *, check):
        *invocation, connector_dir, result_file = command
        calls.append((invocation, Path(connector_dir)))
        codes = outcomes.get(Path(connector_dir), [0, 0])
        if codes is not None:
            Path(result_file).write_text(json.dumps(codes), encoding="utf-8")
        return subprocess.CompletedProcess(command, 1 if codes is None else 0)

    monkeypatch.setattr(_validation.subprocess, "run", run)
    return calls, outcomes


def _invocation(requirements=None):
    command = ["uv", "run"]
    if requirements is not None:
        command += ["--with-requirements", str(requirements)]
    helper = Path(_validation.__file__).with_name("_check_runner.py")
    return [*command, "python", str(helper)]


def test_check_runs_one_environment_per_connector_with_its_requirements(tmp_path, check_process):
    calls, _ = check_process
    flat = _make_connector(tmp_path, "flat")
    pinned = _make_connector(tmp_path, "acme", "pinned")
    (pinned / "requirements.txt").touch()
    (tmp_path / "acme" / "no_tests").mkdir()
    (tmp_path / "acme" / "loose" / "tests").mkdir(parents=True)

    result = runner.invoke(app, ["check", str(tmp_path)])

    assert result.exit_code == 0, result.output
    assert calls == [(_invocation(pinned / "requirements.txt"), pinned), (_invocation(), flat)]
    assert "=== acme/pinned ===" in result.output
    assert "all connector checks passed" in result.output


def test_check_lists_each_failed_check_and_exits_1(tmp_path, check_process):
    _, outcomes = check_process
    widget = _make_connector(tmp_path, "acme", "widget")
    outcomes[widget] = [0, 1]

    result = runner.invoke(app, ["check", str(tmp_path)])

    assert result.exit_code == 1
    assert "  - acme/widget: ty" in result.output
    assert "acme/widget: pytest" not in result.output
    assert "Environment failure" not in result.output


def test_check_without_ids_reports_setup_failure_once(tmp_path, check_process):
    _, outcomes = check_process
    broken = _make_connector(tmp_path, "acme", "broken")
    outcomes[broken] = None

    result = runner.invoke(app, ["check", str(tmp_path)])

    assert result.exit_code == 1
    assert result.output.count("Environment failure") == 1
    assert "acme/broken: pytest (not run)" in result.output
    assert "acme/broken: ty (not run)" in result.output
    assert "Rerun failed connectors" not in result.output


def test_missing_runner_results_do_not_count_as_passing_checks(tmp_path, monkeypatch):
    _make_connector(tmp_path, "widget", dataset_id="acme/widget")
    monkeypatch.setattr(
        _validation.subprocess, "run", lambda command, **kwargs: subprocess.CompletedProcess(command, 0)
    )

    result = runner.invoke(app, ["check", str(tmp_path), "--id", "acme/widget"])

    assert result.exit_code == 1
    assert "Could not read the connector check results" in result.output
    assert "acme/widget Failed Not run Not run" in " ".join(result.output.split())


@pytest.mark.parametrize("directory", ["", "missing"])
def test_check_exits_2_when_no_connector_has_tests(tmp_path, check_process, directory):
    _make_connector(tmp_path, "acme", "widget").joinpath("tests").rmdir()

    result = runner.invoke(app, ["check", str(tmp_path / directory)])

    assert result.exit_code == 2
    assert check_process[0] == []


def test_check_selects_declared_ids_in_request_order_and_deduplicates(tmp_path, check_process):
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
    assert check_process[0] == [
        (_invocation(connector / "requirements.txt"), connector) for connector in (flat, nested)
    ]
    assert "Checking 2 connectors" in result.output
    summary = " ".join(result.output.split())
    assert "Dataset Environment Tests Types" in summary
    assert "flat-id Passed Passed Passed" in summary
    assert "acme/nested-id Passed Passed Passed" in summary


@pytest.mark.parametrize("card", [b"dataset_id: [invalid]\n", b"\xff", b"dataset_id: broken\npublished: 2026-02-31\n"])
def test_check_skips_unreadable_or_malformed_unrelated_cards(tmp_path, check_process, card):
    _make_connector(tmp_path, "broken").joinpath("dataset.yaml").write_bytes(card)
    _make_connector(tmp_path, "working", dataset_id="working")

    with pytest.warns(ConnectorCardWarning, match="broken"):
        result = runner.invoke(app, ["check", str(tmp_path), "--id", "working"])

    assert result.exit_code == 0, result.output
    assert len(check_process[0]) == 1
    assert "=== working ===" in result.output


@pytest.mark.parametrize("selected", [False, True])
def test_check_defaults_to_builtin_root(tmp_path, monkeypatch, check_process, selected):
    connector = _make_connector(tmp_path, "local_module", dataset_id="built-in")
    monkeypatch.setattr(_validation.datasets, "__path__", [str(tmp_path)])
    result = runner.invoke(app, ["check", "--id", "built-in"] if selected else ["check"])

    assert result.exit_code == 0, result.output
    assert check_process[0] == [(_invocation(), connector)]
    assert ("=== built-in ===" if selected else "=== local_module ===") in result.output
    assert ("Dataset Environment Tests Types" in " ".join(result.output.split())) == selected


@pytest.mark.parametrize(
    ("problem", "message"),
    [
        ("unknown", "Unknown dataset ID"),
        ("ambiguous", "Ambiguous dataset ID"),
        ("no_tests", "has no tests directory"),
    ],
)
def test_check_rejects_bad_ids_before_finding_uv(tmp_path, monkeypatch, check_process, problem, message):
    def find_uv():
        pytest.fail("The command looked for uv before validating all requested IDs")

    monkeypatch.setattr(_validation, "find_uv_bin", find_uv)
    builtin = tmp_path / "builtin"
    external = tmp_path / "external"
    monkeypatch.setattr(_validation.datasets, "__path__", [str(builtin)])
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
    assert check_process[0] == []


def test_check_suggests_only_close_canonical_ids_in_searched_roots(tmp_path, monkeypatch, check_process):
    builtin = tmp_path / "builtin"
    external = tmp_path / "external"
    monkeypatch.setattr(_validation.datasets, "__path__", [str(builtin)])
    _make_connector(builtin, "sea_temperature", dataset_id="acme/sea-temp")
    _make_connector(external, "weather_module", dataset_id="acme/weather")

    typo = runner.invoke(app, ["check", str(external), "--id", "acme/wether"])
    assert typo.exit_code == 2
    assert "Did you mean 'acme/weather'?" in " ".join(typo.output.replace("│", "").split())

    for mistyped in ("acme/sea-tem", "xyz"):
        unknown = runner.invoke(app, ["check", str(external), "--id", mistyped])
        assert unknown.exit_code == 2
        assert "Did you mean" not in unknown.output
    assert check_process[0] == []


def test_check_reports_environment_and_tool_failures_and_quotes_rerun_roots(tmp_path, check_process):
    calls, outcomes = check_process
    first_root = tmp_path / "first $root"
    second_root = tmp_path / "second root"
    first = _make_connector(first_root, "first", dataset_id="first-id")
    passed = _make_connector(first_root, "passed", dataset_id="passed-id")
    second = _make_connector(second_root, "second", dataset_id="second-id")
    third = _make_connector(second_root, "third", dataset_id="third-id")
    outcomes.update({first: None, second: [1, 0], third: [0, 1]})

    result = runner.invoke(
        app,
        [
            "check",
            str(first_root),
            str(second_root),
            "--id",
            "first-id",
            "--id",
            "passed-id",
            "--id",
            "second-id",
            "--id",
            "third-id",
        ],
    )

    assert result.exit_code == 1, result.output
    assert calls == [(_invocation(), path) for path in (first, passed, second, third)]
    summary = " ".join(result.output.split())
    assert result.output.count("Environment failure") == 1
    assert "first-id Failed Not run Not run" in summary
    assert "passed-id Passed Passed Passed" in summary
    assert "second-id Passed Failed Passed" in summary
    assert "third-id Passed Passed Failed" in summary
    assert "3 of 4 connector checks failed." in summary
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
        "--id",
        "third-id",
        "--",
        str(first_root),
        str(second_root),
    ]
    calls.clear()
    assert runner.invoke(app, rerun[3:]).exit_code == 1
    assert calls == [(_invocation(), path) for path in (first, second, third)]


def test_check_runner_runs_ty_after_pytest_fails(tmp_path, monkeypatch):
    calls = []
    monkeypatch.setattr(_check_runner.shutil, "which", lambda tool: f"/bin/{tool}")

    def run(command, *, check):
        calls.append(command)
        return subprocess.CompletedProcess(command, len(calls))

    monkeypatch.setattr(_check_runner.subprocess, "run", run)
    result_file = tmp_path / "checks.json"

    _check_runner.main(tmp_path, result_file)

    assert calls == [
        ["/bin/pytest", str(tmp_path / "tests"), "-q"],
        ["/bin/ty", "check", str(tmp_path)],
    ]
    assert json.loads(result_file.read_text()) == [1, 2]


def test_check_runner_skips_both_tools_if_an_executable_is_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(_check_runner.shutil, "which", lambda tool: "/bin/pytest" if tool == "pytest" else None)
    monkeypatch.setattr(_check_runner.subprocess, "run", lambda *args, **kwargs: pytest.fail("A check ran"))
    result_file = tmp_path / "checks.json"

    with pytest.raises(SystemExit, match="Missing check executables: ty"):
        _check_runner.main(tmp_path, result_file)

    assert not result_file.exists()
