# Task 1327

The normalized power of a wind park.

`openstef/liander-2024-forecast@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Input: 460800 s window.
Record 1:
  Source: power measurements
```

<!-- signal: normalized_power, 4387500-4848300 s, 512 values -->
![normalized_power](signal-1-normalized_power.svg)

```text
    Channel normalized_power: Normalized power of a solar or wind park (generation is negative), 0.00111111 Hz, 4387500-4848300 s.
```

```text
Forecast the next 16 values of the normalized power, every 15 minutes, of one wind park in the Netherlands, where generation is negative.
```

## Target

```text
4848300-4862700 s
```
