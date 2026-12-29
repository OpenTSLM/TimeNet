def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            100956: "A typical forecast, with one missing reading in the history.",
            110216: "A turbine at low power that stops at the end of the forecast window.",
            69296: "The 48-hour horizon of the competition, at the end of the series.",
        }
    )
