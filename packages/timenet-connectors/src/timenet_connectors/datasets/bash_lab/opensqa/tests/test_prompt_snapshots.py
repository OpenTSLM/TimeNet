def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            98128: "Check that the v2 HHAR caption excludes the derived feature array.",
            7554: "A hypothetical movement question uses all six inertial channels.",
        }
    )
