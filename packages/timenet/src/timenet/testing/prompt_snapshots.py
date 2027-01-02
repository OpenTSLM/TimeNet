"""Render task prompts and complete source records for snapshot tests.

Rendered text is stored in ``prompt.md`` or ``record.md``, with links to one SVG plot per signal.
"""

from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass
import difflib
import io
from itertools import count
import math
from pathlib import Path
from pprint import pformat
import re
import tempfile
from types import MappingProxyType
from typing import TYPE_CHECKING
import warnings

import numpy as np
import pyarrow as pa
from pydantic import JsonValue

from timenet.dataset import Record, Signal, Source
from timenet.dataset.axis import IrregularAxis, OrdinalAxis, RegularAxis
from timenet.errors import TimeFValidationError
from timenet.json import JsonMapping
from timenet.prompts.formatting import render_seconds
from timenet.prompts.render import PromptBuilder, PromptPart, PromptRenderer, TextPart, render
from timenet.prompts.verbose_renderer import VerbosePromptRenderer, render_annotations, render_source
from timenet.prompts.views import build_record_view
from timenet.types import Annotation, Task


if TYPE_CHECKING:
    from matplotlib.axes import Axes


SNAPSHOT_RENDERERS: Mapping[str, PromptRenderer] = MappingProxyType({"verbose": VerbosePromptRenderer()})
"""The renderers used for prompt snapshots of connectors, by the name of their snapshot folder.

Only the verbose renderer, because it writes everything a task holds, so a snapshot shows what could leak into a
prompt.
"""

MAX_PLOT_POINTS = 2000
"""Above this many values, a signal is processed into buckets, and a plot shows a band from the minimum to the maximum, and the median of each bucket instead."""

_PLOT_BUCKETS = 1000
_MAX_PLAIN_ITEMS = 30
"""How many items ``record.md`` shows of a metadata list of plain values."""
_MAX_NESTED_ITEMS = 3
"""How many items ``record.md`` shows of a metadata list that holds mappings or lists."""
UPDATE_FLAG = "--update-prompt-snapshots"
"""The pytest flag of :mod:`timenet.testing.pytest_plugin` that rewrites the snapshots."""
_SAFE_NAME = re.compile(r"[A-Za-z0-9._-]+")
_PLOT_GLOB = "signal-*.svg"
_MIN_TICK_GAP = 0.05
"""How close an automatic tick may come to the start or the end of the span, as a share of the span. A closer tick
is dropped, so that its label does not overlap the label of the start or the end."""
_CARRIAGE_RETURN_SYMBOL = "\N{SYMBOL FOR CARRIAGE RETURN}"
"""``␍``, which stands for a carriage return in ``prompt.md``.

A raw carriage return is invisible on GitHub and in most editors, and git or an editor can change line endings, so a
committed snapshot could differ on another machine. The symbol shows the reviewer the carriage return, and keeps the
file the same everywhere.
"""


def write_prompt_snapshot(  # ruff: ignore[too-many-arguments] - the header settings are keywords
    task: Task,
    renderer: PromptRenderer,
    directory: Path,
    *,
    title: str | None = None,
    dataset: str | None = None,
    description: str | None = None,
) -> None:
    """Rendered Markdown and signal plots are written to the snapshot folder.

    Old signal plots are removed if they are no longer referenced.

    Args:
        task: The task to render.
        renderer: The renderer used for the sample.
        directory: The folder for ``prompt.md`` and its SVGs.
        title: The Markdown heading. By default, the task ID is used.
        dataset: The dataset and version shown in the heading section.
        description: Review text shown below the heading.
    """
    _write_snapshot(_prompt_snapshot(task, renderer, title, dataset, description), directory / "prompt.md")


def write_record_snapshot(
    record: Record,
    directory: Path,
    *,
    title: str | None = None,
    dataset: str | None = None,
    description: str | None = None,
) -> None:
    """Write a complete record with its annotations, metadata and signal plots to record.md."""
    _write_snapshot(_record_snapshot(record, title, dataset, description), directory / "record.md")


