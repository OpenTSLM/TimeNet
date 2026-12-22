def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            3777: "Environmental readings indexed by sample position, with a normal window as the target.",
            35976: "A 500 Hz ECG window with an anomaly label for the whole window.",
        }
    )
