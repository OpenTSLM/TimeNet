def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            50502: "Two synthetic channels are generated from one caption.",
            111309: "A single named channel is generated from the released description.",
        }
    )
