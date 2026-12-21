"""Check the prompt fixture and the prompt snapshots of EngineMT-QA. See "Prompt snapshots" in docs/connectors.md."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            72815: (
                "Understanding, test line 42: an open question about row 75611, which ends a flight. The release pads "
                "its last 404 steps with zeros, which the Record holds as nulls."
            ),
            72373: (
                "Perception, test line 2: the fault cause, a multi-label question. The prompt leaves out the six "
                "options, which the label set holds."
            ),
            72342: "Reasoning, test line 0: a joined Record of the first 60 steps of 10 rows, on an ordinal axis.",
            72344: "Decision-Making, test line 0: an open question about the same joined Record as task 72342.",
        }
    )
