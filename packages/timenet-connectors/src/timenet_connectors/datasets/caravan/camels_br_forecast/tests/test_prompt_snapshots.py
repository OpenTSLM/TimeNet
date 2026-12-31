"""Prompt snapshots of the CAMELS-BR forecasting tasks."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            61823: "A complete history of 512 days.",
            255777: "Missing days in the history of a gauge.",
        }
    )
