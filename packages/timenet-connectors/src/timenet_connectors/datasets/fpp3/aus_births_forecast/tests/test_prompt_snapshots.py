def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            17: "A typical history.",
            32: "The last months of a series, with the longest history.",
        }
    )
