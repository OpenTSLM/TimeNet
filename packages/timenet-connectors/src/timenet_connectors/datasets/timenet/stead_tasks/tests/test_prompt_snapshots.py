def test_prompt_snapshots(check_prompt_snapshots):
    # One task of each question type, all on the recording `109C.TA_20070808104627_EV`, and one noise window.
    check_prompt_snapshots(
        {
            2: "A 6 s window of a noise recording, `109C.TA_201603041044_NO`. No wave arrives, so the reply is empty.",
            509025: "Earthquake or noise, asked on the seconds 3 to 57 of the recording.",
            509028: "A 5 s window that holds both arrivals: P at 5.00 s and S at 7.67 s of the recording.",
            509029: (
                "The P arrival in a 14 s window that starts at 2.77 s. The reply counts from the start of the recording,"
                " as the prompt asks."
            ),
            509031: "Both arrivals, asked for on the whole recording.",
            509032: "The magnitude, 0.87 on the scale `ml`, which the prompt gives.",
            509033: "The distance, 18.03 km.",
            509034: "The depth, 12.73 km. The prompt gives the distance.",
        }
    )
