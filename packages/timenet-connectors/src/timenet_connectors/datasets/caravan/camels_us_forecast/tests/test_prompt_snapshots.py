"""Prompt snapshots of the CAMELS-US forecasting tasks."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            70445: "A complete history of 512 days.",
            442721: "A short history near the start of the record of a mountain gauge.",
        }
    )
