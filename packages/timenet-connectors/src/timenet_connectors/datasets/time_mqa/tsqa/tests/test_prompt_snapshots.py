def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            3777: "Environmental readings indexed by sample position, with a normal window as the target.",
            35976: "A 500 Hz ECG window with an anomaly label for the whole window.",
            70192: "Ten phone readings per axis at 20 Hz. The six activity labels follow the question order.",
            58892: "One reading per axis from the ankle, thigh and hip sensors. The task asks whether gait froze.",
            99242: "An earnings call excerpt and ten historical returns paired with a text answer.",
            144946: "An influenza forecast from prose. The citation [24,25] stays in the text.",
        }
    )
