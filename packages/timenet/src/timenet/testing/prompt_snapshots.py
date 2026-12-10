"""Write and check prompt snapshots: a task rendered into Markdown, with an SVG plot per Signal.

A snapshot is a Markdown file and one SVG file per Signal that the Markdown links to. GitHub shows both in a pull
request, so a reviewer sees the rendered prompt and the plots. A test compares them with the committed ones through
syrupy.
"""

from collections.abc import Callable, Mapping
from dataclasses import dataclass
import io
from itertools import count
import math
from pathlib import Path
import re
from types import MappingProxyType
from typing import TYPE_CHECKING
from urllib.parse import quote
import warnings

import numpy as np
import pyarrow as pa

from timenet.dataset import Signal
from timenet.dataset.axis import IrregularAxis, OrdinalAxis, RegularAxis
from timenet.errors import TimeFValidationError
from timenet.prompts.formatting import render_seconds
from timenet.prompts.render import PromptPart, PromptRenderer, TextPart, render
from timenet.prompts.verbose_renderer import VerbosePromptRenderer
from timenet.types import Task


if TYPE_CHECKING:
    from syrupy.assertion import SnapshotAssertion
    from syrupy.extensions.single_file import SingleFileSnapshotExtension


SNAPSHOT_RENDERERS: Mapping[str, PromptRenderer] = MappingProxyType({"verbose": VerbosePromptRenderer()})
"""The renderers used for prompt snapshots of connectors, by the name that starts the name of each snapshot.

Only the verbose renderer, because it writes everything a task holds, so a snapshot shows what could leak into a
prompt.
"""

MAX_PLOT_POINTS = 2000
"""Above this many values, a signal is processed into buckets, and a plot shows a band from the minimum to the maximum, and the median of each bucket instead."""

_PLOT_BUCKETS = 1000
_SAFE_NAME = re.compile(r"[A-Za-z0-9._-]+")
_PLOT_GLOB = "signal-*.svg"
_ANSI_ESCAPE = re.compile(r"\x1b\[[0-9;]*m")
"""A terminal color code, which syrupy writes into a diff even when the output is no terminal."""
_UPDATE_HINT = "Run pytest with --snapshot-update to store the new snapshots."
_CARRIAGE_RETURN_SYMBOL = "\N{SYMBOL FOR CARRIAGE RETURN}"
"""``␍``, which stands for a carriage return in the Markdown of a snapshot.

A raw carriage return is invisible on GitHub and in most editors, and git or an editor can change line endings, so a
committed snapshot could differ on another machine. The symbol shows the reviewer the carriage return, and keeps the
file the same everywhere.
"""


def write_prompt_snapshot(
    task: Task,
    renderer: PromptRenderer,
    directory: Path,
    *,
    dataset: str | None = None,
    description: str | None = None,
) -> None:
    """Render the task and write its snapshot: ``prompt.md`` and an SVG plot per Signal.

    The call creates ``directory`` and removes the SVGs in it that the new ``prompt.md`` does not
    link.

    Args:
        task: A classification task or an answer task in a dataset.
        renderer: The renderer.
        directory: The snapshot folder.
        dataset: The dataset and version to name in the header, such as ``timenet/hello-world@1.0.0``.
        description: What the snapshot shows, for a reviewer, as a paragraph below the title.
    """
    snapshot = _snapshot(task, renderer, dataset, description, plot_file_name=lambda plot: f"{plot}.svg")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "prompt.md").write_bytes(snapshot.markdown.encode("utf-8"))
    for plot, signal in snapshot.plots.items():
        (directory / f"{plot}.svg").write_text(_svg_of(signal), encoding="utf-8")
    for path in directory.glob(_PLOT_GLOB):
        if path.stem not in snapshot.plots:
            path.unlink()


