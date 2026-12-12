from datetime import UTC, datetime, timedelta
from fractions import Fraction
from pathlib import Path
import re

import netCDF4
import pytest

from timenet.dataset import TimeFDataset
from timenet.dataset.axis import RegularAxis
from timenet.errors import TimeNetConnectorError
from timenet.types import AnswerTask, ScalarPredictionTask, Split, read_value, ureg
from timenet.types.clock import unix_us
from timenet_connectors.datasets.noaa.spaceweather_cot.connector import (
    _PINNED_ISSUANCES,
    ForecastDiscussion,
    SpaceWeatherCotConnector,
    SpaceWeatherRaw,
    _decode_omni_kp,
    _Issuance,
    _merge_goes_xray,
    _merge_omni2,
    _Omni2,
    _OmniHour,
    _parse_issued_at,
    _read_goes_xray,
    _read_omni2,
    _split_for,
    _ThreeDayForecast,
)


def _discussion_text(issued_at: datetime) -> str:
    """The fixture Forecast Discussion, with its ``:Issued:`` header set to ``issued_at``."""
    stamp = issued_at.strftime("%Y %b %d %H%M")
    return _DISCUSSION_TEMPLATE.replace(":Issued: 2024 Jun 17 0030 UTC", f":Issued: {stamp} UTC")


# A real (trimmed) Forecast Discussion, shaped exactly like NOAA SWPC's archived reports.
_DISCUSSION_TEMPLATE = """:Product: 06170030forecast_discussion.txt
:Issued: 2024 Jun 17 0030 UTC
# Prepared by the U.S. Dept. of Commerce, NOAA, Space Weather Prediction Center
#
Solar Activity

.24 hr Summary...
Only C-class events during the past 24 hours. Region 3712 was responsible
for most, including the largest of the period, a C6.7 at 1546 UTC.

.Forecast...
Solar activity is likely to reach moderate levels (R1-R2/Minor-Moderate)
during 17-19 Jun.

Energetic Particle

.24 hr Summary...
The greater than 2 MeV electron flux was at normal to moderate levels.

.Forecast...
The greater than 2 MeV electron flux is expected to remain at normal to
moderate levels through 18 Jun.

Solar Wind

.24 hr Summary...
The solar wind environment was disturbed after 16/1115 UTC.

.Forecast...
Positive polarity CH, fast wind stream influences are expected on 17-18 Jun.

Geospace

.24 hr Summary...
The geomagnetic field ranged from quiet to active levels.

.Forecast...
The geomagnetic field is expected to be at quiet to unsettled levels on 17 Jun.
"""

# A real (trimmed) 3-Day Forecast, shaped exactly like NOAA SWPC's archived reports.
_FORECAST_TEXT = """:Product: 06170030three_day_forecast.txt
:Issued: 2024 Jun 17 0030 UTC
A. NOAA Geomagnetic Activity Observation and Forecast

The greatest observed 3 hr Kp over the past 24 hours was 4 (below NOAA
Scale levels).
The greatest expected 3 hr Kp for Jun 17-Jun 19 2024 is 4.00 (below NOAA
Scale levels).

B. NOAA Solar Radiation Activity Observation and Forecast

Solar Radiation Storm Forecast for Jun 17-Jun 19 2024

              Jun 17  Jun 18  Jun 19
S1 or greater   10%     10%     10%

C. NOAA Radio Blackout Activity and Forecast

Radio Blackout Forecast for Jun 17-Jun 19 2024

              Jun 17        Jun 18        Jun 19
R1-R2           55%           55%           55%
R3 or greater   10%           10%           10%
"""


def test_parse_discussion_splits_summary_and_forecast():
    discussion = ForecastDiscussion.from_report_text(_DISCUSSION_TEMPLATE)
    summary, forecast = discussion.summary_text(), discussion.forecast_text()
    assert "Solar Activity: Only C-class events" in summary
    assert "Geospace: The geomagnetic field ranged from quiet to active" in summary
    assert "Solar Activity: Solar activity is likely to reach moderate levels" in forecast
    assert "Geospace: The geomagnetic field is expected to be at quiet to unsettled" in forecast


def test_parse_discussion_rejects_a_wrong_number_of_summaries():
    with pytest.raises(TimeNetConnectorError, match="summaries"):
        ForecastDiscussion.from_report_text("Solar Activity\n.24 hr Summary...\nx\n.Forecast...\ny\n")


