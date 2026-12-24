# Task 1299

The same ranking with the basic renderer. Each window is followed by its segment name, and the reply is text.

`yang-ai-lab/hearts@1.1.0` · `BasicPromptRenderer(shuffle_options=False, show_options=True)`

## Input

<!-- signal: spo, 0-300.01 s, 30001 values -->
![spo](signal-1-spo.svg)

```text
segment: A
```

<!-- signal: spo, 0-300 s, 30000 values -->
![spo](signal-2-spo.svg)

```text
segment: B
```

<!-- signal: spo, 0-300 s, 30000 values -->
![spo](signal-3-spo.svg)

```text
segment: C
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
