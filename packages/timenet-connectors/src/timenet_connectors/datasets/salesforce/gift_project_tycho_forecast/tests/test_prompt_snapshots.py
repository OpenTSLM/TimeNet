def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            27: "Weekly cases of a disease in a state.",
            207: "Weekly deaths from a disease in a city, after the longest history.",
        }
    )
