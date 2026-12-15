def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            3203: (
                "The 8 s window of `chb01_04` from 1457 s to 1465 s. The seizure starts at 1467 s, so the window"
                " ends 2 s before it and is `no seizure`."
            ),
            53598: (
                "The 10 s window of `chb02_16` from 121 s to 131 s. The seizure starts at 130 s, so only the"
                " last second of the window is seizure (`seizure_overlap` 1), and any overlap makes it `seizure`."
            ),
        }
    )
