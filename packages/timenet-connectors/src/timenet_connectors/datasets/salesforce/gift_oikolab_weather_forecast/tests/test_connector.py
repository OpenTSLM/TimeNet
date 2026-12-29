import pyarrow as pa

from timenet_connectors.datasets.salesforce.gift_oikolab_weather_forecast.connector import remove_overflowed_pressures


def test_overflowed_pressures_become_null_and_correct_ones_stay():
    # Partly shifted hours (100,900 and 101,900) look like normal pressures. Only the jumps around them show the error.
    pressures = [102_800, 103_270, 100_900, 96_740, 97_100, 96_735, 101_900, 103_250, 102_760, 103_260]

    cleaned = remove_overflowed_pressures(pa.array(pressures, pa.float32()))

    assert cleaned.to_pylist() == [102_800, 103_270, None, None, None, None, None, 103_250, 102_760, 103_260]
