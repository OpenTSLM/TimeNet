# Task 388977

The Phyatt question names two EEG channels and the skin response in the order of the answer.

`leochen085/slip-captions@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: Phyatt
```

<!-- signal: Electroencephalography (Frontal), 386 steps, 386 values -->
![Electroencephalography (Frontal)](signal-1.svg)

```text
    Channel Electroencephalography (Frontal): EEG.
```

<!-- signal: Electroencephalography (Left), 386 steps, 386 values -->
![Electroencephalography (Left)](signal-2.svg)

```text
    Channel Electroencephalography (Left): EEG.
```

<!-- signal: Electroencephalography (Occipital), 386 steps, 386 values -->
![Electroencephalography (Occipital)](signal-3.svg)

```text
    Channel Electroencephalography (Occipital): EEG.
```

<!-- signal: Electroencephalography (Right), 386 steps, 386 values -->
![Electroencephalography (Right)](signal-4.svg)

```text
    Channel Electroencephalography (Right): EEG.
```

<!-- signal: Galvanic Skin Response, 386 steps, 386 values -->
![Galvanic Skin Response](signal-5.svg)

```text
    Channel Galvanic Skin Response: GSR.
```

<!-- signal: Photoplethysmography, 386 steps, 386 values -->
![Photoplethysmography](signal-6-Photoplethysmography.svg)

```text
    Channel Photoplethysmography: PPG.
```

```text
The channels in order are Electroencephalography (Frontal), Electroencephalography (Left), Electroencephalography (Occipital), Electroencephalography (Right), Galvanic Skin Response, Photoplethysmography. Answer the questions about each channel below. Sample positions start at zero.
Electroencephalography (Frontal): Is the linear trend from sample 304 to sample 380 upward or downward? Is the linear trend from sample 0 to sample 76 upward or downward?
Electroencephalography (Right): Is the linear trend from sample 228 to sample 304 upward or downward? Is the linear trend from sample 190 to sample 266 upward or downward?
Galvanic Skin Response: Estimate the mean, population standard deviation, minimum and maximum. Report each to two decimal places. Give one sample position for the minimum and one for the maximum.
```

## Target

```text
Electroencephalography (Frontal): The linear trend from sample 304 to sample 380 is downward. The linear trend from sample 0 to sample 76 is downward.
Electroencephalography (Right): The linear trend from sample 228 to sample 304 is downward. The linear trend from sample 190 to sample 266 is upward.
Galvanic Skin Response: The mean is 0.00 and the standard deviation is 1.28. The minimum is -2.52 at sample 130 and the maximum is 3.76 at sample 49.
```
