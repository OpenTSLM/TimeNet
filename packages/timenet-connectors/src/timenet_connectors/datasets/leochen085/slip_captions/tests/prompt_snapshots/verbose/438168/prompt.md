# Task 438168

The Phyatt caption covers two EEG channels and the skin response.

`leochen085/slip-captions@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
Record 1:
  Source: Phyatt
```

<!-- signal: Frontal EEG, 386 steps, 386 values -->
![Frontal EEG](signal-1.svg)

```text
    Channel Frontal EEG: SLIP sensor series.
```

<!-- signal: Galvanic Skin Response, 386 steps, 386 values -->
![Galvanic Skin Response](signal-2.svg)

```text
    Channel Galvanic Skin Response: SLIP sensor series.
```

<!-- signal: Left EEG, 386 steps, 386 values -->
![Left EEG](signal-3.svg)

```text
    Channel Left EEG: SLIP sensor series.
```

<!-- signal: Occipital EEG, 386 steps, 386 values -->
![Occipital EEG](signal-4.svg)

```text
    Channel Occipital EEG: SLIP sensor series.
```

<!-- signal: Photoplethysmography, 386 steps, 386 values -->
![Photoplethysmography](signal-5-Photoplethysmography.svg)

```text
    Channel Photoplethysmography: SLIP sensor series.
```

<!-- signal: Right EEG, 386 steps, 386 values -->
![Right EEG](signal-6.svg)

```text
    Channel Right EEG: SLIP sensor series.
```

```text
Describe the signal features in this Phyatt window. Include relevant statistics, trends, noise or repeating patterns. Use sample positions starting at zero. The channels in order are Frontal EEG, Galvanic Skin Response, Left EEG, Occipital EEG, Photoplethysmography, Right EEG. Name each channel you describe.
```

## Target

```text
For Electroencephalography (Frontal), the signal trends downward from sample 304 to sample 380. The signal trends downward from sample 0 to sample 76.
For Electroencephalography (Right), the signal trends downward from sample 228 to sample 304. The signal trends upward from sample 190 to sample 266.
For Galvanic Skin Response, the mean is 0.00 and the standard deviation is 1.28. The minimum is -2.52 at sample 130 and the maximum is 3.76 at sample 49.
```
