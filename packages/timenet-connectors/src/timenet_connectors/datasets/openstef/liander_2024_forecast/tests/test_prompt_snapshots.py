def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            1327: "The normalized power of a wind park.",
            8465: "The active power in a medium-voltage cable.",
            13758: "The active power of a substation installation.",
        }
    )
