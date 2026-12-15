from pydantic import ValidationError
import pytest

from timenet.errors import TimeFValidationError
from timenet.prompts import RenderContext
from timenet.prompts.option_settings import (
    OptionBullet,
    OptionMarker,
    OptionMarkerSeparator,
    OptionReplyFormat,
    OptionSettings,
    _option_markers,
    resolve_option_settings,
)


@pytest.mark.parametrize(
    ("marker", "count", "markers"),
    [
        pytest.param(OptionMarker.NUMBERS, 11, [str(n) for n in range(1, 12)], id="numbers past nine"),
        pytest.param(OptionMarker.UPPER_LETTERS, 3, ["A", "B", "C"], id="upper letters"),
        pytest.param(OptionMarker.LOWER_LETTERS, 3, ["a", "b", "c"], id="lower letters"),
        pytest.param(OptionMarker.UPPER_ROMAN, 4, ["I", "II", "III", "IV"], id="upper roman"),
        pytest.param(
            OptionMarker.LOWER_ROMAN,
            10,
            ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"],
            id="lower roman",
        ),
    ],
)
def test_option_markers(marker, count, markers):
    assert _option_markers(marker, count) == markers


def test_letters_stop_at_26():
    assert _option_markers(OptionMarker.UPPER_LETTERS, 26)[-1] == "Z"
    with pytest.raises(TimeFValidationError, match="at most 26"):
        _option_markers(OptionMarker.UPPER_LETTERS, 27)


def test_option_settings_take_strings():
    assert OptionSettings(marker="upper_letters").marker is OptionMarker.UPPER_LETTERS


def test_option_settings_reject_an_unknown_value():
    with pytest.raises(ValidationError, match="upper_letters"):
        OptionSettings(marker="upper")


@pytest.mark.parametrize("reply_format", [OptionReplyFormat.MARKER, OptionReplyFormat.MARKER_AND_NAME])
def test_a_marker_reply_needs_a_marker(reply_format):
    with pytest.raises(ValidationError, match="needs a marker"):
        OptionSettings(marker=OptionMarker.NONE, reply_format=reply_format)


def test_markers_need_the_options_shown():
    with pytest.raises(ValidationError, match="show is False"):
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


def test_random_marker_with_a_marker_reply_never_draws_none():
    settings = OptionSettings(marker=OptionMarker.RANDOM, reply_format=OptionReplyFormat.MARKER)

    assert all(resolve_option_settings(settings, 4, _ctx(seed)).marker is not OptionMarker.NONE for seed in range(100))
