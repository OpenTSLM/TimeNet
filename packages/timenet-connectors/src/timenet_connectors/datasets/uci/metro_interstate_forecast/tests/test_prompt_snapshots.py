def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            83: "The series before the long gap, with missing hours in the history.",
            1553: "The series after the long gap.",
        }
    )
