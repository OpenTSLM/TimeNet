def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            1109: "A rolling task: 16 hours after the longest history.",
            1252: "A task with the horizon of BuildingsBench: the last 24 hours. The history has gaps.",
        }
    )
