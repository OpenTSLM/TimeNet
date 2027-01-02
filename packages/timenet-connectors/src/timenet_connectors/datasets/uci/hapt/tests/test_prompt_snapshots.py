"""Check the prompt fixture and the prompt snapshots of HAPT. See "Prompt snapshots" in docs/connectors.md."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            79: (
                "Sitting, person 2 in the test split. The person holds still, and gravity on the x axis is close to 1 g, "
                "as it is while standing."
            ),
            98: "Walking upstairs, person 2 in the test split, with regular steps on the x axis of the accelerometer.",
            539: (
                "Lying, person 9 in the test split. Gravity is on the y and z axes. In this recording, the sign of y "
                "is the opposite of most others, because the phone was worn differently."
            ),
        }
    )
