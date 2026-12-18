# yang-ai-lab/hearts-coughvid@1.0.0 · Task 261 · ScalarPredictionTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: audio
```

<!-- signal: audio, 0-9.36 s, 449280 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-9.36 s.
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
-394.64678955078125
19.16792869567871
-8.979031562805176
3.22825288772583
-0.19829002022743225
3.43743634223938
-12.213907241821289
10.561293601989746
-9.150044441223145
4.877492427825928
-8.994447708129883
-1.6402615308761597
-10.074666976928711
204.56106567382812
38.112205505371094
20.943084716796875
11.749507904052734
16.064117431640625
12.529866218566895
17.035621643066406
13.295451164245605
13.606568336486816
9.835949897766113
11.507455825805664
7.551308631896973
12.66092300415039
```
