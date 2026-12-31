def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            220501: "The 14-day total precipitation of a grid cell.",
            442721: "The 14-day mean temperature of a grid cell.",
        }
    )
