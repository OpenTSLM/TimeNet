def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            549: "The masked input and the held-out glucose readings appear in separate sections.",
            790: "Cough audio and selected symptoms are supplied together.",
        }
    )
