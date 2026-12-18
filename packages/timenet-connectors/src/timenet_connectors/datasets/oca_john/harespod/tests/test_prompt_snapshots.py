def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            7: "The original continuous recording is shown before window selection.",
        },
        records=True,
    )
