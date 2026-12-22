# Task 1299

The altitude ranking follows three oxygen saturation windows, which the annotation 'segment' names.

`yang-ai-lab/hearts@1.1.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  segment (The name of the segment in the question.):
    A
  Source: segment_dfs.A
```

<!-- signal: spo, 0-300.01 s, 30001 values -->
![spo](signal-1-spo.svg)

```text
    Channel spo: Oxygen saturation (min-max scaled), 100 Hz, 0-300.01 s.
```

```text
Record 2:
  segment (The name of the segment in the question.):
    B
  Source: segment_dfs.B
```

<!-- signal: spo, 0-300 s, 30000 values -->
![spo](signal-2-spo.svg)

```text
    Channel spo: Oxygen saturation (min-max scaled), 100 Hz, 0-300 s.
```

```text
Record 3:
  segment (The name of the segment in the question.):
    C
  Source: segment_dfs.C
```

<!-- signal: spo, 0-300 s, 30000 values -->
![spo](signal-3-spo.svg)

```text
    Channel spo: Oxygen saturation (min-max scaled), 100 Hz, 0-300 s.
```

```text
You are given three 5-minute segments of SpO2 (oxygen saturation) signals. The annotation 'segment' names the segments A, B and C. Each segment corresponds to one of the altitude ranges provided below:

- 1.5k-2k meters
- 2k-2.5k meters
- 2.5k-3k meters
- 3k-3.5k meters
- 3.5k-4k meters

Your task is to analyze the SpO2 signals and rank the segments from highest altitude to lowest altitude.
```

## Target

```text
A, B, C
```