def _write_snapshot(snapshot: "_Snapshot", path: Path) -> None:
    directory = path.parent
    directory.mkdir(parents=True, exist_ok=True)
    path.write_bytes(snapshot.markdown.encode("utf-8"))
    for name, signal in snapshot.plots.items():
        _write_svg(signal, directory / name)
    for plot in directory.glob(_PLOT_GLOB):
        if plot.name not in snapshot.plots:
            plot.unlink()


def assert_prompt_snapshot(  # ruff: ignore[too-many-arguments] - the header settings are keywords
    task: Task,
    renderer: PromptRenderer,
    directory: Path,
    *,
    update: bool,
    title: str | None = None,
    dataset: str | None = None,
    description: str | None = None,
) -> None:
    """Rendered Markdown and SVGs are compared with the committed files.

    Args:
        task: The task to render.
        renderer: The renderer used for the sample.
        directory: The snapshot folder.
        update: If true, the snapshot files are replaced.
        title: The Markdown heading, as for :func:`write_prompt_snapshot`.
        dataset: The dataset and version, as for :func:`write_prompt_snapshot`.
        description: Review text, as for :func:`write_prompt_snapshot`.

    Raises:
        AssertionError: If the Markdown or plots are missing or differ, or if
            extra plots are present. Differences are reported together.
    """  # ruff: ignore[docstring-extraneous-exception] - raised by _assert_snapshot
    snapshot = _prompt_snapshot(task, renderer, title, dataset, description)
    _assert_snapshot(snapshot, directory / "prompt.md", update=update)


def assert_record_snapshot(  # ruff: ignore[too-many-arguments] - header settings are keywords
    record: Record,
    directory: Path,
    *,
    update: bool,
    title: str | None = None,
    dataset: str | None = None,
    description: str | None = None,
) -> None:
    """Compare a record and its plots with the committed files, or update them."""
    snapshot = _record_snapshot(record, title, dataset, description)
    _assert_snapshot(snapshot, directory / "record.md", update=update)


def _assert_snapshot(snapshot: "_Snapshot", path: Path, *, update: bool) -> None:
    if update:
        _write_snapshot(snapshot, path)
        return
    directory = path.parent
    if not path.is_file():
        raise AssertionError(f"no {path.stem} snapshot at {path}, run pytest with {UPDATE_FLAG} to write it")
    problems = []
    committed = path.read_bytes().decode("utf-8")
    if committed != snapshot.markdown:
        diff = difflib.unified_diff(
            committed.splitlines(keepends=True), snapshot.markdown.splitlines(keepends=True), "committed", "rendered"
        )
        problems.append(f"{path} differs from the rendered {path.stem}:\n{''.join(diff)}")
    missing = [name for name in snapshot.plots if not (directory / name).is_file()]
    if missing:
        problems.append(f"{path} links the missing plots {missing}")
    unlinked = sorted(plot.name for plot in directory.glob(_PLOT_GLOB) if plot.name not in snapshot.plots)
    if unlinked:
        problems.append(f"{path} does not link the plots {unlinked}")
    differing = _differing_svg_plots(
        directory, {name: signal for name, signal in snapshot.plots.items() if name not in missing}
    )
    if differing:
        problems.append(f"the SVG plots {differing} in {directory} differ from the rendered {path.stem}")
    if problems:
        raise AssertionError("\n".join([*problems, f"Run pytest with {UPDATE_FLAG} to update the snapshot."]))


def _differing_svg_plots(directory: Path, plots: Mapping[str, Signal]) -> list[str]:
    """Plot each Signal again, and return the names of the SVG files in ``directory`` whose bytes differ."""
    with tempfile.TemporaryDirectory() as scratch:
        differing = []
        for name, signal in plots.items():
            rendered = Path(scratch) / name
            _write_svg(signal, rendered)
            if rendered.read_bytes() != (directory / name).read_bytes():
                differing.append(name)
    return differing


@dataclass(frozen=True)
class _Snapshot:
    """A rendered snapshot, before it is written or compared."""

    markdown: str
    """The content of ``prompt.md``."""
    plots: Mapping[str, Signal]
    """The Signal to plot for each SVG file name that ``prompt.md`` links."""


