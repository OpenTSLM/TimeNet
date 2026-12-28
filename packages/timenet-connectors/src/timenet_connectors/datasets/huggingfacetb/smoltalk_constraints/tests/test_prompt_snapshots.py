def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            3: "Train row: a question with one constraint, a minimum number of bullet points.",
            10: "Train row: constraints without a question, so the reply is filler text.",
            34427: "Test row: a question after three constraints.",
        }
    )
