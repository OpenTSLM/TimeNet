def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            1: "A single BIDMC32HR signal is described by its trend, noise and detected cycle.",
            99000: "The Web Traffic answer includes extrema at specific sample positions and two trends.",
            319246: "Three Capture24 axes are shown. The caption describes the X and Y axes.",
            368683: "The skin response and ECG have different features and appear in reverse order in the answer.",
            438168: "The Phyatt caption covers two EEG channels and the skin response.",
            513279: "A complete Dalia window includes six signals and no activity label in the answer.",
        }
    )