def test_parse_discussion_rejects_a_section_without_forecast_marker():
    text = _DISCUSSION_TEMPLATE.replace(".Forecast...", "Forecast missing here", 1)
    with pytest.raises(TimeNetConnectorError, match="Forecast"):
        ForecastDiscussion.from_report_text(text)


def test_parse_discussion_tolerates_real_marker_variants():
    # Real archive variants: the forecast marker without its leading dot (8 reports), and the
    # forecast beginning on the marker's own line (202406250030). Both must still parse.
    dotted = _DISCUSSION_TEMPLATE.replace(".Forecast...", "Forecast...")
    inline = _DISCUSSION_TEMPLATE.replace(
        ".Forecast...\nSolar activity is likely", ".Forecast...Solar activity is likely"
    )
    for variant in (dotted, inline):
        discussion = ForecastDiscussion.from_report_text(variant)
        assert "Solar activity is likely to reach moderate levels" in discussion.sections[0].forecast


def test_parse_discussion_handles_real_header_variants():
    # Real archive variants: plural "Energetic Particles", missing "Solar Activity" header, and
    # missing "Geospace" header. None of the header lines may leak into the extracted text.
    plural = _DISCUSSION_TEMPLATE.replace("Energetic Particle\n", "Energetic Particles\n")
    no_solar_header = _DISCUSSION_TEMPLATE.replace("Solar Activity\n\n", "")
    no_geospace_header = _DISCUSSION_TEMPLATE.replace("Geospace\n\n", "")
    for variant in (plural, no_solar_header, no_geospace_header):
        discussion = ForecastDiscussion.from_report_text(variant)
        assert len(discussion.sections) == 4
        assert discussion.sections[0].summary.startswith("Only C-class events")
        assert "Energetic Particle" not in discussion.sections[0].forecast
        assert discussion.sections[3].summary.startswith("The geomagnetic field ranged")
        assert "Geospace" not in discussion.sections[2].forecast


def test_parse_discussion_rejects_empty_forecast():
    text = _DISCUSSION_TEMPLATE.replace(
        "The geomagnetic field is expected to be at quiet to unsettled levels on 17 Jun.\n", ""
    )
    with pytest.raises(TimeNetConnectorError, match="empty"):
        ForecastDiscussion.from_report_text(text)


def test_parse_three_day_forecast_extracts_numeric_fields():
    numeric = _ThreeDayForecast.from_report_text(_FORECAST_TEXT)
    assert numeric.greatest_expected_kp == pytest.approx(4.0)
    assert numeric.r1_r2_radio_blackout_percent_day_1 == pytest.approx(55.0)
    assert numeric.s1_radiation_storm_percent_day_1 == pytest.approx(10.0)


def test_parse_three_day_forecast_rejects_missing_fields():
    with pytest.raises(TimeNetConnectorError, match="numeric fields"):
        _ThreeDayForecast.from_report_text("no numbers here")


def _write_goes_fixture(path: Path, *, start: datetime, minutes: list[int], flags: list[int]) -> None:
    """Write a tiny ``xrsf-l2-avg1m_science``-shaped NetCDF file with one sample per listed minute."""
    epoch = datetime(2000, 1, 1, 12, tzinfo=UTC)
    seconds = [(start.replace(tzinfo=UTC) + timedelta(minutes=m) - epoch).total_seconds() for m in minutes]
    with netCDF4.Dataset(path, "w") as dataset:
        dataset.createDimension("time", len(seconds))
        time_var = dataset.createVariable("time", "f8", ("time",))
        time_var.units = "seconds since 2000-01-01 12:00:00 UTC"
        time_var[:] = seconds
        flux_var = dataset.createVariable("xrsb_flux", "f4", ("time",))
        flux_var[:] = [1e-7 * (i + 1) for i in range(len(seconds))]
        flag_var = dataset.createVariable("xrsb_flag", "u1", ("time",))
        flag_var[:] = flags


def test_read_goes_xray_nulls_flagged_samples(tmp_path):
    start = datetime(2024, 6, 17, 0, 0)
    path = tmp_path / "goes.nc"
    _write_goes_fixture(path, start=start, minutes=[0, 1, 2], flags=[0, 1, 0])
    xray = _read_goes_xray(path)
    window = xray.window(start.replace(tzinfo=UTC), start.replace(tzinfo=UTC) + timedelta(minutes=3))
    assert len(window.times) == 3
    assert window.values[0] == pytest.approx(1e-7)
    assert window.values[1] is None  # flagged sample is nulled, not passed through
    assert window.values[2] == pytest.approx(3e-7)


