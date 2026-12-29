def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            200: "A typical history.",
            19: "The longest history of its series.",
        }
    )