def _prompt_snapshot(
    task: Task, renderer: PromptRenderer, title: str | None, dataset: str | None, description: str | None
) -> _Snapshot:
    prompt = render(task, renderer)
    header = f"`{renderer!r}`" if dataset is None else f"`{dataset}` · `{renderer!r}`"
    return _snapshot(
        title or f"Task {task.id}", description, header, (("Input", prompt.input), ("Target", prompt.target))
    )


def _record_snapshot(record: Record, title: str | None, dataset: str | None, description: str | None) -> _Snapshot:
    view = build_record_view(record, None, tuple(record.walk_annotations()))
    content = PromptBuilder().add_text(f"Start time: {_describe_start_time(record)}")
    content += render_annotations(view.annotations, 0)
    for source in view.sources:
        content += render_source(source, 0)
    header = f"`{dataset}`" if dataset is not None else None
    sections: list[tuple[str | None, Iterable[PromptPart]]] = [(None, content.build())]
    # The view has no metadata, so that it cannot reach a prompt. Read it from the Record.
    if metadata := tuple(_record_metadata(record)):
        sections.append(("Metadata", metadata))
    return _snapshot(title or f"Record {record.id}", description, header, sections)


def _describe_start_time(record: Record) -> str:
    timestamp = record.start_time.timestamp
    if timestamp is None:
        return "not set"
    return str(np.datetime_as_string(np.datetime64(timestamp, "us"), timezone="UTC"))


def _record_metadata(record: Record) -> Iterator[TextPart]:
    """Yield the metadata of the Record, its Sources, its Signals and their annotations, one part per owner."""
    yield from _owner_metadata("Record", record.metadata, record.annotations)
    for source in sorted(record.sources, key=lambda source: source.name):
        yield from _source_metadata(source, source.name)


def _source_metadata(source: Source, path: str) -> Iterator[TextPart]:
    """Yield the metadata of a Source and everything below it. ``path`` holds the names of its parents and its own."""
    yield from _owner_metadata(f"Source {path}", source.metadata, source.annotations)
    for signal in sorted(source.signals, key=lambda signal: signal.name):
        yield from _owner_metadata(f"Signal {path} / {signal.name}", signal.metadata, signal.annotations)
    for child in sorted(source.sources, key=lambda child: child.name):
        yield from _source_metadata(child, f"{path} / {child.name}")


def _owner_metadata(owner: str, metadata: JsonMapping, annotations: Iterable[Annotation]) -> Iterator[TextPart]:
    """Yield the metadata of one owner and of its annotations. Empty metadata is left out."""
    if metadata:
        yield _metadata_part(owner, metadata)
    for annotation in annotations:
        if annotation.metadata:
            yield _metadata_part(f"{owner}, annotation {annotation.key}", annotation.metadata)
        if annotation.occurrence_metadata:
            yield _metadata_part(f"{owner}, occurrence of annotation {annotation.key}", annotation.occurrence_metadata)


def _metadata_part(label: str, metadata: JsonMapping) -> TextPart:
    return TextPart(f"{label}:\n{pformat(_shorten_lists(metadata), width=100, compact=True)}")


def _shorten_lists(value: JsonValue) -> JsonValue:
    """Cut long lists, and say how many items are left out. Mappings keep all keys, so that no field is hidden."""
    if isinstance(value, dict):
        return {key: _shorten_lists(item) for key, item in value.items()}
    if not isinstance(value, list):
        return value
    nested = any(isinstance(item, dict | list) for item in value)
    limit = _MAX_NESTED_ITEMS if nested else _MAX_PLAIN_ITEMS
    shortened = [_shorten_lists(item) for item in value[:limit]]
    if len(value) > limit:
        shortened.append(f"… {len(value) - limit} more")
    return shortened


def _snapshot(
    title: str, description: str | None, header: str | None, sections: Iterable[tuple[str | None, Iterable[PromptPart]]]
) -> _Snapshot:
    lines = [f"# {title}", ""]
    if description is not None:
        lines += [description, ""]
    if header is not None:
        lines += [header, ""]
    plots: dict[str, Signal] = {}
    numbers = count(1)
    for section, parts in sections:
        if section is not None:
            lines += [f"## {section}", ""]
        for part in parts:
            lines += [*_part_lines(part, numbers, plots), ""]
    return _Snapshot(markdown="\n".join(lines).rstrip("\n") + "\n", plots=plots)