def assert_prompt_snapshot(  # ruff: ignore[too-many-arguments] - the header settings are keywords
    task: Task,
    renderer: PromptRenderer,
    snapshot: "SnapshotAssertion",
    *,
    name: str | None = None,
    dataset: str | None = None,
    description: str | None = None,
) -> None:
    """Compare the snapshot of the task with the one that syrupy stores, or store it under ``--snapshot-update``.

    syrupy stores the Markdown and each SVG plot as a file of its own in ``__snapshots__/<test file>/`` next to the
    test file, and the Markdown links each plot by its file name there. A plot is compared byte for byte. The check
    compares the Markdown and every plot before it fails, so the message names each difference.

    Args:
        task: A classification task or an answer task in a dataset.
        renderer: The renderer.
        snapshot: The ``snapshot`` fixture of syrupy.
        name: Tells the snapshots of one test apart, such as ``verbose-12``, when the test checks several tasks.
        dataset: The dataset and version to name in the header, as for :func:`write_prompt_snapshot`.
        description: What the snapshot shows, as for :func:`write_prompt_snapshot`.

    Raises:
        AssertionError: If the Markdown or a plot differs from the stored one, or is not stored yet. The message
            shows the difference in the Markdown and names each plot.
        ImportError: If syrupy is not installed.
    """  # ruff: ignore[docstring-extraneous-exception] - raised by _snapshot_extensions
    markdown_extension, svg_extension = _snapshot_extensions()
    markdown_snapshot = snapshot.use_extension(markdown_extension)
    svg_snapshot = snapshot.use_extension(svg_extension)

    def stored_file(extension: type["SingleFileSnapshotExtension"], snapshot_name: str) -> Path:
        return Path(extension.get_location(test_location=snapshot.test_location, index=snapshot_name))

    rendered = _snapshot(
        task,
        renderer,
        dataset,
        description,
        plot_file_name=lambda plot: stored_file(svg_extension, _plot_snapshot_name(name, plot)).name,
    )
    problems = []
    markdown_name = name or "prompt"
    if rendered.markdown != markdown_snapshot(name=markdown_name):
        path = stored_file(markdown_extension, markdown_name)
        if path.is_file():
            diff = _ANSI_ESCAPE.sub("", "\n".join(markdown_snapshot.get_assert_diff()))
            problems.append(f"{path.name} differs from the stored Markdown:\n{diff}")
        else:
            problems.append(f"{path.name} is not stored yet")
    for plot, signal in rendered.plots.items():
        plot_name = _plot_snapshot_name(name, plot)
        if _svg_of(signal) != svg_snapshot(name=plot_name):
            path = stored_file(svg_extension, plot_name)
            problems.append(f"{path.name} {'differs from the stored plot' if path.is_file() else 'is not stored yet'}")
    if problems:
        raise AssertionError("\n".join([*problems, _UPDATE_HINT]))


def _plot_snapshot_name(name: str | None, plot: str) -> str:
    """Return the name of a plot's snapshot within its test, such as ``verbose-12-signal-1-x``."""
    return plot if name is None else f"{name}-{plot}"


def _snapshot_extensions() -> tuple[type["SingleFileSnapshotExtension"], type["SingleFileSnapshotExtension"]]:
    """Return the syrupy extensions that store a snapshot's Markdown and its SVG plots.

    Raises:
        ImportError: If syrupy is not installed.
    """
    # syrupy is the optional extra timenet[snapshots], so only a check through syrupy imports it.
    try:
        from syrupy.extensions.image import (  # ruff: ignore[import-outside-top-level] - an optional extra
            SVGImageSnapshotExtension,
        )

        from timenet.testing._syrupy_extensions import (  # ruff: ignore[import-outside-top-level] - an optional extra
            MarkdownSnapshotExtension,
        )
    except ImportError as error:
        raise ImportError("checking prompt snapshots needs syrupy; install timenet[snapshots]") from error
    return MarkdownSnapshotExtension, SVGImageSnapshotExtension


@dataclass(frozen=True)
class _Snapshot:
    """A rendered snapshot, before it is written or compared."""

    markdown: str
    """The Markdown of the snapshot."""
    plots: Mapping[str, Signal]
    """The Signal to plot for each plot name, such as ``signal-1-x``."""


