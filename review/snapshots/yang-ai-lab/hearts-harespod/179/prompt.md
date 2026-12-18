# yang-ai-lab/hearts-harespod@1.0.0 · Task 179 · TSCorrespondenceTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: respiration_dfs.respiration_A
```

<!-- signal: rsp, 0-300 s, 30000 values -->
![rsp](signal-1-rsp.svg)

```text
    Channel rsp: Respiration (min-max scaled), 100 Hz, 0-300 s.
```

```text
Record 2:
  Source: respiration_dfs.respiration_B
```

<!-- signal: rsp, 0-300.01 s, 30001 values -->
![rsp](signal-2-rsp.svg)

```text
    Channel rsp: Respiration (min-max scaled), 100 Hz, 0-300.01 s.
```

```text
You are given 5-minute segments of respiration and SpO2 (oxygen saturation) signals from the same subject at different altitude phases.

The respiration signals are the records respiration_A and respiration_B, each holding the signal 'rsp' with its timestamps.

The SpO2 signals are the records spo_1 and spo_2, each holding the signal 'spo' with its timestamps.

Your task is to analyze the signals and pair which SpO2 signal corresponds to which respiration signal, based on them being from the same altitude phase. The pairing should reflect which SpO2 matches which respiration from the same phase.

Output your pairing as a dictionary in JSON format without any other text, for example:
{
    "pairing": {"A": "1", "B": "2"} # or {"A": "2", "B": "1"}
}
Candidates
Record 1:
  Source: spo_dfs.spo_1
```

<!-- signal: spo, 0-300.01 s, 30001 values -->
![spo](signal-3-spo.svg)

```text
    Channel spo: Oxygen saturation (min-max scaled), 100 Hz, 0-300.01 s.
```

```text
Record 2:
  Source: spo_dfs.spo_2
```

<!-- signal: spo, 0-300 s, 30000 values -->
![spo](signal-4-spo.svg)

```text
    Channel spo: Oxygen saturation (min-max scaled), 100 Hz, 0-300 s.
```

## Target

```text
Record 1 matches candidate 2
Record 2 matches candidate 1
```
