def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            353: "A typical history.",
            15: "The longest history of its series.",
        }
    )
