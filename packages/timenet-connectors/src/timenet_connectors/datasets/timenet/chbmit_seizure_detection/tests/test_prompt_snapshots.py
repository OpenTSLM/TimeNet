def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            3203: (
                "The 8 s window of `chb01_04` from 12275 s to 12283 s on the timeline of its case. The seizure"
                " starts at 12285 s, so the window ends 2 s before it and is `no seizure`."
            ),
            53598: (
                "The 10 s window of `chb02_16` from 65048 s to 65058 s on the timeline of its case. The seizure"
                " starts at 65057 s, so only the last second of the window is seizure (`seizure_overlap` 1), and"
                " any overlap makes it `seizure`."
            ),
        }
    )
