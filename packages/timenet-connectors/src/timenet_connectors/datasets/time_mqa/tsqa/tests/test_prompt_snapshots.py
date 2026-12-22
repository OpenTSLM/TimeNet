def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            3777: "Anomaly detection with two labels and a single sensor.",
            70192: "Activity recognition from three accelerometer axes.",
            172580: "A free answer about a 24-step series.",
        }
    )
