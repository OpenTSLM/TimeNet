"""Prompt snapshots of the monthly tourism forecasting tasks."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            310: "The horizon of the competition: the last 24 months of a series.",
            2014: "A rolling task: the next 16 months of a series that is rounded to hundreds.",
            3023: "A rolling task with a short history of 21 months.",
        }
    )
