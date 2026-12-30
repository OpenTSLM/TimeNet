def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            117182: "The Web Traffic question keeps the first trend and omits the interval distorted by a spike.",
            288764: "Three Capture24 axes are shown at 30 Hz. The question is about the Y axis only.",
            387812: "The Phyatt question names two EEG channels and the skin response in the order of the answer.",
            459376: "A dalia window has six signals of four types at 65 Hz.",
        }
    )
