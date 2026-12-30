# Task 905

Event type of a real well in the test split: the downhole safety valve closes. The well has 10 of the 27 variables. The downhole gauge is stuck at 0 for the whole recording.

`petrobras/three-w@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: Well
```

<!-- signal: ESTADO-M2, 0-13818 s, 13818 values -->
![ESTADO-M2](signal-1-ESTADO-M2.svg)

```text
    Channel ESTADO-M2: Valve state, 1 Hz, 0-13818 s.
      description: State of the AMV (annulus master valve) in the subsea tree (0 = closed, 1 = open, 0.5 = any other state)
```

<!-- signal: ESTADO-PXO, 0-13818 s, 13818 values -->
![ESTADO-PXO](signal-2-ESTADO-PXO.svg)

```text
    Channel ESTADO-PXO: Valve state, 1 Hz, 0-13818 s.
      description: State of the PXO (pig-crossover) valve in the subsea tree (0 = closed, 1 = open, 0.5 = any other state)
```

<!-- signal: ESTADO-W2, 0-13818 s, 13818 values -->
![ESTADO-W2](signal-3-ESTADO-W2.svg)

```text
    Channel ESTADO-W2: Valve state, 1 Hz, 0-13818 s.
      description: State of the AWV (annulus wing valve) in the subsea tree (0 = closed, 1 = open, 0.5 = any other state)
```

<!-- signal: ESTADO-XO, 0-13818 s, 13818 values -->
![ESTADO-XO](signal-4-ESTADO-XO.svg)

```text
    Channel ESTADO-XO: Valve state, 1 Hz, 0-13818 s.
      description: State of the XO (crossover) valve in the subsea tree (0 = closed, 1 = open, 0.5 = any other state)
```

<!-- signal: P-ANULAR, 0-13818 s, 13818 values -->
![P-ANULAR](signal-5-P-ANULAR.svg)

```text
    Channel P-ANULAR: Pressure, unit Pa, 1 Hz, 0-13818 s.
      description: Pressure in the well annulus, the space around the production tubing, measured in the subsea tree
```

<!-- signal: P-PDG, 0-13818 s, 13818 values -->
![P-PDG](signal-6-P-PDG.svg)

```text
    Channel P-PDG: Pressure, unit Pa, 1 Hz, 0-13818 s.
      description: Pressure at the PDG (permanent downhole gauge), near the bottom of the well
```

<!-- signal: P-TPT, 0-13818 s, 13818 values -->
![P-TPT](signal-7-P-TPT.svg)

```text
    Channel P-TPT: Pressure, unit Pa, 1 Hz, 0-13818 s.
      description: Pressure at the TPT (temperature and pressure transducer) in the subsea tree, on top of the well at the seabed
```

<!-- signal: QGL, 0-13818 s, 13818 values -->
![QGL](signal-8-QGL.svg)

```text
    Channel QGL: Flow rate, unit m³/s, 1 Hz, 0-13818 s.
      description: Gas lift flow rate on the platform
```

<!-- signal: T-PDG, 0-13818 s, 13818 values -->
![T-PDG](signal-9-T-PDG.svg)

```text
    Channel T-PDG: Temperature, unit °C, 1 Hz, 0-13818 s.
      description: Temperature at the PDG (permanent downhole gauge), near the bottom of the well
```

<!-- signal: T-TPT, 0-13818 s, 13818 values -->
![T-TPT](signal-10-T-TPT.svg)

```text
    Channel T-TPT: Temperature, unit °C, 1 Hz, 0-13818 s.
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
Answer with one label (Abrupt Increase of BSW, Rapid Productivity Loss, ...).
```

## Target

```text
Spurious Closure of DHSV
```
