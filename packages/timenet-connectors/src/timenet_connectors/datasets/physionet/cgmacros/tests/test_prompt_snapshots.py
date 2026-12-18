def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            1: "Check glucose readings and activity channels on the same timeline.",
        },
        records=True,
    )
