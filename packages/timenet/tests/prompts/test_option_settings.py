import pytest

from timenet.errors import TimeFValidationError
from timenet.prompts import RenderContext
from timenet.prompts.option_settings import (
    OptionBullet,
    OptionMarker,
    OptionMarkerSeparator,
    OptionReplyFormat,
    OptionSettings,
    bullet_prefix,
    marker_with_separator,
    option_markers,
    resolve_option_settings,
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


_ALL_RANDOM = OptionSettings(
    bullet=OptionBullet.RANDOM,
    marker=OptionMarker.RANDOM,
    marker_separator=OptionMarkerSeparator.RANDOM,
    reply_format=OptionReplyFormat.RANDOM,
)


def _ctx(seed: int) -> RenderContext:
    return RenderContext._for_task(seed, "1")


def test_fixed_settings_stay():
    fixed = OptionSettings(
        shuffle=True,
        bullet=OptionBullet.ASTERISK,
        marker=OptionMarker.LOWER_ROMAN,
        marker_separator=OptionMarkerSeparator.DOT,
        reply_format=OptionReplyFormat.MARKER,
    )

    assert resolve_option_settings(fixed, 4, _ctx(0)) == fixed


def test_random_resolves_to_values_that_fit():
    for seed in range(50):
        resolved = resolve_option_settings(_ALL_RANDOM, 4, _ctx(seed))

        assert "random" not in {resolved.bullet, resolved.marker, resolved.marker_separator, resolved.reply_format}
        if resolved.marker is OptionMarker.NONE:
            assert resolved.reply_format is OptionReplyFormat.NAME


def test_random_draws_every_value():
    resolved = [resolve_option_settings(_ALL_RANDOM, 4, _ctx(seed)) for seed in range(300)]

    assert {r.marker for r in resolved} == set(OptionMarker) - {OptionMarker.RANDOM}
    assert {r.bullet for r in resolved} == set(OptionBullet) - {OptionBullet.RANDOM}
    assert {r.marker_separator for r in resolved} == set(OptionMarkerSeparator) - {OptionMarkerSeparator.RANDOM}
    assert {r.reply_format for r in resolved} == set(OptionReplyFormat) - {OptionReplyFormat.RANDOM}


def test_random_marker_skips_letters_above_26_labels():
    markers = {resolve_option_settings(_ALL_RANDOM, 27, _ctx(seed)).marker for seed in range(300)}

    assert not markers & {OptionMarker.UPPER_LETTERS, OptionMarker.LOWER_LETTERS}


def test_random_marker_skips_roman_numerals_above_4999_labels():
    markers = {resolve_option_settings(_ALL_RANDOM, 5000, _ctx(seed)).marker for seed in range(100)}

    assert markers == {OptionMarker.NONE, OptionMarker.NUMBERS}


def test_random_marker_with_a_marker_reply_never_draws_none():
    settings = OptionSettings(marker=OptionMarker.RANDOM, reply_format=OptionReplyFormat.MARKER)

    assert all(resolve_option_settings(settings, 4, _ctx(seed)).marker is not OptionMarker.NONE for seed in range(100))


def test_the_same_context_resolves_the_same():
    assert resolve_option_settings(_ALL_RANDOM, 4, _ctx(7)) == resolve_option_settings(_ALL_RANDOM, 4, _ctx(7))
