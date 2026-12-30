# Task 2

A matching task with three candidates of two channels. The second has an annotation on its Record and one on a Signal.

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: Axivity AX3
```

<!-- signal: y, 0-30 s, 3000 values -->
![y](signal-1-y.svg)

```text
    Channel y: Wrist acceleration, unit g, 100 Hz, 0-30 s.
```

<!-- signal: z, 0-30 s, 3000 values -->
![z](signal-2-z.svg)

```text
    Channel z: Wrist acceleration, unit g, 100 Hz, 0-30 s.
```

```text
Candidate 1:
  Source: Axivity AX3
```

<!-- signal: x, 0-30 s, 3000 values -->
![x](signal-3-x.svg)

```text
    Channel x: Wrist acceleration, unit g, 100 Hz, 0-30 s.
```

<!-- signal: y, 0-30 s, 3000 values -->
![y](signal-4-y.svg)

```text
    Channel y: Wrist acceleration, unit g, 100 Hz, 0-30 s.
```

```text
Candidate 2:
  site: clinic B
  Source: Axivity AX3
```

<!-- signal: y, 0-30 s, 3000 values -->
![y](signal-5-y.svg)

```text
    Channel y: Wrist acceleration, unit g, 100 Hz, 0-30 s.
      note: loose strap
```

<!-- signal: z, 0-30 s, 3000 values -->
![z](signal-6-z.svg)

```text
    Channel z: Wrist acceleration, unit g, 100 Hz, 0-30 s.
```

```text
Candidate 3:
  Source: Axivity AX3
```

<!-- signal: x, 0-30 s, 3000 values -->
![x](signal-7-x.svg)

```text
    Channel x: Wrist acceleration, unit g, 100 Hz, 0-30 s.
```

<!-- signal: z, 0-30 s, 3000 values -->
![z](signal-8-z.svg)

```text
    Channel z: Wrist acceleration, unit g, 100 Hz, 0-30 s.
```

```text
Which candidate is from the same subject?
```

## Target

```text
Candidate 2
```
