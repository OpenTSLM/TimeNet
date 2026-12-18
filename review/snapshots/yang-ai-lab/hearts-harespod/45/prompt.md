# yang-ai-lab/hearts-harespod@1.0.0 · Task 45 · AnswerTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: segment_dfs.A
```

<!-- signal: rsp, 0-300 s, 30000 values -->
![rsp](signal-1-rsp.svg)

```text
    Channel rsp: Respiration (min-max scaled), 100 Hz, 0-300 s.
```

```text
Record 2:
  Source: segment_dfs.B
```

<!-- signal: rsp, 0-300 s, 30000 values -->
![rsp](signal-2-rsp.svg)

```text
    Channel rsp: Respiration (min-max scaled), 100 Hz, 0-300 s.
```

```text
Record 3:
  Source: segment_dfs.C
```

<!-- signal: rsp, 0-300 s, 30000 values -->
![rsp](signal-3-rsp.svg)

```text
    Channel rsp: Respiration (min-max scaled), 100 Hz, 0-300 s.
```

```text
You are given 5-minute segments of respiration signals as the records A, B and C, each holding the signal 'rsp' with its timestamps. Each segment corresponds to one of the altitude ranges provided below:

- 1.5k-2k meters
- 2k-2.5k meters
- 2.5k-3k meters
- 3k-3.5k meters
- 3.5k-4k meters

Your task is to analyze the respiration signals and rank the segments from highest altitude to lowest altitude.

Output your ranking as a list of labels in JSON format:
{
    "ranking": ["label from highest altitude", "label from mid altitude", "label from lowest altitude"]
}
```

## Target

```text
["A", "C", "B"]
```
