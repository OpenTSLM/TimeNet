"""Write and check prompt snapshots: a task rendered into Markdown, with a plot per Signal.

A snapshot is a folder with ``prompt.md`` and one plot per Signal that the Markdown links to, as SVG
or PNG. GitHub shows both in a pull request, so a reviewer sees the rendered prompt and the plots. A
test compares ``prompt.md`` with the committed one. It does not compare the plots, which are for
people to look at.
"""

from collections.abc import Mapping
from dataclasses import dataclass
import difflib
from itertools import count
from pathlib import Path
import re
from types import MappingProxyType
from typing import Literal, get_args

import numpy as np
import pyarrow as pa

from timenet.dataset import Signal
from timenet.dataset.axis import IrregularAxis, OrdinalAxis, RegularAxis
from timenet.errors import TimeFValidationError
from timenet.prompts.basic_renderer import BasicPromptRenderer
from timenet.prompts.render import PromptPart, PromptRenderer, TextPart
from timenet.prompts.views import BuiltView, SignalView, SourceView, build_view
from timenet.types import Task


PlotFormat = Literal["svg", "png"]
"""The file format of the plots: SVG is text and small in git, PNG shows in more places, such as Linear."""

SNAPSHOT_RENDERERS: Mapping[str, PromptRenderer] = MappingProxyType({"basic": BasicPromptRenderer()})
"""The renderers that render the prompt snapshots of connectors, by the name of their snapshot folder."""

MAX_PLOT_POINTS = 2000
"""Above this many values, a plot shows the minimum and maximum of each of ``_PLOT_BUCKETS`` buckets."""

_PLOT_BUCKETS = 1000
_PNG_DPI = 100
_UPDATE_FLAG = "--update-prompt-snapshots"
_SAFE_NAME = re.compile(r"[A-Za-z0-9._-]+")
_PLOT_FILE = re.compile(r"signal-.+\.(?:svg|png)")
_CARRIAGE_RETURN = "\u240d"
"""Stands for a carriage return in ``prompt.md``, which keeps only line feeds so that it shows the same everywhere."""


@dataclass(frozen=True)
class _SignalPlace:
    """Where a Signal part comes from: the number of its input Record, and the path of its Source."""

    record_number: int
    source_path: tuple[str, ...]
    view: SignalView


def write_prompt_snapshot(
    task: Task,
    renderer: PromptRenderer,
    directory: Path,
    *,
    dataset: str | None = None,
    plot_format: PlotFormat = "svg",
) -> None:
    """Render the task and write its snapshot: ``prompt.md`` and a plot per Signal.

    The call creates ``directory`` and removes the plots in it, of either format, that the new
    ``prompt.md`` does not link. Plots need matplotlib, from the extra ``timenet[plot]``.

    Args:
        task: A classification task or an answer task in a dataset.
        renderer: The renderer.
        directory: The snapshot folder.
        dataset: The dataset and version to name in the header, such as ``timenet/hello-world@1.0.0``.
        plot_format: The file format of the plots.
    """
    markdown, plots = _snapshot(task, renderer, dataset, plot_format)
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "prompt.md").write_bytes(markdown.encode("utf-8"))
    for name, signal in plots.items():
        _write_plot(signal, directory / name, plot_format)
    for path in _plot_files(directory):
        if path.name not in plots:
            path.unlink()


def assert_prompt_snapshot(  # ruff: ignore[too-many-arguments] - the arguments of write_prompt_snapshot and update
    task: Task,
    renderer: PromptRenderer,
    directory: Path,
    *,
    update: bool,
    dataset: str | None = None,
    plot_format: PlotFormat = "svg",
) -> None:
    """Check the committed snapshot of the task, or write it with ``update``.

    The check compares ``prompt.md``, and makes sure that the folder holds exactly the plots it links.
    It does not compare the plots.

    Args:
        task: A classification task or an answer task in a dataset.
        renderer: The renderer.
        directory: The snapshot folder.
        update: Write the snapshot instead of checking it, as ``--update-prompt-snapshots`` asks.
        dataset: The dataset and version to name in the header, as for :func:`write_prompt_snapshot`.
        plot_format: The file format of the plots.

    Raises:
        AssertionError: If ``prompt.md`` is missing or differs, a linked plot is missing, or a plot is not
            linked.
    """
    if update:
        write_prompt_snapshot(task, renderer, directory, dataset=dataset, plot_format=plot_format)
        return
    path = directory / "prompt.md"
    if not path.is_file():
        raise AssertionError(f"no prompt snapshot at {path}; run pytest with {_UPDATE_FLAG} to write it")
    markdown, plots = _snapshot(task, renderer, dataset, plot_format)
    committed = path.read_bytes().decode("utf-8")
    if committed != markdown:
        diff = difflib.unified_diff(
            committed.splitlines(keepends=True), markdown.splitlines(keepends=True), "committed", "rendered"
        )
        raise AssertionError(
            f"prompt snapshot {path} differs from the rendered task; run pytest with {_UPDATE_FLAG} to update it:\n"
            + "".join(diff)
        )
    missing = [name for name in plots if not (directory / name).is_file()]
    if missing:
        raise AssertionError(f"prompt snapshot {path} links missing plots {missing}; run pytest with {_UPDATE_FLAG}")
    unlinked = sorted(plot.name for plot in _plot_files(directory) if plot.name not in plots)
    if unlinked:
        raise AssertionError(
            f"prompt snapshot {path} does not link the plots {unlinked}; run pytest with {_UPDATE_FLAG}"
        )


