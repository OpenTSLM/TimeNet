import pytest

from timenet.prompts.formatting import render_unit_symbol
from timenet.types import ureg


@pytest.mark.parametrize(
    ("unit", "symbol"),
    [(None, ""), ("dimensionless", ""), ("standard_gravity", "g"), ("millivolt", "mV"), ("degree_Celsius", "°C")],
)
def test_unit_symbol(unit, symbol):
    assert render_unit_symbol(None if unit is None else ureg.Unit(unit)) == symbol


def test_custom_unit_symbols_take_precedence():
    custom = {ureg.standard_gravity: "G", ureg.Unit("mV"): ""}

    assert render_unit_symbol(ureg.standard_gravity, custom) == "G"
    assert render_unit_symbol(ureg.Unit("millivolt"), custom) == ""
    assert render_unit_symbol(ureg.hertz, custom) == "Hz"
