# Task 1349

The same pairing with the basic renderer, which numbers the candidates. The reply names one candidate for each respiration segment, in the order A, B.

`yang-ai-lab/hearts@1.1.0` · `BasicPromptRenderer(shuffle_options=False, show_options=True)`

## Input

<!-- signal: rsp, 0-300.01 s, 30001 values -->
![rsp](signal-1-rsp.svg)

```text
segment: A
```

<!-- signal: rsp, 0-300 s, 30000 values -->
![rsp](signal-2-rsp.svg)

```text
segment: B
Candidate 1:
```

<!-- signal: hr, 0-300 s, 300 values -->
![hr](signal-3-hr.svg)

```text
Candidate 2:
```

<!-- signal: hr, 0-300 s, 300 values -->
![hr](signal-4-hr.svg)

```text
You are given 5-minute segments of respiration and heart rate signals from the same subject at different altitude phases.

The two respiration signals are given first. The annotation 'segment' names them A and B.

The two heart rate signals are the candidates 1 and 2.

Your task is to analyze the signals and pair which heart rate signal corresponds to which respiration signal, based on them being from the same altitude phase. The pairing should reflect which heart rate matches which respiration from the same phase.
```

## Target

```text
Candidate 1
Candidate 2
```
