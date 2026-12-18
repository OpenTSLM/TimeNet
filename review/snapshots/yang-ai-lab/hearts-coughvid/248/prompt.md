# yang-ai-lab/hearts-coughvid@1.0.0 · Task 248 · ScalarPredictionTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: audio
```

<!-- signal: audio, 0-9.96 s, 478080 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-9.96 s.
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
-380.4779968261719
93.68352508544922
14.639358520507812
14.974204063415527
10.49782657623291
11.285401344299316
7.580163955688477
3.3834011554718018
-8.206543922424316
-0.1307191401720047
-1.8821825981140137
-3.4790806770324707
-3.414921998977661
136.7070770263672
46.19779968261719
32.91804122924805
16.15386390686035
12.636232376098633
9.084749221801758
12.911233901977539
7.562931060791016
15.787528038024902
9.407906532287598
8.736516952514648
11.741923332214355
7.793247222900391
```
