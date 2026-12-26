"""The 27 process variables of 3W.

Units and descriptions come from ``dataset.ini`` in the release. The descriptions also say where each sensor or valve
is, after Figure 1 and Table 2 of the dataset paper (https://arxiv.org/abs/2507.01048).
"""

from dataclasses import dataclass

import pint

from timenet.types import MissingReason, MissingValues, TimeSeriesSpec, ureg


def _create_spec(quantity: str, name: str, unit: pint.Unit) -> TimeSeriesSpec:
    return TimeSeriesSpec(
        spec_type=quantity,
        name=name,
        unit_value=unit,
        dtype="float64",
        missing=MissingValues(
            reason=MissingReason.NOT_RECORDED,
            description="The release holds no value of the variable for this second.",
        ),
    )


PRESSURE = _create_spec("pressure", "Pressure", ureg.pascal)
TEMPERATURE = _create_spec("temperature", "Temperature", ureg.degC)
FLOW_RATE = _create_spec("flow_rate", "Flow rate", ureg.meter**3 / ureg.second)
CHOKE_OPENING = _create_spec("choke_opening", "Choke opening", ureg.percent)
VALVE_STATE = _create_spec("valve_state", "Valve state", ureg.dimensionless)
"""1 is an open valve, 0 is a closed valve, and 0.5 is any other state."""


@dataclass(frozen=True)
class Variable:
    """One process variable of 3W."""

    name: str
    """The column in the source files, which is also the name of the Signal."""
    spec: TimeSeriesSpec
    description: str
    """What the variable measures, and where in the well, in the subsea tree or on the platform."""


VARIABLES = (
    Variable("P-PDG", PRESSURE, "Pressure at the PDG (permanent downhole gauge), near the bottom of the well"),
    Variable("T-PDG", TEMPERATURE, "Temperature at the PDG (permanent downhole gauge), near the bottom of the well"),
    Variable(
        "P-TPT",
        PRESSURE,
        "Pressure at the TPT (temperature and pressure transducer) in the subsea tree, on top of the well at the seabed",
    ),
    Variable(
        "T-TPT",
        TEMPERATURE,
        "Temperature at the TPT (temperature and pressure transducer) in the subsea tree, on top of the well at the seabed",
    ),
    Variable(
        "PT-P",
        PRESSURE,
        "Pressure downstream of the PWV (production wing valve), where the production line leaves the subsea tree",
    ),
    Variable("P-MON-CKP", PRESSURE, "Upstream pressure of the PCK (production choke) on the platform"),
    Variable("T-MON-CKP", TEMPERATURE, "Upstream temperature of the PCK (production choke) on the platform"),
    Variable("P-JUS-CKP", PRESSURE, "Downstream pressure of the PCK (production choke) on the platform"),
    Variable("T-JUS-CKP", TEMPERATURE, "Downstream temperature of the PCK (production choke) on the platform"),
    Variable("ABER-CKP", CHOKE_OPENING, "Opening of the PCK (production choke) on the platform"),
    Variable("P-MON-SDV-P", PRESSURE, "Upstream pressure of the production SDV (shutdown valve) on the platform"),
    Variable(
        "P-ANULAR",
        PRESSURE,
        "Pressure in the well annulus, the space around the production tubing, measured in the subsea tree",
    ),
    Variable("P-MON-CKGL", PRESSURE, "Upstream pressure of the GLCK (gas lift choke) on the platform"),
    Variable("P-JUS-CKGL", PRESSURE, "Downstream pressure of the GLCK (gas lift choke) on the platform"),
    Variable("ABER-CKGL", CHOKE_OPENING, "Opening of the GLCK (gas lift choke) on the platform"),
    Variable("QGL", FLOW_RATE, "Gas lift flow rate on the platform"),
    Variable("P-JUS-BS", PRESSURE, "Downstream pressure of the SP (service pump) on the platform"),
    Variable("QBS", FLOW_RATE, "Flow rate at the SP (service pump) on the platform"),
    Variable(
        "ESTADO-DHSV",
        VALVE_STATE,
        "State of the DHSV (downhole safety valve) in the production tubing, below the subsea tree",
    ),
    Variable("ESTADO-M1", VALVE_STATE, "State of the PMV (production master valve) in the subsea tree"),
    Variable("ESTADO-M2", VALVE_STATE, "State of the AMV (annulus master valve) in the subsea tree"),
    Variable("ESTADO-W1", VALVE_STATE, "State of the PWV (production wing valve) in the subsea tree"),
    Variable("ESTADO-W2", VALVE_STATE, "State of the AWV (annulus wing valve) in the subsea tree"),
    Variable("ESTADO-XO", VALVE_STATE, "State of the XO (crossover) valve in the subsea tree"),
    Variable("ESTADO-PXO", VALVE_STATE, "State of the PXO (pig-crossover) valve in the subsea tree"),
    Variable("ESTADO-SDV-P", VALVE_STATE, "State of the production SDV (shutdown valve) on the platform"),
    Variable("ESTADO-SDV-GL", VALVE_STATE, "State of the gas lift SDV (shutdown valve) on the platform"),
)
