def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            83: "16 steps after the longest history.",
            789: "A later window of the same series.",
        }
    )
