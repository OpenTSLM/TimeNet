def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            541: (
                "Representative noise trace, `113A.AE_20180115001730_NO`. Nothing in the prompt but the "
                "signals may tell noise from an earthquake, so the channel code is not shown."
            ),
            235427: (
                "Representative earthquake trace, `109C.TA_20060723155859_EV`, magnitude 3.6 at 102 km. The P "
                "wave arrives at 7.00 s, the S wave at 18.94 s, and the coda ends at 28.96 s."
            ),
        }
    )
