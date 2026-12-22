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
        }
    )
