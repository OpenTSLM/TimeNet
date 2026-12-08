from pathlib import Path
import re
from typing import Any

from _prompt_capture import Capture
import matplotlib
import numpy as np
import pyarrow as pa
import pytest
from typing_extensions import override

from timenet.dataset import Record, Signal, Source
from timenet.dataset.axis import OrdinalAxis, RegularAxis
from timenet.prompts import BasicPromptRenderer, PromptBuilder, PromptRenderer, RenderContext
from timenet.prompts.views import TaskInputView, TaskTargetView
from timenet.testing import assert_prompt_snapshot, write_prompt_snapshot
from timenet.testing.prompt_snapshots import _buckets, _x
from timenet.types import AnswerTask, ClassificationTask, MissingReason, MissingValues, TimeSeriesSpec, ureg


def _files(directory: Path) -> dict[str, bytes]:
    return {path.name: path.read_bytes() for path in sorted(directory.iterdir())}


def _task_with(capture: Capture, signal: Signal) -> ClassificationTask:
    record = Record(sources=[Source("device", signals=[signal])])
    return capture.add(ClassificationTask(inputs=[record], targets="sleep", label_set=capture.label_set()))


def _signal(spec_changes: dict | None = None, *, time_axis=None, data=None, name: str = "v") -> Signal:
    fields: dict[str, Any] = {"spec_type": "v", "name": "V", "unit_value": ureg.dimensionless, "dtype": "float64"}
    spec = TimeSeriesSpec(**{**fields, **(spec_changes or {})})
    return Signal(
        spec=spec,
        time_axis=time_axis or RegularAxis.from_rate_hz(10),
        name=name,
        data=[1.0, 2.0, 3.0] if data is None else data,
    )


def test_the_header_names_the_dataset(capture: Capture, tmp_path: Path):
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, dataset="timenet/test@1.0.0")

    assert (
        (tmp_path / "prompt.md")
        .read_text()
        .startswith(f"# Task {capture.task.id}\n\n`timenet/test@1.0.0` · `{BasicPromptRenderer()!r}`\n\n## Input\n\n")
    )


def test_assert_passes_on_a_fresh_snapshot(capture: Capture, tmp_path: Path):
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path)

    assert_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, update=False)


def test_assert_fails_with_a_diff_when_the_text_changes(capture: Capture, tmp_path: Path):
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path)
    prompt = tmp_path / "prompt.md"
    prompt.write_text(prompt.read_text().replace("sleep\n```", "light\n```"))

    with pytest.raises(AssertionError, match=r"(?s)--update-prompt-snapshots.*-light\n\+sleep"):
        assert_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, update=False)


def test_assert_fails_and_names_the_update_flag_without_a_snapshot(capture: Capture, tmp_path: Path):
    with pytest.raises(AssertionError, match=r"no prompt snapshot.*--update-prompt-snapshots"):
        assert_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, update=False)


def test_assert_fails_when_a_linked_svg_is_missing(capture: Capture, tmp_path: Path):
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path)
    (tmp_path / "signal-2-y.svg").unlink()

    with pytest.raises(AssertionError, match=re.escape("signal-2-y.svg")):
        assert_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, update=False)


def test_assert_fails_when_an_svg_differs(capture: Capture, tmp_path: Path):
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path)
    plot = tmp_path / "signal-2-y.svg"
    plot.write_bytes(plot.read_bytes().replace(b"</svg>", b"<!-- changed --></svg>"))

    with pytest.raises(AssertionError, match=r"signal-2-y\.svg.*--update-prompt-snapshots"):
        assert_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, update=False)


def test_update_removes_the_plots_that_are_no_longer_linked_and_keeps_other_files(capture: Capture, tmp_path: Path):
    (tmp_path / "signal-9-old.svg").write_text("<svg/>")
    (tmp_path / "diagram.svg").write_text("<svg/>")

    assert_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, update=True)

    assert not (tmp_path / "signal-9-old.svg").exists()
    assert (tmp_path / "diagram.svg").exists()


