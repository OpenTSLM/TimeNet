def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            1: "The first task, with a short history.",
            1061: "16 steps after the longest history.",
        }
    )
