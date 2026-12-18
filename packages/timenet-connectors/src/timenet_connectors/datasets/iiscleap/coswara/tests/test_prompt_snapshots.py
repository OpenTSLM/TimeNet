def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            15616: "Check the original coswara waveform and its sampling clock.",
        },
        records=True,
    )
