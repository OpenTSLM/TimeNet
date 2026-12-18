def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            25251: "Check the original coughvid waveform and its sampling clock.",
        },
        records=True,
    )