def _snapshot(
    task: Task, renderer: PromptRenderer, dataset: str | None, plot_format: PlotFormat
) -> tuple[str, dict[str, Signal]]:
    """Return the Markdown of the snapshot, and the Signal to plot for each plot file name.

    Raises:
        TimeFValidationError: If the plot format is unknown.
    """
    if plot_format not in get_args(PlotFormat):
        raise TimeFValidationError(f"unknown plot format {plot_format!r}; expected one of {list(get_args(PlotFormat))}")
    view = build_view(task)
    sections = (
        ("Input", renderer.render_input_prompt(view.input_view).build()),
        ("Target", renderer.render_target_prompt(view.target_view).build()),
    )
    places = _signal_places(view)
    header = f"`{renderer!r}`" if dataset is None else f"`{dataset}` · `{renderer!r}`"
    lines = [f"# Task {task.id}", "", header, ""]
    plots: dict[str, Signal] = {}
    numbers = count(1)
    for title, parts in sections:
        lines += [f"## {title}", ""]
        for part in parts:
            lines += [*_part_lines(part, places, numbers, plots, plot_format), ""]
    return "\n".join(lines).rstrip("\n") + "\n", plots


def _part_lines(
    part: PromptPart,
    places: Mapping[int, _SignalPlace],
    numbers: count,
    plots: dict[str, Signal],
    plot_format: PlotFormat,
) -> list[str]:
    """Return the lines of one part. A Signal part adds its plot to ``plots``.

    Raises:
        TimeFValidationError: If a Signal part holds no Signal of the task's view.
    """
    if isinstance(part, TextPart):
        return _fenced(part.text)
    place = places.get(id(part.signal))
    if place is None:
        raise TimeFValidationError(f"Signal part {part.signal.name!r} holds no Signal of the task's view")
    signal_view = place.view
    span = signal_view.span
    extent = f"{signal_view.n_values} steps" if span is None else f"{_seconds(span.start_us)}-{_seconds(span.end_us)} s"
    path = " / ".join(place.source_path)
    description = f"record {place.record_number} / {path} / {signal_view.name}, {extent}, {signal_view.n_values} values"
    # "--" would end the HTML comment early.
    lines = [f"<!-- signal: {description.replace('--', '- -')} -->"]
    number = next(numbers)
    spec = signal_view.spec
    if _plottable(part.signal):
        name = signal_view.name if _SAFE_NAME.fullmatch(signal_view.name) else None
        file_name = f"signal-{number}-{name}.{plot_format}" if name else f"signal-{number}.{plot_format}"
        plots[file_name] = part.signal
        lines.append(f"![{signal_view.name}]({file_name})")
    else:
        lines.append(f"*Not plotted: dtype {spec.dtype}, value shape {spec.value_shape}.*")
    if part.caption:
        lines += ["", *_fenced(part.caption)]
    return lines


def _plot_files(directory: Path) -> list[Path]:
    """Return the plot files in the snapshot folder, of either format."""
    return [path for path in directory.glob("signal-*") if _PLOT_FILE.fullmatch(path.name)]


def _signal_places(view: BuiltView) -> dict[int, _SignalPlace]:
    """Map the ``id()`` of each scoped Signal of the view to where it comes from."""
    places: dict[int, _SignalPlace] = {}

    def visit(record_number: int, source: SourceView, path: tuple[str, ...]) -> None:
        path = (*path, source.name)
        for signal_view in source.signals:
            places[id(signal_view.scoped_signal)] = _SignalPlace(record_number, path, signal_view)
        for child in source.child_sources:
            visit(record_number, child, path)

    for number, record in enumerate(view.input_view.input_records, start=1):
        for source in record.sources:
            visit(number, source, ())
    return places


