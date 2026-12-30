"""Check the prompt fixture and the prompt snapshots of PAMAP2. See "Prompt snapshots" in docs/connectors.md."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            10419: "Walking, seen by the chest unit of test participant 106. It has no missing readings.",
            10128: (
                "Running, seen by the hand unit of the same person. 52 of its 600 rows are missing, and the ±6 g "
                "accelerometer reaches its limit."
            ),
            3267: "Folding laundry, an optional activity, seen by the hand unit of test participant 109.",
        }
    )
