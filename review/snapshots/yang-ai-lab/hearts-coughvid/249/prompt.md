# yang-ai-lab/hearts-coughvid@1.0.0 · Task 249 · ScalarPredictionTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: audio
```

<!-- signal: audio, 0-9.72 s, 466560 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-9.72 s.
```

```text
Predict mfcc_mean_std.
One audio recording is provided as the signal 'audio'. It is a cough audio sampled at 48 kHz. Calculate the Mel Frequency Cepstral Coefficients (MFCCs) with 13 coefficients, then compute the mean and standard deviation of each MFCC over time. Please output your final answer in the following JSON format without any other text:
{
    "mfcc_mean": [list of 13 floats],
    "mfcc_std": [list of 13 floats]
}
```

## Target

```text
-420.8859558105469
65.8007583618164
-10.7900972366333
2.764101266860962
1.278734803199768
-8.018376350402832
-0.05811932310461998
-12.552244186401367
-16.722444534301758
-6.393389701843262
-6.561152935028076
-0.30624908208847046
1.3727953433990479
117.372314453125
75.72884368896484
33.849605560302734
23.536823272705078
20.497743606567383
19.220609664916992
16.278865814208984
18.007911682128906
19.104299545288086
14.807103157043457
12.55976676940918
13.643560409545898
13.0029935836792
```
