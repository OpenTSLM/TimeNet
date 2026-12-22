def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            3203: (
                "The 8 s window of `chb01_04` from 12275 s to 12283 s on the timeline of its case. The seizure"
                " starts at 12285 s, so the window ends 2 s before it and is `no seizure`."
            ),
            3205: (
                "The 6 s window of `chb01_04` from 12283 s to 12289 s on the timeline of its case. The seizure"
                " starts at 12285 s, so the last 4 s of the window are seizure (`seizure_overlap` 4, two thirds"
                " of the window), and it is `seizure`."
            ),
        }
    )