def test_fence_is_longer_than_the_backticks_in_the_text(capture: Capture, tmp_path: Path):
    class Backticks(PromptRenderer):
        @override
        def render_input_prompt(self, task: TaskInputView, ctx: RenderContext) -> PromptBuilder:
            return PromptBuilder().add_text("Use ```code``` here.")

        @override
        def render_target_prompt(self, task: TaskTargetView, ctx: RenderContext) -> PromptBuilder:
            return PromptBuilder().add_text(*task.targets)

    write_prompt_snapshot(capture.task, Backticks(), tmp_path)

    assert "````text\nUse ```code``` here.\n````\n" in (tmp_path / "prompt.md").read_text()


@pytest.mark.parametrize(
    ("spec_changes", "data"),
    [
        pytest.param({}, [1.0, None, 3.0], id="scalar"),
        pytest.param(
            {"value_shape": (2,)},
            pa.array([[1.0, 2.0], None, [5.0, 6.0]], type=pa.list_(pa.float64(), 2)),
            id="vector",
        ),
    ],
)
def test_a_signal_with_a_missing_value_plots_without_an_error(capture, tmp_path, spec_changes, data):
    missing = {"missing": MissingValues(reason=MissingReason.SENSOR_GAP), **spec_changes}
    task = _task_with(capture, _signal(missing, data=data))

    write_prompt_snapshot(task, BasicPromptRenderer(), tmp_path)

    assert (tmp_path / "signal-1-v.svg").is_file()


@pytest.mark.parametrize(
    ("spec_changes", "data", "placeholder"),
    [
        pytest.param({"dtype": "str"}, ["a", "b", "c"], "dtype str, value shape ()", id="text"),
        pytest.param(
            {"dtype": "enum", "categories": ("awake", "asleep")},
            ["awake", "asleep", "awake"],
            "dtype enum, value shape ()",
            id="categories",
        ),
        pytest.param(
            {"dtype": "uint8", "value_shape": (2, 2, 3)},
            np.zeros((3, 2, 2, 3), dtype=np.uint8),
            "dtype uint8, value shape (2, 2, 3)",
            id="image",
        ),
    ],
)
def test_signals_that_cannot_be_plotted_get_a_placeholder(capture, tmp_path, spec_changes, data, placeholder):
    task = _task_with(capture, _signal(spec_changes, data=data))

    write_prompt_snapshot(task, BasicPromptRenderer(), tmp_path)

    text = (tmp_path / "prompt.md").read_text()
    assert f"*Not plotted: {placeholder}.*" in text
    assert list(tmp_path.glob("*.svg")) == []
    assert_prompt_snapshot(task, BasicPromptRenderer(), tmp_path, update=False)


def test_ordinal_signal_counts_steps(capture: Capture, tmp_path: Path):
    task = _task_with(
        capture, _signal(time_axis=OrdinalAxis(), data=np.ones((4, 2)), spec_changes={"value_shape": (2,)})
    )

    write_prompt_snapshot(task, BasicPromptRenderer(), tmp_path)

    assert "<!-- signal: v, 4 steps, 4 values -->" in (tmp_path / "prompt.md").read_text()
    assert (tmp_path / "signal-1-v.svg").is_file()


def test_an_irregular_signal_plots_at_its_times():
    spec = TimeSeriesSpec(spec_type="v", name="V", unit_value=ureg.dimensionless, dtype="float64")
    signal = Signal.from_irregular([1.0, 2.0, 3.0], time_offsets_us=[0, 2_000_000, 5_500_000], spec=spec, name="v")

    x, label = _x(signal)

    assert (x.tolist(), label) == ([0, 2, 5.5], "time (s)")


