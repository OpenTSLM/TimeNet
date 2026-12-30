"""Check the prompt fixture and the prompt snapshots of MotionSense. See "Prompt snapshots" in docs/connectors.md."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            769: (
                "Upstairs, test split. The turns of the staircase show as slow rotation around the vertical, on top "
                "of the steps."
            ),
            2368: "Jogging, test split. The steps are faster and the acceleration is much stronger than in walking.",
            2714: "Sitting, test split. The phone hardly moves, so its orientation is the main sign of sitting.",
        }
    )
