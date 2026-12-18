# yang-ai-lab/hearts-coughvid@1.0.0 · Task 225 · ScalarPredictionTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: audio
```

<!-- signal: audio, 0-9.9 s, 475200 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-9.9 s.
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
-498.744873046875
83.90512084960938
0.24758434295654297
14.776717185974121
16.39895248413086
-2.78200101852417
4.648180961608887
2.8087668418884277
-3.176085948944092
2.373804807662964
-1.8251621723175049
-3.538705825805664
0.7734540700912476
95.43306732177734
52.05333709716797
41.00603485107422
18.253015518188477
20.513324737548828
16.43478012084961
14.37075138092041
11.566082000732422
11.608936309814453
11.943657875061035
11.481058120727539
8.504045486450195
8.265554428100586
```
