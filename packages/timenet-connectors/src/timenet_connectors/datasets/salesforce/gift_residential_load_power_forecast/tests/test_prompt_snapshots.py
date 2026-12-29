def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            396419: "The sum of the power readings in each minute.",
            201017: "The minimum of the power readings in each minute.",
            441753: "The maximum of the power readings in each minute.",
        }
    )
