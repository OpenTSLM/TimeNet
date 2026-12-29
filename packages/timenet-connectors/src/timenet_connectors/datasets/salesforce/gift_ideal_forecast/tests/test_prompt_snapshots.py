def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            55341: "A rolling task. Sensor gaps in the history are missing values.",
            25090: "The last 24 hours of a series, the horizon of the BuildingsBench benchmark.",
        }
    )
