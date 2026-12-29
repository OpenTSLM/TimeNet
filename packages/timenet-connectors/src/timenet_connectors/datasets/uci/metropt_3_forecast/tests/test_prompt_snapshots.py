def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            664: "The motor current of a working compressor.",
            12419: "A task from another recording.",
        }
    )