def _omni_line(*, when: tuple[int, int, int], bz: float, speed: float, density: float, kp_code: int) -> str:
    """Build one syntactically valid OMNI2 line, with fill values everywhere except the fields tested.

    Args:
        when: ``(year, day_of_year, hour)``.
        bz: IMF Bz (GSM), nT.
        speed: Plasma flow speed, km/s.
        density: Proton density, cm^-3.
        kp_code: The OMNI2 Kp code (tens digit the level, ones digit the third).
    """
    year, day_of_year, hour = when
    fields = ["9"] * 55
    fields[0], fields[1], fields[2] = str(year), str(day_of_year), str(hour)
    fields[16] = str(bz)  # Bz (GSM)
    fields[23] = str(density)  # proton density
    fields[24] = str(speed)  # plasma speed
    fields[38] = str(kp_code)  # Kp code
    return " ".join(fields)


def test_decode_omni_kp_matches_nasa_documented_examples():
    # NASA's omni2 format doc: "Kp Planetary Geomagnetic Activity Index (e.g. 3+ = 33, 6- = 57,
    # 4 = 40, etc.)". "6-" means 6 minus a third, i.e. 5.667 — the ones digit 7 rounds the level
    # UP to the next integer minus one third, not down.
    assert _decode_omni_kp(33) == pytest.approx(3 + 1 / 3)
    assert _decode_omni_kp(57) == pytest.approx(5 + 2 / 3)
    assert _decode_omni_kp(40) == pytest.approx(4.0)
    # Code 07 is "1-" = 0.667. Kp can never be negative, which the tens-minus-a-third reading
    # of this code would produce.
    assert _decode_omni_kp(7) == pytest.approx(2 / 3)
    assert _decode_omni_kp(0) == pytest.approx(0.0)


def test_decode_omni_kp_treats_99_as_the_fill_value():
    assert _decode_omni_kp(99) is None


def test_decode_omni_kp_rejects_an_unknown_code_with_the_code_in_the_message():
    for bad_code in (42, -7, 93):
        with pytest.raises(TimeNetConnectorError, match=str(bad_code)):
            _decode_omni_kp(bad_code)


# The first row of the pinned omni2_2024.dat (2024-01-01 00:00 UTC), verbatim. Expected values
# come from NASA's format description, not from this connector's own column positions.
_REAL_OMNI_LINE = (
    "2024   1  0 2596 51 52  60  36   5.3   5.1  -7.3 322.9   4.0  -3.0  -0.6  -2.8  -1.3   0.1"
    "   1.5   0.3   0.4   1.5   31114.   7.4  306.  -2.3   2.8 0.042  1.35    4691.   0.4    2."
    "   0.3   1.3 0.007   0.40   1.75   7.9  7  55     0   20 999999.99 99999.99 99999.99"
    " 99999.99 99999.99 99999.99  0   3 131.2   0.3    -9    11  5.0"
)


def test_read_omni2_parses_real_row_against_nasa_format_doc(tmp_path):
    path = tmp_path / "omni2_2024.dat"
    path.write_text(_REAL_OMNI_LINE + "\n")
    omni = _read_omni2(path)
    row = omni.rows[datetime(2024, 1, 1, 0)]
    assert row.bz_gsm_nanotesla == pytest.approx(-1.3)
    assert row.proton_density_per_cm3 == pytest.approx(7.4)
    assert row.solar_wind_speed_km_per_s == pytest.approx(306.0)
    assert row.kp == pytest.approx(2 / 3)  # code 7 is Kp "1-" = 0.667 per NASA's doc


def test_read_omni2_nulls_fill_values(tmp_path):
    path = tmp_path / "omni2_2024.dat"
    path.write_text(_omni_line(when=(2024, 169, 13), bz=999.9, speed=9999.0, density=999.9, kp_code=33) + "\n")
    omni = _read_omni2(path)
    row = omni.rows[datetime(2024, 6, 17, 13)]
    assert row.bz_gsm_nanotesla is None
    assert row.solar_wind_speed_km_per_s is None
    assert row.proton_density_per_cm3 is None
    assert row.kp == pytest.approx(3 + 1 / 3)


def _omni2_with_rows(rows: dict[datetime, _OmniHour]) -> _Omni2:
    return _Omni2(rows=rows)


def _full_row(kp: float | None) -> dict[str, float | None]:
    """Shorthand for the row fields shared by every window test; the hour is set by the caller."""
    return {"bz_gsm_nanotesla": -1.0, "solar_wind_speed_km_per_s": 400.0, "proton_density_per_cm3": 5.0, "kp": kp}


