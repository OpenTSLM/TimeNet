def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            50502: "Check the original vctk waveform and its sampling clock.",
        },
        records=True,
    )
