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
from timenet.errors import TimeFValidationError
from timenet.prompts import (
    BasicPromptRenderer,
    PromptBuilder,
    PromptRenderer,
    assert_prompt_snapshot,
    write_prompt_snapshot,
)
from timenet.prompts.views import TaskInputView, TaskTargetView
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


def test_writes_the_prompt_and_one_svg_per_signal(capture: Capture, tmp_path: Path):
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, dataset="timenet/test@1.0.0")

    text = (tmp_path / "prompt.md").read_text()
    assert text.startswith(
        f"# Task {capture.task.id}\n\n`timenet/test@1.0.0` · `{BasicPromptRenderer()!r}`\n\n## Input\n\n"
    )
    assert "<!-- signal: record 1 / Axivity AX3 / x, 10-20 s, 1000 values -->\n![x](signal-1-x.svg)\n" in text
    assert "\n## Target\n\n```text\nsleep\n```\n" in text
    assert sorted(path.name for path in tmp_path.glob("*.svg")) == [
        "signal-1-x.svg",
        "signal-2-y.svg",
        "signal-3-z.svg",
    ]


def test_caption_follows_the_image(capture: Capture, tmp_path: Path):
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path)

    assert (
        "![x](signal-1-x.svg)\n\n```text\naxis_note: x points along the forearm\n```\n"
        in (tmp_path / "prompt.md").read_text()
    )


@pytest.mark.parametrize("plot_format", ["svg", "png"])
def test_snapshot_files_are_the_same_on_every_write(capture: Capture, tmp_path: Path, plot_format):
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path / "one", plot_format=plot_format)
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path / "two", plot_format=plot_format)

    assert _files(tmp_path / "one") == _files(tmp_path / "two")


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


def test_update_writes_and_removes_svgs_that_are_no_longer_linked(capture: Capture, tmp_path: Path):
    (tmp_path / "signal-9-old.svg").write_text("<svg/>")

    assert_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, update=True)

    assert not (tmp_path / "signal-9-old.svg").exists()
    assert (tmp_path / "prompt.md").is_file()


def test_fence_is_longer_than_the_backticks_in_the_text(capture: Capture, tmp_path: Path):
    class Backticks(PromptRenderer):
        @override
        def render_input_prompt(self, task: TaskInputView) -> PromptBuilder:
            return PromptBuilder().add_text("Use ```code``` here.")

        @override
        def render_target_prompt(self, task: TaskTargetView) -> PromptBuilder:
            return PromptBuilder().add_text(*task.targets)

    write_prompt_snapshot(capture.task, Backticks(), tmp_path)

    assert "````text\nUse ```code``` here.\n````\n" in (tmp_path / "prompt.md").read_text()


def test_missing_values_plot_as_gaps(capture: Capture, tmp_path: Path):
    missing = {"missing": MissingValues(reason=MissingReason.SENSOR_GAP)}
    task = _task_with(capture, _signal(missing, data=[1.0, None, 3.0]))

    write_prompt_snapshot(task, BasicPromptRenderer(), tmp_path)

    assert (tmp_path / "signal-1-v.svg").is_file()


@pytest.mark.parametrize(
    ("spec_changes", "data", "placeholder"),
    [
        pytest.param({"dtype": "str"}, ["a", "b", "c"], "dtype str, value shape ()", id="text"),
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

    assert "<!-- signal: record 1 / device / v, 4 steps, 4 values -->" in (tmp_path / "prompt.md").read_text()
    assert (tmp_path / "signal-1-v.svg").is_file()


def test_long_signal_svg_stays_small(capture: Capture, tmp_path: Path):
    # Noise, because matplotlib already simplifies a smooth line.
    values = np.random.default_rng(0).standard_normal(100_000)
    task = _task_with(capture, _signal(data=values, time_axis=RegularAxis.from_rate_hz(1000)))

    write_prompt_snapshot(task, BasicPromptRenderer(), tmp_path)

    assert (tmp_path / "signal-1-v.svg").stat().st_size < 100_000


def test_a_name_that_is_no_safe_file_name_gets_a_numbered_file(capture: Capture, tmp_path: Path):
    task = _task_with(capture, _signal(name="lead II/aVR"))

    write_prompt_snapshot(task, BasicPromptRenderer(), tmp_path)

    assert "![lead II/aVR](signal-1.svg)" in (tmp_path / "prompt.md").read_text()


def test_a_carriage_return_shows_and_the_snapshot_still_passes(capture: Capture, tmp_path: Path):
    task = capture.add(AnswerTask(prompt="Line one.\r\nLine two?", targets="Yes."))

    assert_prompt_snapshot(task, BasicPromptRenderer(), tmp_path, update=True)

    assert "Line one.␍\nLine two?" in (tmp_path / "prompt.md").read_text(encoding="utf-8")
    assert_prompt_snapshot(task, BasicPromptRenderer(), tmp_path, update=False)


def test_a_vector_signal_with_a_missing_step_plots(capture: Capture, tmp_path: Path):
    data = pa.array([[1.0, 2.0], None, [5.0, 6.0]], type=pa.list_(pa.float64(), 2))
    missing = {"missing": MissingValues(reason=MissingReason.SENSOR_GAP), "value_shape": (2,)}
    task = _task_with(capture, _signal(missing, data=data))

    write_prompt_snapshot(task, BasicPromptRenderer(), tmp_path)

    assert (tmp_path / "signal-1-v.svg").is_file()


def test_the_users_matplotlib_settings_do_not_change_the_plots(capture: Capture, tmp_path: Path):
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path / "default")
    with matplotlib.rc_context({"font.size": 30, "lines.linewidth": 5}):
        write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path / "custom")

    assert _files(tmp_path / "default") == _files(tmp_path / "custom")


def test_update_keeps_other_files_in_the_folder(capture: Capture, tmp_path: Path):
    (tmp_path / "diagram.svg").write_text("<svg/>")

    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path)

    assert (tmp_path / "diagram.svg").exists()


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


def test_png_plots_are_written_linked_and_checked(capture: Capture, tmp_path: Path):
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, plot_format="png")

    assert "![x](signal-1-x.png)\n" in (tmp_path / "prompt.md").read_text(encoding="utf-8")
    assert sorted(path.name for path in tmp_path.glob("signal-*")) == [
        "signal-1-x.png",
        "signal-2-y.png",
        "signal-3-z.png",
    ]
    assert (tmp_path / "signal-1-x.png").read_bytes().startswith(b"\x89PNG")
    assert_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, update=False, plot_format="png")


def test_update_to_another_plot_format_removes_the_old_plots(capture: Capture, tmp_path: Path):
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, plot_format="svg")

    assert_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, update=True, plot_format="png")

    assert list(tmp_path.glob("*.svg")) == []
    assert_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, update=False, plot_format="png")


def test_assert_fails_on_a_plot_of_the_other_format(capture: Capture, tmp_path: Path):
    write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, plot_format="png")
    (tmp_path / "signal-1-x.svg").write_text("<svg/>")

    with pytest.raises(AssertionError, match=re.escape("signal-1-x.svg")):
        assert_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, update=False, plot_format="png")


def test_an_unknown_plot_format_raises(capture: Capture, tmp_path: Path):
    with pytest.raises(TimeFValidationError, match="'jpg'"):
        write_prompt_snapshot(capture.task, BasicPromptRenderer(), tmp_path, plot_format="jpg")  # ty: ignore[invalid-argument-type]

    assert not tmp_path.joinpath("prompt.md").exists()
