"""Prompt snapshots of the Panama electricity load tasks."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            395: "A typical rolling task: the next 16 hours after a history of 512 hours.",
            543: "A rolling task whose history has the five missing hours of the blackout.",
            658: "The horizon of the original authors: the last week before their first test week.",
        }
    )
