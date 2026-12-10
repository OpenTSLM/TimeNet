"""How a renderer lists the options of a label set, and what the reply holds.

Each style setting is a :class:`~enum.StrEnum`, so a config file can give it as a string. Its ``RANDOM`` member lets
the seed pick a value per task.
"""

from collections.abc import Callable
import dataclasses
from dataclasses import dataclass
from enum import StrEnum
import string
from typing import TypeVar

import roman

from timenet.errors import TimeFValidationError
from timenet.prompts.render import RenderContext


_E = TypeVar("_E", bound=StrEnum)


class OptionBullet(StrEnum):
    """The bullet at the start of each option line."""

    NONE = "none"
    """No bullet."""
    DASH = "dash"
    """``- light``."""
    ASTERISK = "asterisk"
    """``* light``."""
    RANDOM = "random"
    """The seed picks one of the others per task."""


class OptionMarker(StrEnum):
    """The marker in front of each option, which a reply can give instead of the name."""

    NONE = "none"
    """No marker."""
    NUMBERS = "numbers"
    """``1``, ``2``, and so on, with no limit."""
    UPPER_LETTERS = "upper_letters"
    """``A`` to ``Z``, for at most 26 options."""
    LOWER_LETTERS = "lower_letters"
    """``a`` to ``z``, for at most 26 options."""
    UPPER_ROMAN = "upper_roman"
    """``I``, ``II``, ``III``, ``IV``, and so on, for at most 4999 options."""
    LOWER_ROMAN = "lower_roman"
    """``i``, ``ii``, ``iii``, ``iv``, and so on, for at most 4999 options."""
    RANDOM = "random"
    """The seed picks one of the others that fits the label set and the reply, per task."""


class OptionMarkerSeparator(StrEnum):
    """The characters around a marker."""

    DOT = "dot"
    """``A.``."""
    PAREN = "paren"
    """``A)``."""
    PARENS = "parens"
    """``(A)``."""
    BRACKETS = "brackets"
    """``[A]``."""
    RANDOM = "random"
    """The seed picks one of the others per task."""


class OptionReplyFormat(StrEnum):
    """What the reply gives for each label."""

    NAME = "name"
    """The label's name, such as ``sleep``."""
    MARKER = "marker"
    """The marker of the option, such as ``B``."""
    MARKER_AND_NAME = "marker_and_name"
    """The marker with its separator and the name, such as ``B) sleep``."""
    RANDOM = "random"
    """The seed picks one of the others that fits the marker, per task."""


@dataclass(frozen=True, slots=True, init=False, repr=False)
class OptionSettings:
    """How a renderer lists the options of a label set, and how the reply gives them."""

    show: bool
    """List the options after the question."""
    shuffle: bool
    """List the options in an order that the seed and the task's ID fix."""
    bullet: OptionBullet
    """The bullet at the start of each option line."""
    marker: OptionMarker
    """The marker in front of each option, such as ``A)``."""
    marker_separator: OptionMarkerSeparator
    """The characters around a marker, such as the ``)`` of ``A)``."""
    reply_format: OptionReplyFormat
    """Whether the reply gives the name of each label, its marker, or both."""

    def __init__(  # ruff: ignore[too-many-arguments] - one keyword per setting, as a config gives them
        self,
        *,
        show: bool = True,
        shuffle: bool = False,
        bullet: OptionBullet | str = OptionBullet.DASH,
        marker: OptionMarker | str = OptionMarker.NONE,
        marker_separator: OptionMarkerSeparator | str = OptionMarkerSeparator.PAREN,
        reply_format: OptionReplyFormat | str = OptionReplyFormat.NAME,
    ) -> None:
        """Check the settings and turn each string into its enum member.

        Args:
            show: List the options after the question. Turn it off for a dataset whose prompts list the options,
                such as TSAQA.
            shuffle: List the options in an order that the seed and the task's ID fix. A task's own prompt keeps
                its text.
            bullet: The bullet at the start of each option line.
            marker: The marker in front of each option, such as ``A)``. A marker needs ``show``.
            marker_separator: The characters around a marker, such as the ``)`` of ``A)``.
            reply_format: Whether the reply gives the name of each label, its marker, or both.

        Each style setting also takes its value as a string, such as ``"upper_letters"``.

        Raises:
            TimeFValidationError: If a style setting is unknown, a marker reply has no marker, or a marker is set
                without ``show``.
        """
        # The settings are frozen, so __init__ sets each field through object.__setattr__.
        object.__setattr__(self, "show", show)
        object.__setattr__(self, "shuffle", shuffle)
        object.__setattr__(self, "bullet", _member(OptionBullet, "bullet", bullet))
        object.__setattr__(self, "marker", _member(OptionMarker, "marker", marker))
        object.__setattr__(
            self, "marker_separator", _member(OptionMarkerSeparator, "marker_separator", marker_separator)
        )
        object.__setattr__(self, "reply_format", _member(OptionReplyFormat, "reply_format", reply_format))
        if self.marker is OptionMarker.NONE and self.reply_format in _MARKER_REPLIES:
            raise TimeFValidationError(
                f"a reply format of {self.reply_format.value!r} needs a marker, but the option marker is 'none'"
            )
        if self.marker is not OptionMarker.NONE and not self.show:
            raise TimeFValidationError(
                f"option marker {self.marker.value!r} needs the options listed, but show is False"
            )

    def __repr__(self) -> str:
        enums = ("bullet", "marker", "marker_separator", "reply_format")
        fields = [f"show={self.show}", f"shuffle={self.shuffle}"]
        fields += [f"{name}={type(value).__name__}.{value.name}" for name in enums for value in [getattr(self, name)]]
        return f"{type(self).__name__}({', '.join(fields)})"


