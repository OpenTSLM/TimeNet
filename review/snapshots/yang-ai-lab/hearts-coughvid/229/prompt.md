# yang-ai-lab/hearts-coughvid@1.0.0 · Task 229 · ScalarPredictionTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: audio
```

<!-- signal: audio, 0-9.84 s, 472320 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-9.84 s.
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
-386.665283203125
93.67705535888672
-5.619785785675049
-14.123909950256348
-9.871915817260742
-5.240407943725586
10.261271476745605
-0.5185636878013611
-17.08613395690918
-19.84098243713379
-18.351930618286133
-5.375804424285889
3.7360661029815674
102.60316467285156
67.6710205078125
46.25977325439453
30.52509880065918
25.098403930664062
25.38492202758789
19.150070190429688
16.002010345458984
21.472192764282227
19.76334571838379
17.157020568847656
17.837562561035156
14.895366668701172
```