def _rows_at(hours: list[datetime], kp: float | None) -> dict[datetime, _OmniHour]:
    """Build one full row per hour, each with the same field values."""
    return {hour: _OmniHour(start=hour, **_full_row(kp)) for hour in hours}


def test_omni_window_excludes_hours_incomplete_at_window_end():
    # OMNI2's row for hour H averages [H, H+1). At a 00:30 issuance the row labelled 00:00 still
    # contains 30 minutes that had not happened yet, so only rows through 23:00 may be used.
    omni = _omni2_with_rows(_rows_at([datetime(2024, 6, 16, 23), datetime(2024, 6, 17, 0)], kp=2.0))
    start = datetime(2024, 6, 16, 0, 30, tzinfo=UTC)
    end = datetime(2024, 6, 17, 0, 30, tzinfo=UTC)
    rows = omni.window(start, end)
    assert [row.start for row in rows] == [datetime(2024, 6, 16, 23)]
    assert [row.kp for row in rows] == [2.0]


def test_omni_window_includes_hour_closing_exactly_at_window_end():
    omni = _omni2_with_rows(_rows_at([datetime(2024, 6, 16, 23)], kp=2.0))
    start = datetime(2024, 6, 16, 0, 30, tzinfo=UTC)
    end = datetime(2024, 6, 17, 0, 0, tzinfo=UTC)  # the 23:00 row closes exactly here
    rows = omni.window(start, end)
    assert [row.start for row in rows] == [datetime(2024, 6, 16, 23)]
    assert [row.kp for row in rows] == [2.0]


def test_omni_window_nulls_kp_whose_three_hour_interval_is_unfinished():
    # Kp is a 3-hour index repeated in each hourly row. For an issuance at 20:20 the rows of
    # hours 18 and 19 are complete hours, but their Kp interval (18:00-21:00) had not ended, so
    # carrying it would leak up to 40 minutes of a quantity tied to the kp_max_3day target.
    hours = [
        datetime(2024, 6, 17, 17),  # interval 15-18 ended at 18:00, fully past
        datetime(2024, 6, 17, 18),  # interval 18-21 ends at 21:00, after 20:20
        datetime(2024, 6, 17, 19),
    ]
    omni = _omni2_with_rows(_rows_at(hours, kp=4.0))
    start = datetime(2024, 6, 16, 20, 20, tzinfo=UTC)
    end = datetime(2024, 6, 17, 20, 20, tzinfo=UTC)
    rows = omni.window(start, end)
    assert [row.start for row in rows] == hours
    assert [row.kp for row in rows] == [4.0, None, None]
    assert [row.bz_gsm_nanotesla for row in rows] == [-1.0, -1.0, -1.0]  # hourly fields are unaffected


def test_omni_window_keeps_kp_for_interval_closing_exactly_at_window_end():
    omni = _omni2_with_rows(_rows_at([datetime(2024, 6, 17, 18)], kp=4.0))  # interval 18-21 ends at 21:00
    start = datetime(2024, 6, 17, 0, 0, tzinfo=UTC)
    end = datetime(2024, 6, 17, 21, 0, tzinfo=UTC)
    rows = omni.window(start, end)
    assert [row.kp for row in rows] == [4.0]


def test_parse_issued_at_reads_the_report_header():
    text = ":Product: 06170030forecast_discussion.txt\n:Issued: 2024 Jun 17 0030 UTC\n# comment\n"
    assert _parse_issued_at(text) == datetime(2024, 6, 17, 0, 30, tzinfo=UTC)


def test_parse_issued_at_reads_late_issuance_times():
    # Real examples from the archive: the 202404021230 report was issued at 20:20 and the
    # 202405010030 report at 10:55. The file name does not carry the true issuance time.
    text = ":Product: 04021230forecast_discussion.txt\n:Issued: 2024 Apr 02 2020 UTC\n"
    assert _parse_issued_at(text) == datetime(2024, 4, 2, 20, 20, tzinfo=UTC)


def test_parse_issued_at_rejects_a_missing_header():
    with pytest.raises(TimeNetConnectorError, match="Issued"):
        _parse_issued_at(":Product: 06170030forecast_discussion.txt\nno header here\n")


