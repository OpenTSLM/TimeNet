# Task 338

Event type of a real well in the test split: 2.9 hours of normal operation with 16 variables. Normal operation is the most common event type.

`petrobras/three-w@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: Well
```

<!-- signal: ABER-CKGL, 0-10610 s, 10610 values -->
![ABER-CKGL](signal-1-ABER-CKGL.svg)

```text
    Channel ABER-CKGL: Choke opening, unit %, 1 Hz, 0-10610 s.
      description: Opening of the GLCK (gas lift choke) on the platform
```

<!-- signal: ABER-CKP, 0-10610 s, 10610 values -->
![ABER-CKP](signal-2-ABER-CKP.svg)

```text
    Channel ABER-CKP: Choke opening, unit %, 1 Hz, 0-10610 s.
      description: Opening of the PCK (production choke) on the platform
```

<!-- signal: ESTADO-DHSV, 0-10610 s, 10610 values -->
![ESTADO-DHSV](signal-3-ESTADO-DHSV.svg)

```text
    Channel ESTADO-DHSV: Valve state, 1 Hz, 0-10610 s.
      description: State of the DHSV (downhole safety valve) in the production tubing, below the subsea tree (0 = closed, 1 = open, 0.5 = any other state)
```

<!-- signal: ESTADO-M1, 0-10610 s, 10610 values -->
![ESTADO-M1](signal-4-ESTADO-M1.svg)

```text
    Channel ESTADO-M1: Valve state, 1 Hz, 0-10610 s.
      description: State of the PMV (production master valve) in the subsea tree (0 = closed, 1 = open, 0.5 = any other state)
```

<!-- signal: ESTADO-M2, 0-10610 s, 10610 values -->
![ESTADO-M2](signal-5-ESTADO-M2.svg)

```text
    Channel ESTADO-M2: Valve state, 1 Hz, 0-10610 s.
      description: State of the AMV (annulus master valve) in the subsea tree (0 = closed, 1 = open, 0.5 = any other state)
```

<!-- signal: ESTADO-PXO, 0-10610 s, 10610 values -->
![ESTADO-PXO](signal-6-ESTADO-PXO.svg)

```text
    Channel ESTADO-PXO: Valve state, 1 Hz, 0-10610 s.
      description: State of the PXO (pig-crossover) valve in the subsea tree (0 = closed, 1 = open, 0.5 = any other state)
```

<!-- signal: ESTADO-W1, 0-10610 s, 10610 values -->
![ESTADO-W1](signal-7-ESTADO-W1.svg)

```text
    Channel ESTADO-W1: Valve state, 1 Hz, 0-10610 s.
      description: State of the PWV (production wing valve) in the subsea tree (0 = closed, 1 = open, 0.5 = any other state)
```

<!-- signal: ESTADO-W2, 0-10610 s, 10610 values -->
![ESTADO-W2](signal-8-ESTADO-W2.svg)

```text
    Channel ESTADO-W2: Valve state, 1 Hz, 0-10610 s.
      description: State of the AWV (annulus wing valve) in the subsea tree (0 = closed, 1 = open, 0.5 = any other state)
```

<!-- signal: ESTADO-XO, 0-10610 s, 10610 values -->
![ESTADO-XO](signal-9-ESTADO-XO.svg)

```text
    Channel ESTADO-XO: Valve state, 1 Hz, 0-10610 s.
      description: State of the XO (crossover) valve in the subsea tree (0 = closed, 1 = open, 0.5 = any other state)
```

<!-- signal: P-ANULAR, 0-10610 s, 10610 values -->
![P-ANULAR](signal-10-P-ANULAR.svg)

```text
    Channel P-ANULAR: Pressure, unit Pa, 1 Hz, 0-10610 s.
      description: Pressure in the well annulus, the space around the production tubing, measured in the subsea tree
```

<!-- signal: P-MON-CKP, 0-10610 s, 10610 values -->
![P-MON-CKP](signal-11-P-MON-CKP.svg)

```text
    Channel P-MON-CKP: Pressure, unit Pa, 1 Hz, 0-10610 s.
      description: Upstream pressure of the PCK (production choke) on the platform
```

<!-- signal: P-PDG, 0-10610 s, 10610 values -->
![P-PDG](signal-12-P-PDG.svg)

```text
    Channel P-PDG: Pressure, unit Pa, 1 Hz, 0-10610 s.
      description: Pressure at the PDG (permanent downhole gauge), near the bottom of the well
```

<!-- signal: P-TPT, 0-10610 s, 10610 values -->
![P-TPT](signal-13-P-TPT.svg)

```text
    Channel P-TPT: Pressure, unit Pa, 1 Hz, 0-10610 s.
      description: Pressure at the TPT (temperature and pressure transducer) in the subsea tree, on top of the well at the seabed
```

<!-- signal: T-JUS-CKP, 0-10610 s, 10610 values -->
![T-JUS-CKP](signal-14-T-JUS-CKP.svg)

```text
    Channel T-JUS-CKP: Temperature, unit °C, 1 Hz, 0-10610 s.
      description: Downstream temperature of the PCK (production choke) on the platform
```

<!-- signal: T-PDG, 0-10610 s, 10610 values -->
![T-PDG](signal-15-T-PDG.svg)

```text
    Channel T-PDG: Temperature, unit °C, 1 Hz, 0-10610 s.
      description: Temperature at the PDG (permanent downhole gauge), near the bottom of the well
```

<!-- signal: T-TPT, 0-10610 s, 10610 values -->
![T-TPT](signal-16-T-TPT.svg)

```text
    Channel T-TPT: Temperature, unit °C, 1 Hz, 0-10610 s.
      description: Temperature at the TPT (temperature and pressure transducer) in the subsea tree, on top of the well at the seabed
```

```text
Which event does this recording of an offshore oil well show?
Label set: event_type
Options:
  - Normal Operation
  - Abrupt Increase of BSW: BSW is the share of basic sediment and water in the produced liquid.
  - Spurious Closure of DHSV: DHSV is the downhole safety valve.
  - Severe Slugging
  - Flow Instability
  - Rapid Productivity Loss
  - Quick Restriction in PCK: PCK is the production choke.
  - Scaling in PCK: PCK is the production choke.
  - Hydrate in Production Line
  - Hydrate in Service Line
Answer with one label (Severe Slugging, Flow Instability, ...).
```

## Target

```text
Normal Operation
```
