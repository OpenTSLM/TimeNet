def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            3942: "A home with the full history of 512 hours.",
            5012: "HomeF shortly after the meter dropout of 2 November 2015, with missing values in the history.",
        }
    )
