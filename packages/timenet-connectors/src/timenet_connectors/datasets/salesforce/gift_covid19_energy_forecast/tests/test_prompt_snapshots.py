"""Prompt snapshots of the city electricity load tasks."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            789: "A typical rolling task: the next 16 hours after a history of 512 hours.",
            1502: "The horizon of the competition: the last 24 hours of the series.",
        }
    )