def _build_raw(tmp_path: Path, issued_at: datetime) -> SpaceWeatherRaw:
    """Build a minimal but shape-correct :class:`SpaceWeatherRaw` for one issuance."""
    discussion_path = tmp_path / "discussion.txt"
    discussion_path.write_text(_discussion_text(issued_at))
    forecast_path = tmp_path / "forecast.txt"
    forecast_path.write_text(_FORECAST_TEXT)

    xray_path = tmp_path / "goes.nc"
    window_start = issued_at - timedelta(hours=24)
    _write_goes_fixture(xray_path, start=window_start, minutes=[0, 1, 2], flags=[0, 0, 0])

    omni_path = tmp_path / "omni2_2024.dat"
    # Rows at consecutive hours comfortably inside the lookback window: an hour is only usable once
    # it has closed completely before the issuance, so rows near the window edges are excluded.
    lines = [
        _omni_line(
            when=(window_start.year, window_start.timetuple().tm_yday, (window_start.hour + 3) % 24),
            bz=-5.0,
            speed=400.0,
            density=6.0,
            kp_code=33,
        ),
        _omni_line(
            when=(window_start.year, window_start.timetuple().tm_yday, (window_start.hour + 4) % 24),
            bz=-3.0,
            speed=420.0,
            density=5.0,
            kp_code=40,
        ),
    ]
    omni_path.write_text("\n".join(lines) + "\n")

    issuance = _Issuance(nominal_time=issued_at, discussion_path=discussion_path, forecast_path=forecast_path)
    return SpaceWeatherRaw(issuances=(issuance,), xray_paths=(xray_path,), omni_paths=(omni_path,))


def test_convert_builds_record_signals_and_tasks(tmp_path):
    issued_at = datetime(2024, 6, 17, 12, 30, tzinfo=UTC)
    window_start = issued_at - timedelta(hours=24)
    dataset = SpaceWeatherCotConnector().convert(_build_raw(tmp_path, issued_at))
    assert isinstance(dataset, TimeFDataset)

    # One record: five signals anchored to the window start, plus the two annotations.
    (record,) = dataset.records
    by_name = {signal.name: signal for signal in record.signals}
    assert set(by_name) == {"xrsb_flux", "bz_gsm", "speed", "density", "kp"}
    assert {annotation.key for annotation in record.annotations} == {"issued_at", "satellite"}
    assert record.start_time is not None
    assert record.start_time.timestamp == unix_us(window_start)

    # Values, regular-axis cadence/offsets, and units for all five signals.
    assert by_name["xrsb_flux"].to_arrow().to_pylist() == pytest.approx([1e-7, 2e-7, 3e-7])
    assert by_name["xrsb_flux"].spec.unit_value == ureg.watt / ureg.meter**2
    xray_axis = by_name["xrsb_flux"].time_axis
    assert xray_axis == RegularAxis(period_us=Fraction(60_000_000), offset_us=0)
    assert isinstance(xray_axis, RegularAxis)
    assert [xray_axis.time_offset_us(i) for i in range(by_name["xrsb_flux"].n_values)] == [0, 60_000_000, 120_000_000]

    # OMNI rows sit at 15:00 and 16:00 UTC, i.e. 2.5 h and 3.5 h after window_start (12:30 UTC).
    expected_omni_axis = RegularAxis(period_us=Fraction(3_600_000_000), offset_us=9_000_000_000)
    expected_omni_offsets = [9_000_000_000, 12_600_000_000]
    assert by_name["bz_gsm"].to_arrow().to_pylist() == [-5.0, -3.0]
    assert by_name["bz_gsm"].spec.unit_value == ureg.nanotesla
    assert by_name["speed"].to_arrow().to_pylist() == [400.0, 420.0]
    assert by_name["speed"].spec.unit_value == ureg.kilometer / ureg.second
    assert by_name["density"].to_arrow().to_pylist() == [6.0, 5.0]
    assert by_name["density"].spec.unit_value == ureg.centimeter**-3
    assert by_name["kp"].to_arrow().to_pylist() == pytest.approx([3 + 1 / 3, 4.0])
    assert by_name["kp"].spec.unit_value == ureg.dimensionless
    for name in ("bz_gsm", "speed", "density", "kp"):
        axis = by_name[name].time_axis
        assert axis == expected_omni_axis
        assert isinstance(axis, RegularAxis)
        assert [axis.time_offset_us(i) for i in range(by_name[name].n_values)] == expected_omni_offsets

    # The answer task carries the forecaster's summary as rationale and forecast as target.
    (answer,) = [task for task in dataset.tasks if isinstance(task, AnswerTask)]
    assert answer.rationale is not None
    assert answer.targets is not None
    rationale_text = read_value(answer.rationale)
    target_text = read_value(answer.targets[0])
    assert isinstance(rationale_text, str) and isinstance(target_text, str)
    assert "Only C-class events" in rationale_text
    assert "Solar activity is likely to reach moderate levels" in target_text

    # The scalar tasks carry NOAA's own numeric predictions.
    scalars = {
        task.target_name: task.targets[0]
        for task in dataset.tasks
        if isinstance(task, ScalarPredictionTask) and task.targets is not None
    }
    assert scalars == {
        "kp_max_3day": pytest.approx(4.0),
        "r1_r2_radio_blackout_percent_day_1": pytest.approx(55.0),
        "s1_radiation_storm_percent_day_1": pytest.approx(10.0),
    }


