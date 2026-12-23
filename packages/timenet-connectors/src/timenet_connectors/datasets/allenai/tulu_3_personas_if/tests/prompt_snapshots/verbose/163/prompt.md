# Task 163

Two constraints: choose one of the options, and answer in JSON.

`allenai/tulu-3-personas-if@1.0.0` · `VerbosePromptRenderer(options=OptionSettings(show=True, shuffle=False, bullet=OptionBullet.DASH, marker=OptionMarker.NONE, marker_separator=OptionMarkerSeparator.PAREN, reply_format=OptionReplyFormat.NAME), render_answer_instructions=True)`

## Input

```text
What is the average cruising speed of a Gulfstream G650 private jet? Choose from the following: ('Mach 0.85', 'Mach 0.90', 'Mach 0.92') and provide the answer using JSON format.
```

## Target

````text
```json
{
  "average_cruising_speed": "Mach 0.85"
}
```
````
