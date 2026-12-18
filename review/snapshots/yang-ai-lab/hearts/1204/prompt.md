# yang-ai-lab/hearts@1.1.0 · Task 1204 · ScalarPredictionTask

`VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: audio
```

<!-- signal: audio, 0-5.34 s, 256320 values -->
![audio](signal-1-audio.svg)

```text
    Channel audio: Audio waveform, 48000 Hz, 0-5.34 s.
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
-529.3529663085938
20.553836822509766
-12.695972442626953
5.7328877449035645
-1.3550207614898682
-5.608442783355713
4.920286655426025
-3.383357048034668
-3.2496790885925293
1.3582392930984497
-4.213869571685791
0.49786895513534546
1.5505738258361816
122.84960174560547
53.14738845825195
41.35803985595703
16.144256591796875
8.926543235778809
19.246320724487305
11.05465316772461
10.243998527526855
9.61882209777832
8.838868141174316
10.33678913116455
4.750306606292725
6.1685357093811035
```
