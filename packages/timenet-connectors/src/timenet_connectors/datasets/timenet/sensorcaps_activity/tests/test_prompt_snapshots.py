def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            1: "Standing in HHAR. The axes remain nearly steady throughout the window.",
            9569: "Jogging in MotionSense. The six channels show repeated motion.",
            24175: "Lying in UCI, the least frequent class in the training data.",
        }
    )
