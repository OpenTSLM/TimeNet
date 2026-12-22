def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            # CGMacros
            15: "Check the glucose classification options and the parent signal window.",
            395: "An hour of glucose history is followed by thirty held-out readings in the reply.",
            # Coswara
            684: "Check the audio type choices and the selected mono recording.",
            # COUGHVID
            934: "Check the cough waveform, binary options and detection label.",
            # HARESPOD
            1299: "The altitude ranking follows three oxygen saturation windows.",
            # VCTK
            1406: "Check the resampled microphone signal and the requested speech direction.",
            # The other task types of the benchmark
            70: "The two glucose percentages are given in the requested order below and above range.",
            261: "The meal location is given in seconds from the start of the glucose window.",
            309: "The forecast follows the reference days and the visible hour before the meal.",
            549: "The masked input and the held-out glucose readings appear in separate sections.",
            790: "Cough audio and selected symptoms are supplied together.",
            1349: "The candidate signals are visible. Their matches are given only in the reply.",
        }
    )