def _snapshot(
    task: Task,
    renderer: PromptRenderer,
    dataset: str | None,
    description: str | None,
    *,
    plot_file_name: Callable[[str], str],
) -> _Snapshot:
    """Return the Markdown of the snapshot, and the Signal to plot for each plot name.

    The Markdown links each plot by ``plot_file_name(plot name)``.
    """
    prompt = render(task, renderer)
    header = f"`{renderer!r}`" if dataset is None else f"`{dataset}` · `{renderer!r}`"
    lines = [f"# Task {task.id}", ""]
    if description is not None:
        lines += [description, ""]
    lines += [header, ""]
    plots: dict[str, Signal] = {}
    numbers = count(1)
    for title, parts in (("Input", prompt.input), ("Target", prompt.target)):
        lines += [f"## {title}", ""]
        for part in parts:
            lines += [*_part_lines(part, numbers, plots, plot_file_name), ""]
    return _Snapshot(markdown="\n".join(lines).rstrip("\n") + "\n", plots=plots)


def _part_lines(
    part: PromptPart, numbers: count, plots: dict[str, Signal], plot_file_name: Callable[[str], str]
) -> list[str]:
    """Return the lines of one part. A Signal part adds its plot to ``plots``."""
    if isinstance(part, TextPart):
        return _code_block(part.text)
    signal = part.signal
    span = signal.span_us
    extent = f"{signal.n_values} steps" if span is None else f"{render_seconds(span[0])}-{render_seconds(span[1])} s"
    description = f"{signal.name}, {extent}, {signal.n_values} values"
    # "--" would end the HTML comment early.
    lines = [f"<!-- signal: {description.replace('--', '- -')} -->"]
    number = next(numbers)
    if _can_plot(signal):
        name = signal.name if _SAFE_NAME.fullmatch(signal.name) else None
        plot = f"signal-{number}-{name}" if name else f"signal-{number}"
        plots[plot] = signal
        # A syrupy file name holds square brackets, and a test ID can hold a "#", so the link encodes them.
        lines.append(f"![{signal.name}]({quote(plot_file_name(plot))})")
    else:
        lines.append(f"*Not plotted: dtype {signal.spec.dtype}, value shape {signal.spec.value_shape}.*")
    if part.caption:
        lines += ["", *_code_block(part.caption)]
    return lines


def _code_block(text: str) -> list[str]:
    """Return the text in a fenced code block whose fence is longer than any run of backticks in it.

    A carriage return shows as ``␍``, so that a reviewer sees it and git keeps the file as written.
    """
    text = text.replace("\r", _CARRIAGE_RETURN_SYMBOL)
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    return [f"{fence}text", text, fence]


def _can_plot(signal: Signal) -> bool:
    """Return whether a Signal holds numbers with at most one value dimension."""
    dtype = signal.spec.dtype
    return (
        dtype not in {"str", "enum"} and np.issubdtype(np.dtype(dtype), np.number) and len(signal.spec.value_shape) <= 1
    )


def _values_as_floats(signal: Signal) -> np.ndarray:
    """Return the values as floats, one column per value component, with NaN where a value is missing."""
    values = signal.to_arrow()
    if isinstance(values, pa.ExtensionArray):
        values = values.storage
    if not pa.types.is_fixed_size_list(values.type):
        return values.cast(pa.float64()).fill_null(np.nan).to_numpy().reshape(-1, 1)
    # Fill each missing step first: flatten() drops the slots of a null list, which would shift the later steps.
    width = values.type.list_size
    floats = values.cast(pa.list_(pa.float64(), width)).fill_null([np.nan] * width)
    return floats.flatten().fill_null(np.nan).to_numpy().reshape(-1, width)


def _x_axis(signal: Signal) -> tuple[np.ndarray, str]:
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


@dataclass(frozen=True)
class _BucketSummary:
    """The values of a long Signal, summarized per bucket of neighboring values, for its plot."""

    middle: np.ndarray
    """The x position of each bucket: the middle between its first and its last value."""
    lowest: np.ndarray
    """The minimum of each bucket, one column per value component."""
    median: np.ndarray
    """The median of each bucket, one column per value component."""
    highest: np.ndarray
    """The maximum of each bucket, one column per value component."""


def _split_into_buckets(values: np.ndarray, size: int) -> np.ndarray:
    """Return the values as buckets of ``size`` neighboring values, with shape ``(buckets, size, components)``.

    The last bucket can be shorter. It is padded with NaN, which the summary ignores like a missing value.
    """
    count = math.ceil(len(values) / size)
    padded = np.full((count * size, values.shape[1]), np.nan)
    padded[: len(values)] = values
    return padded.reshape(count, size, values.shape[1])


