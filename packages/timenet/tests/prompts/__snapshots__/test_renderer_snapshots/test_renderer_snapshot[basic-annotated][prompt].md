# Task 2

The basic renderer with every kind of annotation: a Signal's annotations go into its caption, and a text list becomes a numbered list.

`BasicPromptRenderer(shuffle_options=False)`

## Input

<!-- signal: x, 10-20 s, 1000 values -->
![x](test_renderer_snapshot%5Bbasic-annotated%5D%5Bsignal-1-x%5D.svg)

```text
spike: big
stimulus
note: line one:
line two
```

```text
steps:
1. sit down
2. stand up
events:
1. step
2. turn
placement: left wrist
range: 8 g
Which label matches the input? Options: light, moderate-vigorous, sedentary, sleep. Answer with one label.
```

## Target

```text
sleep
```
