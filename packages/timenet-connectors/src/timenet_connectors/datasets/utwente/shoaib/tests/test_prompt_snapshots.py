"""Check the prompt fixture and the prompt snapshots of Shoaib. See "Prompt snapshots" in docs/connectors.md."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            8583: (
                "Jogging in the test split, from the phone in the right pocket. The accelerometer reaches its limit "
                "of 2 g."
            ),
            9023: "Walking upstairs in the test split, from the phone on the wrist, where the arm swing dominates.",
            8739: (
                "Sitting in the test split, from the phone on the belt. The phone hardly moves, and its magnetometer "
                "shows a field that metal nearby disturbs."
            ),
        }
    )