def test_convert_raises_when_window_has_no_samples(tmp_path):
    issued_at = datetime(2024, 6, 17, 12, 30, tzinfo=UTC)
    raw = _build_raw(tmp_path, issued_at)
    # Rebuild the GOES file with samples far outside the issuance's lookback window.
    _write_goes_fixture(raw.xray_paths[0], start=datetime(2020, 1, 1), minutes=[0], flags=[0])
    with pytest.raises(TimeNetConnectorError, match="no GOES or OMNI2 samples"):
        SpaceWeatherCotConnector().convert(raw)


def test_convert_anchors_window_to_issued_header_not_file_name(tmp_path):
    # The file is archived under the nominal 0030 slot, but the report header says it was really
    # issued at 10:55 (a real archive case: 202405010030). The lookback window must anchor to the
    # true issuance time, because that is what the forecaster actually saw.
    nominal = datetime(2024, 6, 17, 0, 30, tzinfo=UTC)
    real = datetime(2024, 6, 17, 10, 55, tzinfo=UTC)
    raw = _build_raw(tmp_path, nominal)
    # Rewrite the discussion with the late :Issued: header, and place one OMNI row at hour 9:
    # inside the true window ([Jun 16 10:55, Jun 17 10:55]) but after the nominal one ends.
    raw.issuances[0].discussion_path.write_text(_discussion_text(real))
    omni_lines = [
        _omni_line(when=(2024, 169, 9), bz=-7.0, speed=500.0, density=8.0, kp_code=33),
    ]
    raw.omni_paths[0].write_text("\n".join(omni_lines) + "\n")
    # GOES fixture must cover the true window too; rebuild it around the real issuance.
    _write_goes_fixture(raw.xray_paths[0], start=real - timedelta(hours=24), minutes=[0, 60, 120], flags=[0, 0, 0])

    dataset = SpaceWeatherCotConnector().convert(raw)
    (record,) = dataset.records
    annotations = {annotation.key: annotation.value for annotation in record.annotations}
    assert annotations["issued_at"] == real.isoformat()
    bz = next(signal for signal in record.signals if signal.name == "bz_gsm")
    values = bz.to_arrow().to_pylist()
    assert -7.0 in values  # the hour-9 row is present only if the true issuance time anchored the window


def test_convert_reads_reports_as_utf8_regardless_of_locale(tmp_path):
    # Seven real discussions contain a UTF-8 degree sign (e.g. 202405090030: "35\u00b0 long filament").
    # Decoding must not depend on the platform locale, which would crash under a C/POSIX locale
    # or turn the text into mojibake under cp1252.
    issued_at = datetime(2024, 6, 17, 12, 30, tzinfo=UTC)
    raw = _build_raw(tmp_path, issued_at)
    text = _discussion_text(issued_at).replace("Region 3712", "A 35\u00b0 long filament near Region 3712")
    raw.issuances[0].discussion_path.write_bytes(text.encode("utf-8"))
    dataset = SpaceWeatherCotConnector().convert(raw)
    (answer,) = [task for task in dataset.tasks if isinstance(task, AnswerTask)]
    assert answer.rationale is not None
    rationale = read_value(answer.rationale)
    assert isinstance(rationale, str)
    assert "35\u00b0 long filament" in rationale


# --- Time-stratified split ------------------------------------------------------------------


