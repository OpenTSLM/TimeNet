def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            3237: (
                "The 9 s window of `chb01_04` from 1459 s to 1468 s. The seizure starts at 1467 s, so only the"
                " last second of the window is seizure (`seizure_overlap` 1), and any overlap makes it `seizure`."
            ),
            53623: (
                "The 7 s window of `chb02_16` from 122 s to 129 s. The seizure starts at 130 s, so the window"
                " ends 1 s before it and is `no seizure`."
            ),
        }
    )
