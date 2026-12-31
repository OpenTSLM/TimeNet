def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            216: "A history without missing hours.",
            433: "A history with days on which the source gives no real count.",
        }
    )
