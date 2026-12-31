"""Prompt snapshots of the CAMELS-CL forecasting tasks."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            35222: "Missing days in the history of a gauge.",
            199481: "A complete history of 512 days.",
        }
    )
