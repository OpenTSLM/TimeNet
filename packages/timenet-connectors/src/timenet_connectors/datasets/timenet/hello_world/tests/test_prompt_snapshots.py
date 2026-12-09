"""Check the prompt fixture and the prompt snapshots of hello-world. See "Prompt snapshots" in docs/connectors.md."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            1: (
                "A 1 s sine and cosine at 16 Hz from the synthetic generator, classified as a whole Record. It stands"
                " for the Record-level classification task."
            ),
            2: (
                "The same two channels, from a Record with the annotation `cohort: A`. It stands for the answer "
                "tasks, whose target holds a rationale."
            ),
            5: (
                "A 0.25 s window of the sine at the onset of the wave. It stands for the windowed tasks, which see "
                "only part of a Signal."
            ),
        }
    )