def _summarize_buckets(x: np.ndarray, values: np.ndarray) -> _BucketSummary:
    """Split the values into at most ``_PLOT_BUCKETS`` buckets, and summarize each bucket.

    A missing value does not count. A bucket of only missing values gives NaN, so that its plot has a gap.

    Returns:
        The middle, the minimum, the median and the maximum of each bucket.
    """
    size = math.ceil(len(values) / _PLOT_BUCKETS)
    buckets = _split_into_buckets(values, size)
    first = np.arange(len(buckets)) * size
    last = np.minimum(first + size, len(values)) - 1
    with warnings.catch_warnings():
        # A bucket of only missing values warns, and gives the NaN that the plot shows as a gap.
        warnings.simplefilter("ignore", RuntimeWarning)
        return _BucketSummary(
            middle=(x[first] + x[last]) / 2,
            lowest=np.nanmin(buckets, axis=1),
            median=np.nanmedian(buckets, axis=1),
            highest=np.nanmax(buckets, axis=1),
        )


_PATH_DATA = re.compile(r'd="([^"]*)"')
"""The ``d`` attribute of an SVG path, which lists its points."""
_SPACE_BETWEEN_TAGS = re.compile(r">\s+<")
"""Line breaks and indentation between two SVG tags."""


def _join_path_points(path_data: re.Match[str]) -> str:
    """Return a path's ``d`` attribute with all its points on one line."""
    points = path_data.group(1).split()
    return f'd="{" ".join(points)}"'


def _compact_svg(svg: str) -> str:
    """Return the same SVG image as two lines of text, so that a review tool counts two lines per plot.

    matplotlib writes each point of a path on a line of its own, so a long plot has thousands of lines.

    Returns:
        The SVG with each path on one line and no whitespace between tags.
    """
    svg = _PATH_DATA.sub(_join_path_points, svg)
    return _SPACE_BETWEEN_TAGS.sub("><", svg)


def _svg_of(signal: Signal) -> str:
    """Return a plot of the Signal as SVG text that depends only on the values and the matplotlib version.

    Raises:
        ImportError: If matplotlib is not installed.
    """
    # matplotlib is the optional extra timenet[snapshots]. The rest of timenet.testing does not need it, so a top-level
    # import would make every user of the test helpers install it.
    try:
        import matplotlib  # ruff: ignore[import-outside-top-level] - an optional extra
        from matplotlib import style  # ruff: ignore[import-outside-top-level] - an optional extra
        from matplotlib.figure import Figure  # ruff: ignore[import-outside-top-level] - an optional extra
    except ImportError as error:
        raise ImportError("prompt snapshot plots need matplotlib; install timenet[snapshots]") from error

    x, label = _x_axis(signal)
    values = _values_as_floats(signal)
    # Start from matplotlib's defaults, so that a user's matplotlibrc does not change the plot.
    with (
        style.context("default"),
        matplotlib.rc_context({"svg.hashsalt": "timenet", "svg.fonttype": "none"}),
    ):
        figure = Figure(figsize=(8, 1.8))
        axes = figure.add_subplot()
        title = f"{signal.name}: {signal.n_values} values"
        if len(x) <= MAX_PLOT_POINTS:
            axes.plot(x, values, linewidth=1)
        else:
            summary = _summarize_buckets(x, values)
            for column in range(values.shape[1]):
                color = f"C{column}"
                axes.fill_between(
                    summary.middle,
                    summary.lowest[:, column],
                    summary.highest[:, column],
                    color=color,
                    alpha=0.3,
                    linewidth=0,
                )
                axes.plot(summary.middle, summary.median[:, column], color=color, linewidth=1)
            title += f", min-max band and median of {len(summary.middle)} buckets"
        axes.set_xlabel(label)
        axes.set_title(title, loc="left")
        axes.grid(alpha=0.3)
        figure.tight_layout()
        svg = io.StringIO()
        figure.savefig(svg, format="svg", metadata={"Date": None})
    return _compact_svg(svg.getvalue())
