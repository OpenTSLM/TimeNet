def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            51: "One constraint: a sentence without a comma.",
            163: "Two constraints: choose one of the options, and answer in JSON.",
            169: "The prompt contains the raw text of two constraint labels.",
        }
    )
