def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            5001: "A rolling task: 16 hours after the longest history.",
            49623: "A task with the horizon of BuildingsBench: the last 24 hours of the series.",
        }
    )
