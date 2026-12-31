"""Prompt snapshots of the CAMELS-GB forecasting tasks."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            11703: "Missing days in the history of a gauge.",
            298426: "A complete history of 512 days.",
        }
    )
