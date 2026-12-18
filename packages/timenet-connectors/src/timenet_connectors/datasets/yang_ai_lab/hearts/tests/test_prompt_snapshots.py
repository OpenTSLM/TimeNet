def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            70: "The two glucose percentages are given in the requested order below and above range.",
            261: "The meal location is given in seconds from the start of the glucose window.",
            309: "The forecast follows the reference days and the visible hour before the meal.",
            549: "The masked input and the held-out glucose readings appear in separate sections.",
            790: "Cough audio and selected symptoms are supplied together.",
            1299: "The altitude ranking follows three oxygen saturation windows.",
            1349: "The candidate signals are visible. Their matches are given only in the reply.",
        }
    )
