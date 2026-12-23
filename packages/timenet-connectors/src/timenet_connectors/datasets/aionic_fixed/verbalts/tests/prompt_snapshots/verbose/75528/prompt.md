# Task 75528

A single forecast describes six hours of corrected Jena weather data across 21 channels.

`aionic-fixed/verbalts@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Generate 36 samples per channel every 10 minutes for Weather. Return these channels in order: CO2, H2OC, PAR, SWDR, T, Tdew, Tlog, Tpot, VPact, VPdef, VPmax, max. PAR, max. wv, p, rain, raining, rh, rho, sh, wd, wv. Values are dimensionless z-scores.

It's the early morning of a day in June. The current weather is clear. The weather is expected to remain clear, turning sunny towards the end. The temperature is slightly fluctuating around the low to mid 20s. There is a Gentle Breeze from the South to South-southwest. The atmospheric pressure is on the lower side of Average Pressure. The humidity is moderately low, showing slight variations.
```

## Target

```text
Record 1:
  Source: VerbalTS Weather
```

<!-- signal: CO2, 0-21600 s, 36 values -->
![CO2](signal-1-CO2.svg)

```text
    Channel CO2: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: H2OC, 0-21600 s, 36 values -->
![H2OC](signal-2-H2OC.svg)

```text
    Channel H2OC: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: PAR, 0-21600 s, 36 values -->
![PAR](signal-3-PAR.svg)

```text
    Channel PAR: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: SWDR, 0-21600 s, 36 values -->
![SWDR](signal-4-SWDR.svg)

```text
    Channel SWDR: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: T, 0-21600 s, 36 values -->
![T](signal-5-T.svg)

```text
    Channel T: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: Tdew, 0-21600 s, 36 values -->
![Tdew](signal-6-Tdew.svg)

```text
    Channel Tdew: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: Tlog, 0-21600 s, 36 values -->
![Tlog](signal-7-Tlog.svg)

```text
    Channel Tlog: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: Tpot, 0-21600 s, 36 values -->
![Tpot](signal-8-Tpot.svg)

```text
    Channel Tpot: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: VPact, 0-21600 s, 36 values -->
![VPact](signal-9-VPact.svg)

```text
    Channel VPact: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: VPdef, 0-21600 s, 36 values -->
![VPdef](signal-10-VPdef.svg)

```text
    Channel VPdef: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: VPmax, 0-21600 s, 36 values -->
![VPmax](signal-11-VPmax.svg)

```text
    Channel VPmax: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: max. PAR, 0-21600 s, 36 values -->
![max. PAR](signal-12.svg)

```text
    Channel max. PAR: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: max. wv, 0-21600 s, 36 values -->
![max. wv](signal-13.svg)

```text
    Channel max. wv: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: p, 0-21600 s, 36 values -->
![p](signal-14-p.svg)

```text
    Channel p: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: rain, 0-21600 s, 36 values -->
![rain](signal-15-rain.svg)

```text
    Channel rain: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: raining, 0-21600 s, 36 values -->
![raining](signal-16-raining.svg)

```text
    Channel raining: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: rh, 0-21600 s, 36 values -->
![rh](signal-17-rh.svg)

```text
    Channel rh: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: rho, 0-21600 s, 36 values -->
![rho](signal-18-rho.svg)

```text
    Channel rho: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: sh, 0-21600 s, 36 values -->
![sh](signal-19-sh.svg)

```text
    Channel sh: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: wd, 0-21600 s, 36 values -->
![wd](signal-20-wd.svg)

```text
    Channel wd: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```

<!-- signal: wv, 0-21600 s, 36 values -->
![wv](signal-21-wv.svg)

```text
    Channel wv: Jena weather variable (z-scored), 0.00166667 Hz, 0-21600 s.
```
