def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            2282: "HHAR v1 row 238 uses numbered Question and Answer headings. The activity label is withheld.",
            6159: "HHAR v1 row 643 ends with a numbered instruction that belongs in a separate prompt.",
        }
    )