def _member(enum: type[_E], name: str, value: _E | str) -> _E:
    """Return the member of ``enum`` that ``value`` names.

    Raises:
        TimeFValidationError: If ``value`` names no member.
    """
    try:
        return enum(value)
    except ValueError:
        allowed = ", ".join(repr(item.value) for item in enum)
        raise TimeFValidationError(f"option {name} {value!r} is not one of {allowed}") from None


_MARKER_REPLIES = {OptionReplyFormat.MARKER, OptionReplyFormat.MARKER_AND_NAME}
_LARGEST_ROMAN_NUMBER = 4999
"""The largest number that ``roman.toRoman`` converts. The library checks it inline and exports no constant."""
_MARKER_LIMITS = {
    OptionMarker.UPPER_LETTERS: len(string.ascii_uppercase),
    OptionMarker.LOWER_LETTERS: len(string.ascii_lowercase),
    OptionMarker.UPPER_ROMAN: _LARGEST_ROMAN_NUMBER,
    OptionMarker.LOWER_ROMAN: _LARGEST_ROMAN_NUMBER,
}


# The helpers below take resolved settings, without ``RANDOM``. Only the renderer calls them, after it resolved them.
_MARKER_OF_NUMBER: dict[OptionMarker, Callable[[int], str]] = {
    OptionMarker.NUMBERS: str,
    OptionMarker.UPPER_LETTERS: lambda number: string.ascii_uppercase[number - 1],
    OptionMarker.LOWER_LETTERS: lambda number: string.ascii_lowercase[number - 1],
    OptionMarker.UPPER_ROMAN: roman.toRoman,
    OptionMarker.LOWER_ROMAN: lambda number: roman.toRoman(number).lower(),
}
_MARKER_FORMATS = {
    OptionMarkerSeparator.DOT: "{}.",
    OptionMarkerSeparator.PAREN: "{})",
    OptionMarkerSeparator.PARENS: "({})",
    OptionMarkerSeparator.BRACKETS: "[{}]",
}
_BULLET_PREFIXES = {OptionBullet.NONE: "", OptionBullet.DASH: "- ", OptionBullet.ASTERISK: "* "}


def _option_markers(marker: OptionMarker, count: int) -> list[str]:
    """Return the markers of ``count`` options in a marker style, such as ``["A", "B", "C"]``.

    Raises:
        TimeFValidationError: If the label set has more options than the style fits.
    """
    if count > (limit := _MARKER_LIMITS.get(marker, count)):
        raise TimeFValidationError(f"{marker.value} markers fit at most {limit} options, but the label set has {count}")
    return [_MARKER_OF_NUMBER[marker](number) for number in range(1, count + 1)]


def _marker_with_separator(marker: str, separator: OptionMarkerSeparator) -> str:
    """Return the marker with its separator, such as ``A)`` or ``(A)``."""
    return _MARKER_FORMATS[separator].format(marker)


def _option_prefixes(settings: OptionSettings, count: int) -> list[str]:
    """Return what goes in front of the name of each of ``count`` options: its bullet and marker, such as ``"- A) "``.

    Raises:
        TimeFValidationError: If the label set has more options than the marker style fits.
    """  # ruff: ignore[docstring-extraneous-exception] - raised by _option_markers
    bullet = _BULLET_PREFIXES[settings.bullet]
    if settings.marker is OptionMarker.NONE:
        return [bullet] * count
    markers = _option_markers(settings.marker, count)
    return [f"{bullet}{_marker_with_separator(marker, settings.marker_separator)} " for marker in markers]


def resolve_option_settings(settings: OptionSettings, label_count: int, ctx: RenderContext) -> OptionSettings:
    """Return the settings with each ``RANDOM`` style drawn from its own stream of ``ctx``.

    A fixed style stays as it is and draws nothing. Each draw keeps only the values that fit: a marker style only
    if it fits the number of labels, no ``NONE`` marker for a marker reply, and a reply format drawn last, among
    those that fit the drawn marker. So the result never builds a prompt that cannot be answered. The candidates
    keep the order of their enum.

    Args:
        settings: The renderer's settings.
        label_count: The number of labels in the label set.
        ctx: The context that :func:`~timenet.prompts.render` passes.

    Returns:
        The settings without ``RANDOM``.
    """
    bullet = settings.bullet
    if bullet is OptionBullet.RANDOM:
        bullet = ctx.rng("option_bullet").choice([item for item in OptionBullet if item is not OptionBullet.RANDOM])
    marker = settings.marker
    if marker is OptionMarker.RANDOM:
        markers = [
            item
            for item in OptionMarker
            if item is not OptionMarker.RANDOM
            and label_count <= _MARKER_LIMITS.get(item, label_count)
            and not (item is OptionMarker.NONE and settings.reply_format in _MARKER_REPLIES)
        ]
        marker = ctx.rng("option_marker").choice(markers)
    separator = settings.marker_separator
    if separator is OptionMarkerSeparator.RANDOM:
        separators = [item for item in OptionMarkerSeparator if item is not OptionMarkerSeparator.RANDOM]
        separator = ctx.rng("option_marker_separator").choice(separators)
    reply_format = settings.reply_format
    if reply_format is OptionReplyFormat.RANDOM:
        formats = [item for item in OptionReplyFormat if item is not OptionReplyFormat.RANDOM]
        if marker is OptionMarker.NONE:
            formats = [OptionReplyFormat.NAME]
        reply_format = ctx.rng("option_reply_format").choice(formats)
    return dataclasses.replace(
        settings, bullet=bullet, marker=marker, marker_separator=separator, reply_format=reply_format
    )
