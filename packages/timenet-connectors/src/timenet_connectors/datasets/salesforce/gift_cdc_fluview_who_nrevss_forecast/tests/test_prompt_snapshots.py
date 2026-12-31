def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            7: "Specimens tested in the whole country, with summers without reports in the history.",
            4128: "A state: specimens positive for influenza A.",
            1038: "The variant virus H3N2v, which is 0 in most weeks.",
        }
    )
