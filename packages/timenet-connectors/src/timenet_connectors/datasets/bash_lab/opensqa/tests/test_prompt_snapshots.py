def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            2282: "HHAR v1 row 238 uses numbered Question and Answer headings. The activity label is withheld.",
            6159: "HHAR v1 row 643 ends with a numbered instruction that belongs in a separate prompt.",
            197922: (
                "PAMAP2 v2 row 4. The prompt calls the third column gyroscope Z. "
                "The inherited signal identifies the physical channel as magnetometer X."
            ),
        }
    )