def test_split_boundaries():
    # Train ends before 2024-12-01; the 4-day gap (3-day forecast horizon + 24-hour lookback)
    # ensures no earlier record's outcome window ever overlaps a later split's input lookback.
    assert _split_for(datetime(2024, 11, 30, 23, 59, tzinfo=UTC)) is Split.TRAIN
    assert _split_for(datetime(2024, 12, 1, 0, 30, tzinfo=UTC)) is None  # inside the train/validation gap
    assert _split_for(datetime(2024, 12, 4, 23, 59, tzinfo=UTC)) is None
    assert _split_for(datetime(2024, 12, 5, 0, 30, tzinfo=UTC)) is Split.VALIDATION
    assert _split_for(datetime(2024, 12, 31, 23, 59, tzinfo=UTC)) is Split.VALIDATION
    assert _split_for(datetime(2025, 1, 1, 0, 30, tzinfo=UTC)) is None  # inside the validation/test gap
    assert _split_for(datetime(2025, 1, 4, 23, 59, tzinfo=UTC)) is None
    assert _split_for(datetime(2025, 1, 5, 0, 30, tzinfo=UTC)) is Split.TEST
    assert _split_for(datetime(2025, 4, 6, 12, 30, tzinfo=UTC)) is Split.TEST


def test_year_boundary_crossing_merges_adjacent_year_files(tmp_path):
    # Two separate yearly files (2024 and 2025) merged into one continuous reader must serve
    # windows crossing midnight on 2024-12-31 -> 2025-01-01 without dropping either side.
    goes_2024, goes_2025 = tmp_path / "goes_2024.nc", tmp_path / "goes_2025.nc"
    _write_goes_fixture(goes_2024, start=datetime(2024, 12, 31, 23, 58), minutes=[0, 1], flags=[0, 0])
    _write_goes_fixture(goes_2025, start=datetime(2025, 1, 1, 0, 0), minutes=[0, 1], flags=[0, 0])
    xray = _merge_goes_xray([_read_goes_xray(goes_2024), _read_goes_xray(goes_2025)])
    window = xray.window(datetime(2024, 12, 31, 23, 58, tzinfo=UTC), datetime(2025, 1, 1, 0, 2, tzinfo=UTC))
    assert len(window.times) == 4
    assert window.values == pytest.approx([1e-7, 2e-7, 1e-7, 2e-7])

    omni_2024, omni_2025 = tmp_path / "omni_2024.dat", tmp_path / "omni_2025.dat"
    omni_2024.write_text(_omni_line(when=(2024, 366, 23), bz=-4.0, speed=410.0, density=5.0, kp_code=30) + "\n")
    omni_2025.write_text(_omni_line(when=(2025, 1, 0), bz=-6.0, speed=450.0, density=7.0, kp_code=43) + "\n")
    omni = _merge_omni2([_read_omni2(omni_2024), _read_omni2(omni_2025)])
    rows = omni.window(datetime(2024, 12, 31, 12, 30, tzinfo=UTC), datetime(2025, 1, 1, 3, 0, tzinfo=UTC))
    assert [row.start for row in rows] == [datetime(2024, 12, 31, 23), datetime(2025, 1, 1, 0)]
    assert [row.bz_gsm_nanotesla for row in rows] == [-4.0, -6.0]
    assert [row.kp for row in rows] == pytest.approx([3.0, 4 + 1 / 3])


def test_pinned_manifest_is_sorted_unique_and_valid_sha256():
    assert len(_PINNED_ISSUANCES) == 656
    times = [entry.nominal_time for entry in _PINNED_ISSUANCES]
    assert times == sorted(set(times))
    hex64 = re.compile(r"^[0-9a-f]{64}$")
    for entry in _PINNED_ISSUANCES:
        assert hex64.match(entry.discussion_sha256)
        assert hex64.match(entry.forecast_sha256)


def test_convert_excludes_issuances_in_split_gaps(tmp_path):
    # 2024-12-02 is inside the train/validation gap, so no record is built for it at all.
    issued_at = datetime(2024, 12, 2, 0, 30, tzinfo=UTC)
    dataset = SpaceWeatherCotConnector().convert(_build_raw(tmp_path, issued_at))
    assert len(dataset.records) == 0
    assert len(dataset.tasks) == 0


def test_convert_assigns_the_time_stratified_split_to_every_task(tmp_path):
    issued_at = datetime(2025, 2, 17, 12, 30, tzinfo=UTC)  # test split
    dataset = SpaceWeatherCotConnector().convert(_build_raw(tmp_path, issued_at))
    assert len(dataset.tasks) > 0
    assert {task.split for task in dataset.tasks} == {Split.TEST}


# --- Observed outcomes -----------------------------------------------------------------------


