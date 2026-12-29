# Task 83

16 steps after the longest history.

`uci/appliances-energy-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 307200 s window.
Record 1:
  Source: energy meters
```

<!-- signal: appliances_energy, 538800-846000 s, 512 values -->
![appliances_energy](signal-1-appliances_energy.svg)

```text
    Channel appliances_energy: Energy use of the appliances per 10 minutes, unit Wh, 0.00166667 Hz, 538800-846000 s.
```

```text
Forecast the next 16 values of the energy that the appliances of one house in Belgium use in each 10 minutes.
```

## Target

```text
846000-855600 s
```
