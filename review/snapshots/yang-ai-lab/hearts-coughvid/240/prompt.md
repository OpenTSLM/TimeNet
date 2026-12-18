# yang-ai-lab/hearts-coughvid@1.0.0 · Task 240 · ScalarPredictionTask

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
-522.437255859375
10.285616874694824
2.966585636138916
0.04048246145248413
1.1937668323516846
1.635926365852356
0.4585123062133789
-0.13028019666671753
0.11672793328762054
-0.06180838122963905
-0.6985294818878174
-1.2467120885849
-1.6688815355300903
39.120689392089844
37.86083984375
10.367112159729004
8.248217582702637
5.853071689605713
6.486073017120361
3.367598295211792
2.995422601699829
2.4669363498687744
2.311380386352539
2.6532888412475586
4.148375034332275
6.003742218017578
```
