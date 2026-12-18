# yang-ai-lab/hearts-coughvid@1.0.0 · Task 255 · ScalarPredictionTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: audio
```

<!-- signal: audio, 0-5.16 s, 247680 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-5.16 s.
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
-268.5210266113281
125.8750991821289
-40.326332092285156
27.392230987548828
12.558415412902832
-28.799850463867188
15.30412769317627
1.2450836896896362
-22.371150970458984
-4.357837677001953
-11.77934741973877
-10.081298828125
-2.378416061401367
123.96308135986328
58.12973403930664
49.2643928527832
22.81924819946289
16.694107055664062
25.48249053955078
16.99431800842285
14.241863250732422
14.767845153808594
12.090533256530762
8.843527793884277
8.88720703125
12.04788589477539
```
