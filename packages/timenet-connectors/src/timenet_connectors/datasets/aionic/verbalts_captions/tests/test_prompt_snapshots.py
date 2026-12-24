def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            28001: "The trend and local features are described from 128 synthetic samples.",
            60006: "Both synthetic channels are shown so their relationship can be described.",
            78547: "The HUFL signal is supplied at 15-minute intervals and the corrected caption is the answer.",
            89328: "A full day of the Istanbul traffic index is supplied in 10-minute intervals.",
        }
    )
