"""Prompt snapshots of the CAMELS-AUS forecasting tasks."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            199027: "Missing days in the history of a gauge.",
            298426: "A complete history of 512 days.",
        }
    )
