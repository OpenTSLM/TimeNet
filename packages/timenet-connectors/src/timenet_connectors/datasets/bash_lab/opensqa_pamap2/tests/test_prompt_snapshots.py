def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            16: (
                "PAMAP2 v2 row 4. The prompt calls the third column gyroscope Z. "
                "The inherited signal identifies the physical channel as magnetometer X."
            ),
        }
    )
