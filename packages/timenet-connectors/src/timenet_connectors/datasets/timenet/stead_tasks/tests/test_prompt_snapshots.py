def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            1: "A 9 s window of a noise recording, `109C.TA_201510210555_NO`. No wave arrives, so the reply is empty.",
            422325: (
                "A 14 s window of `109C.TA_20060723155859_EV` that holds both arrivals: P at 7.00 s and S at 18.94 s"
                " of the recording."
            ),
            422326: (
                "The P arrival of the same recording, in a 7 s window that starts at 4.05 s. The reply counts from the"
                " start of the recording, as the prompt asks."
            ),
            422328: "The distance of the same earthquake, 102 km, asked for on the whole recording.",
        }
    )
