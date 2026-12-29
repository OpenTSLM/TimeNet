def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            1061: "An experiment that is one series.",
            1578: "The part of an experiment after a gap.",
        }
    )