def test_long_signal_svg_stays_small(capture: Capture, tmp_path: Path):
    # Noise, because matplotlib already simplifies a smooth line.
    values = np.random.default_rng(0).standard_normal(100_000)
    task = _task_with(capture, _signal(data=values, time_axis=RegularAxis.from_rate_hz(1000)))

    write_prompt_snapshot(task, BasicPromptRenderer(), tmp_path)

    svg = tmp_path / "signal-1-v.svg"
    assert svg.stat().st_size < 100_000
    # A review tool counts lines, and one line per point would add thousands to a pull request.
    assert svg.read_text().count("\n") <= 2


def test_buckets_give_the_minimum_median_and_maximum_of_each_bucket():
    # 6000 values give 1000 buckets of 6, and each bucket holds 1 to 6.
    values = np.tile(np.arange(1.0, 7.0), 1000).reshape(-1, 1)
    values[4321] = 99

    middle, lowest, median, highest = _buckets(np.arange(6000) / 100, values)

    assert len(middle) == 1000
    assert middle[0] == pytest.approx(0.025)
    assert (lowest[0, 0], median[0, 0], highest[0, 0]) == pytest.approx((1, 3.5, 6))
    assert (median[720, 0], highest[720, 0]) == pytest.approx((4.5, 99))


def test_a_bucket_of_only_missing_values_is_a_gap():
    values = np.ones((6000, 1))
    values[:6] = np.nan

    _, lowest, median, highest = _buckets(np.arange(6000) / 100, values)

    assert np.isnan([lowest[0, 0], median[0, 0], highest[0, 0]]).all()
    assert not np.isnan(median[1:]).any()


def test_a_name_that_is_no_safe_file_name_gets_a_numbered_file(capture: Capture, tmp_path: Path):
    task = _task_with(capture, _signal(name="lead II/aVR"))

    write_prompt_snapshot(task, BasicPromptRenderer(), tmp_path)

    assert "![lead II/aVR](signal-1.svg)" in (tmp_path / "prompt.md").read_text()


def test_a_carriage_return_shows_and_the_snapshot_still_passes(capture: Capture, tmp_path: Path):
    task = capture.add(AnswerTask(prompt="Line one.\r\nLine two?", targets="Yes."))

    assert_prompt_snapshot(task, BasicPromptRenderer(), tmp_path, update=True)

    assert "Line one.␍\nLine two?" in (tmp_path / "prompt.md").read_text(encoding="utf-8")
    assert_prompt_snapshot(task, BasicPromptRenderer(), tmp_path, update=False)


def test_the_users_matplotlib_settings_do_not_change_the_plots(capture: Capture, tmp_path: Path):
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path / "default")
    with matplotlib.rc_context({"font.size": 30, "lines.linewidth": 5}):
        write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path / "custom")

    assert _files(tmp_path / "default") == _files(tmp_path / "custom")


def test_assert_fails_on_a_plot_that_prompt_md_does_not_link(capture: Capture, tmp_path: Path):
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path)
    (tmp_path / "signal-9-old.svg").write_text("<svg/>")

    with pytest.raises(AssertionError, match=re.escape("signal-9-old.svg")):
        assert_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, update=False)


def test_a_name_with_dashes_does_not_end_the_comment(capture: Capture, tmp_path: Path):
    task = _task_with(capture, _signal(name="a-->b"))

    write_prompt_snapshot(task, BasicPromptRenderer(), tmp_path)

    comment = (tmp_path / "prompt.md").read_text(encoding="utf-8").split("<!-- signal: ")[1].split("\n")[0]
    assert comment.count("-->") == 1
    assert comment.endswith(" -->")


def test_the_span_keeps_every_microsecond(capture: Capture, tmp_path: Path):
    task = _task_with(capture, _signal(time_axis=RegularAxis.from_rate_hz(4, offset_us=86_400_250_000)))

    write_prompt_snapshot(task, BasicPromptRenderer(), tmp_path)

    assert "v, 86400.25-86401 s, 3 values" in (tmp_path / "prompt.md").read_text(encoding="utf-8")