def _seconds(time_us: int) -> str:
    """Return microseconds as seconds, with every microsecond and without trailing zeros, such as ``86400.25``."""
    return f"{time_us / 1_000_000:.6f}".rstrip("0").rstrip(".")


def _fenced(text: str) -> list[str]:
    """Return the text in a fenced code block whose fence is longer than any run of backticks in it.

    A carriage return shows as ``\u240d``, so that the file holds only line feeds.
    """
    text = text.replace("\r", _CARRIAGE_RETURN)
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    return [f"{fence}text", text, fence]


def _plottable(signal: Signal) -> bool:
    """Return whether a Signal holds numbers with at most one value dimension."""
    dtype = signal.spec.dtype
    return (
        dtype not in {"str", "enum"} and np.issubdtype(np.dtype(dtype), np.number) and len(signal.spec.value_shape) <= 1
    )


def _values(signal: Signal) -> np.ndarray:
    """Return the values as floats, one column per value component, with NaN where a value is missing."""
    values = signal.to_arrow()
    if isinstance(values, pa.ExtensionArray):
        values = values.storage
    if not pa.types.is_fixed_size_list(values.type):
        return np.asarray(values.to_numpy(zero_copy_only=False), dtype=np.float64).reshape(-1, 1)
    # A missing step is a null list, whose slots are still in the child array. flatten() would drop them.
    width = values.type.list_size
    child = values.values.slice(values.offset * width, len(values) * width)
    floats = np.array(child.to_numpy(zero_copy_only=False), dtype=np.float64).reshape(len(values), width)
    floats[np.asarray(values.is_null().to_numpy(zero_copy_only=False))] = np.nan
    return floats


def _x(signal: Signal) -> tuple[np.ndarray, str]:
    """Return the x position of each value, and the axis label: seconds since the Record's origin, or steps."""
    axis = signal.time_axis
    if isinstance(axis, OrdinalAxis):
        return np.arange(signal.n_values, dtype=np.float64), "step"
    if isinstance(axis, IrregularAxis):
        return signal.time_offsets_us() / 1e6, "time (s)"
    if isinstance(axis, RegularAxis):
        indices = axis.start_index + np.arange(signal.n_values, dtype=np.float64)
        return (axis.offset_us + indices * float(axis.period_us)) / 1e6, "time (s)"
    raise TimeFValidationError(f"cannot plot a Signal with a {type(axis).__name__}")


def _downsampled(x: np.ndarray, values: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return the minimum and maximum of each bucket, so that a long plot stays small and keeps its spikes."""
    if len(x) <= MAX_PLOT_POINTS:
        return x, values
    edges = np.linspace(0, len(x), _PLOT_BUCKETS + 1).astype(int)
    starts, ends = edges[:-1], edges[1:] - 1
    lowest = np.minimum.reduceat(np.where(np.isnan(values), np.inf, values), starts, axis=0)
    highest = np.maximum.reduceat(np.where(np.isnan(values), -np.inf, values), starts, axis=0)
    lowest[np.isinf(lowest)] = np.nan
    highest[np.isinf(highest)] = np.nan
    bucket_x = np.column_stack([x[starts], x[ends]]).ravel()
    bucket_values = np.stack([lowest, highest], axis=1).reshape(-1, values.shape[1])
    return bucket_x, bucket_values


def _write_plot(signal: Signal, path: Path, plot_format: PlotFormat) -> None:
    """Plot the Signal into a file whose bytes depend only on the values and the matplotlib version.

    Raises:
        ImportError: If matplotlib is not installed.
    """
    try:
        import matplotlib  # ruff: ignore[import-outside-top-level] - an optional extra
        from matplotlib import style  # ruff: ignore[import-outside-top-level] - an optional extra
        from matplotlib.figure import Figure  # ruff: ignore[import-outside-top-level] - an optional extra
    except ImportError as error:
        raise ImportError("prompt snapshot plots need matplotlib; install timenet[plot]") from error

    x, label = _x(signal)
    x, values = _downsampled(x, _values(signal))
    # Start from matplotlib's defaults, so that a user's matplotlibrc does not change the plot.
    with (
        style.context("default"),
        matplotlib.rc_context({"svg.hashsalt": "timenet", "svg.fonttype": "none"}),
    ):
        figure = Figure(figsize=(8, 1.8))
        axes = figure.add_subplot()
        axes.plot(x, values, linewidth=1)
        axes.set_xlabel(label)
        axes.set_title(f"{signal.name}: {signal.n_values} values", loc="left")
        axes.grid(alpha=0.3)
        figure.tight_layout()
        if plot_format == "svg":
            figure.savefig(path, format="svg", metadata={"Date": None})
        else:
            figure.savefig(path, format="png", dpi=_PNG_DPI, metadata={"Software": None})