def _part_lines(part: PromptPart, numbers: count, plots: dict[str, Signal]) -> list[str]:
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
        file_name = f"signal-{number}-{name}.svg" if name else f"signal-{number}.svg"
        plots[file_name] = signal
        lines.append(f"![{signal.name}]({file_name})")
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


_PATH_DATA = re.compile(r'\bd="([^"]*)"')
"""The ``d`` attribute of an SVG path, which lists its points."""
_SPACE_BETWEEN_TAGS = re.compile(r">\s+<")
"""Line breaks and indentation between two SVG tags."""


def _join_and_round_path_points(path_data: re.Match[str]) -> str:
    """Return a path's ``d`` attribute with all its points on one line, and each coordinate rounded."""
    tokens = [_round_path_coordinate(token) for token in path_data.group(1).split()]
    return f'd="{" ".join(tokens)}"'


def _round_path_coordinate(token: str) -> str:
    """Return a coordinate of a path rounded to a tenth of a point, or a path command such as ``M`` unchanged.

    matplotlib writes six decimals. A tenth of a point is below what a reader sees on a plot of this size, and the
    shorter numbers make a plot about a quarter smaller.
    """
    if token.isalpha():
        return token
    # Adding 0.0 turns a rounded -0.0 into 0.0.
    return f"{round(float(token), 1) + 0.0:.1f}".removesuffix(".0")


def _compact_svg(svg: str) -> str:
    """Return the SVG image as two lines of text, so that a review tool counts two lines per plot.

    matplotlib writes each point of a path on a line of its own, so a long plot has thousands of lines.

    Returns:
        The SVG with each path on one line, its coordinates rounded to a tenth of a point, and no whitespace
        between tags.
    """
    svg = _PATH_DATA.sub(_join_and_round_path_points, svg)
    return _SPACE_BETWEEN_TAGS.sub("><", svg)


def _mark_the_span(axes: "Axes", start_s: float, end_s: float) -> None:
    """Let the x-axis run over the span and matplotlib's margin on both sides, with a tick at its start and its end.

    The last value of a regular Signal lies one period before the end of its span. Without the end tick, the axis
    stops near the last value, and the span looks cut short.
    """
    margin = axes.get_xmargin() * (end_s - start_s)
    axes.set_xlim(start_s - margin, end_s + margin)
    gap = _MIN_TICK_GAP * (end_s - start_s)
    inner_ticks = _drop_ticks_outside_span(axes.get_xticks(), start_s + gap, end_s - gap)
    axes.set_xticks([start_s, *inner_ticks, end_s])


def _drop_ticks_outside_span(ticks: Iterable[float], start_s: float, end_s: float) -> list[float]:
    """Return the ticks that lie strictly between ``start_s`` and ``end_s``."""
    return [tick for tick in ticks if start_s < tick < end_s]


def _write_svg(signal: Signal, path: Path) -> None:
    """Plot the Signal into an SVG file whose bytes depend only on the values and the matplotlib version.

    Raises:
        ImportError: If matplotlib is not installed.
    """
    # matplotlib is the optional extra timenet[plot]. The rest of timenet.testing does not need it, so a top-level
    # import would make every user of the test helpers install it.
    try:
        import matplotlib  # ruff: ignore[import-outside-top-level] - an optional extra
        from matplotlib import style  # ruff: ignore[import-outside-top-level] - an optional extra
        from matplotlib.figure import Figure  # ruff: ignore[import-outside-top-level] - an optional extra
    except ImportError as error:
        raise ImportError("prompt snapshot plots need matplotlib; install timenet[plot]") from error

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
        if signal.span_us is not None:
            start_us, end_us = signal.span_us
            _mark_the_span(axes, start_us / 1e6, end_us / 1e6)
        axes.set_xlabel(label)
        axes.set_title(title, loc="left")
        axes.grid(alpha=0.3)
        figure.tight_layout()
        svg = io.StringIO()
        figure.savefig(svg, format="svg", metadata={"Date": None})
    path.write_text(_compact_svg(svg.getvalue()), encoding="utf-8")
