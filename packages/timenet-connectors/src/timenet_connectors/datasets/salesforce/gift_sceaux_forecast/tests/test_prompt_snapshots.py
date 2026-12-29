def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            164: "A 16-hour forecast eight hours after a gap of 61 hours, which the history shows as missing.",
            1002: "A typical 16-hour forecast from 512 hours of history.",
            1977: "The 24-hour horizon of BuildingsBench, at the end of the series.",
        }
    )