def test_greatest_kp_between_returns_max_over_fully_covered_window():
    rows = _rows_at([datetime(2024, 6, 17, h) for h in range(20, 24)] + [datetime(2024, 6, 18, 0)], kp=2.0)
    rows[datetime(2024, 6, 17, 22)] = _OmniHour(start=datetime(2024, 6, 17, 22), **_full_row(6.5))
    omni = _omni2_with_rows(rows)
    start = datetime(2024, 6, 17, 20, 30, tzinfo=UTC)
    end = datetime(2024, 6, 18, 0, 30, tzinfo=UTC)
    assert omni.greatest_kp_between(start, end) == pytest.approx(6.5)


def test_greatest_kp_between_returns_none_when_any_hour_is_missing():
    rows = _rows_at([datetime(2024, 6, 17, 21), datetime(2024, 6, 17, 23)], kp=2.0)  # hour 22 absent
    omni = _omni2_with_rows(rows)
    start = datetime(2024, 6, 17, 20, 30, tzinfo=UTC)
    end = datetime(2024, 6, 18, 0, 30, tzinfo=UTC)
    assert omni.greatest_kp_between(start, end) is None  # a truncated maximum is never reported


def test_greatest_flux_between_returns_none_when_coverage_is_partial(tmp_path):
    start = datetime(2024, 6, 17, 12, 0)
    path = tmp_path / "goes.nc"
    _write_goes_fixture(path, start=start, minutes=[0, 1, 2], flags=[0, 0, 0])
    xray = _read_goes_xray(path)
    # The series covers 3 minutes; a 3-day outcome window is mostly uncovered.
    assert xray.greatest_flux_between(start.replace(tzinfo=UTC), start.replace(tzinfo=UTC) + timedelta(days=3)) is None
    # A fully covered 2-minute window reports the greatest unflagged flux.
    assert xray.greatest_flux_between(
        start.replace(tzinfo=UTC), start.replace(tzinfo=UTC) + timedelta(minutes=2)
    ) == pytest.approx(2e-7)


def test_convert_adds_observed_outcome_tasks_when_coverage_is_complete(tmp_path):
    issued_at = datetime(2024, 6, 17, 12, 30, tzinfo=UTC)
    raw = _build_raw(tmp_path, issued_at)
    # Cover the lookback and the 72-hour outcome window fully: one OMNI row per hour from the
    # lookback through the outcome end, and one GOES sample per minute over the same span.
    first_hour = (issued_at - timedelta(hours=24)).replace(tzinfo=None)
    hours = 24 + 72 + 2
    omni_lines = []
    for h in range(hours):
        moment = first_hour + timedelta(hours=h)
        kp_code = 70 if h == 60 else 20  # one hour of Kp 7.0 among Kp 2.0, inside the outcome window
        omni_lines.append(
            _omni_line(
                when=(moment.year, moment.timetuple().tm_yday, moment.hour),
                bz=-5.0,
                speed=400.0,
                density=6.0,
                kp_code=kp_code,
            )
        )
    raw.omni_paths[0].write_text("\n".join(omni_lines) + "\n")
    minutes = 4 * 24 * 60  # the 24-hour lookback plus the 72-hour outcome window
    _write_goes_fixture(
        raw.xray_paths[0],
        start=issued_at - timedelta(hours=24),
        minutes=list(range(minutes)),
        flags=[0] * minutes,
    )
    dataset = SpaceWeatherCotConnector().convert(raw)
    scalars = {
        task.target_name: task.targets[0]
        for task in dataset.tasks
        if isinstance(task, ScalarPredictionTask) and task.targets is not None
    }
    assert scalars["greatest_observed_kp_next_3_days"] == pytest.approx(7.0)
    assert "greatest_observed_xray_flux_next_3_days" in scalars
    # The fixture assigns flux (index + 1) * 1e-7; the outcome window ends at the last minute.
    assert scalars["greatest_observed_xray_flux_next_3_days"] == pytest.approx(5760e-7, rel=1e-3)


def test_convert_omits_xray_outcome_when_goes_coverage_is_truncated(tmp_path):
    # Default fixture: the GOES file holds only 3 minutes of the lookback, so the 72-hour outcome
    # window is mostly uncovered and no X-ray outcome task may be built.
    issued_at = datetime(2024, 6, 17, 12, 30, tzinfo=UTC)
    dataset = SpaceWeatherCotConnector().convert(_build_raw(tmp_path, issued_at))
    names = {task.target_name for task in dataset.tasks if isinstance(task, ScalarPredictionTask)}
    assert "greatest_observed_xray_flux_next_3_days" not in names
    assert "greatest_observed_kp_next_3_days" not in names  # only 2 of 72 rows exist in the fixture
