"""Check the prompt fixture and the prompt snapshots of CAPTURE-24. See "Prompt snapshots" in docs/connectors.md."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            628397: (
                "Activity type, test participant P101: 10 s of walking, 9.6 h into a day-long recording from the "
                "dominant wrist. It stands for the windows with regular movement."
            ),
            1563159: (
                "Movement behavior, the same walking window as task 628397. Each window gives one task per label set,"
                " so the pair shows both label sets on the same values."
            ),
            632169: (
                "Activity type, P101: 10 s of sleep, 23.3 h into the recording. Sleep is the most common class of the"
                " test split, at about a third of its windows."
            ),
            627668: (
                "Activity type, P101: 10 s of bicycling, 7.4 h into the recording. One of the rarest classes, at "
                "about 1% of the test windows."
            ),
        }
    )
