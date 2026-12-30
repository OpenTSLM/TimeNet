"""Check the prompt fixture and the prompt snapshots of 3W. See "Prompt snapshots" in docs/connectors.md."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            905: (
                "Event type of a real well in the test split: the downhole safety valve closes. The well has 10 of the "
                "27 variables. The downhole gauge is stuck at 0 for the whole recording."
            ),
            338: (
                "Event type of a real well in the test split: 2.9 hours of normal operation with 16 variables. Normal "
                "operation is the most common event type."
            ),
            2694: (
                "Event type of a real well with 17 variables: a quick restriction in the production choke. It stands "
                "for wells that record the choke opening and the valve states."
            ),
        }
    )
