def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            89072: "One Web Traffic signal has a question about its statistics and about two trends.",
            289651: "Three Capture24 axes are shown at 30 Hz. The question is about the Y axis only.",
            388977: "The Phyatt question names two EEG channels and the skin response in the order of the answer.",
            460549: "A dalia window has six signals of four types at 65 Hz.",
        }
    )
