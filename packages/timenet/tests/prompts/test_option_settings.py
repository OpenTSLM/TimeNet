import pytest

from timenet.errors import TimeFValidationError
from timenet.prompts.option_settings import (
    OptionBullet,
    OptionMarker,
    OptionMarkerSeparator,
    OptionReplyFormat,
    OptionSettings,
    bullet_prefix,
    marker_with_separator,
    option_markers,
)


def test_numbers_count_past_nine():
    assert option_markers(OptionMarker.NUMBERS, 11) == [str(n) for n in range(1, 12)]


def test_letters():
    assert option_markers(OptionMarker.UPPER_LETTERS, 3) == ["A", "B", "C"]
    assert option_markers(OptionMarker.LOWER_LETTERS, 3) == ["a", "b", "c"]


def test_letters_stop_at_26():
    assert option_markers(OptionMarker.UPPER_LETTERS, 26)[-1] == "Z"
    with pytest.raises(TimeFValidationError, match="at most 26"):
        option_markers(OptionMarker.UPPER_LETTERS, 27)


def test_roman_numerals():
    upper = option_markers(OptionMarker.UPPER_ROMAN, 14)

    assert [upper[i] for i in (0, 3, 8, 13)] == ["I", "IV", "IX", "XIV"]
    assert option_markers(OptionMarker.LOWER_ROMAN, 40)[-1] == "xl"


def test_roman_numerals_stop_at_4999():
    assert option_markers(OptionMarker.UPPER_ROMAN, 4999)[-1] == "MMMMCMXCIX"
    with pytest.raises(TimeFValidationError, match="at most 4999"):
        option_markers(OptionMarker.LOWER_ROMAN, 5000)


@pytest.mark.parametrize("marker", [OptionMarker.NONE, OptionMarker.RANDOM])
def test_option_markers_needs_a_concrete_style(marker):
    with pytest.raises(TimeFValidationError):
        option_markers(marker, 3)


@pytest.mark.parametrize(
    ("separator", "text"),
    [
        (OptionMarkerSeparator.DOT, "A."),
        (OptionMarkerSeparator.PAREN, "A)"),
        (OptionMarkerSeparator.PARENS, "(A)"),
        (OptionMarkerSeparator.BRACKETS, "[A]"),
    ],
)
def test_marker_with_separator(separator, text):
    assert marker_with_separator("A", separator) == text


def test_bullet_prefix():
    bullets = (OptionBullet.DASH, OptionBullet.ASTERISK, OptionBullet.NONE)

    assert [bullet_prefix(bullet) for bullet in bullets] == ["- ", "* ", ""]


def test_option_settings_take_strings():
    assert OptionSettings(marker="upper_letters").marker is OptionMarker.UPPER_LETTERS


def test_option_settings_reject_an_unknown_value():
    with pytest.raises(TimeFValidationError, match="upper_letters"):
        OptionSettings(marker="upper")


@pytest.mark.parametrize("reply_format", [OptionReplyFormat.MARKER, OptionReplyFormat.MARKER_AND_NAME])
def test_a_marker_reply_needs_a_marker(reply_format):
    with pytest.raises(TimeFValidationError, match="needs a marker"):
        OptionSettings(marker=OptionMarker.NONE, reply_format=reply_format)


def test_markers_need_the_options_shown():
    with pytest.raises(TimeFValidationError, match="show is False"):
        OptionSettings(show=False, marker=OptionMarker.NUMBERS)
