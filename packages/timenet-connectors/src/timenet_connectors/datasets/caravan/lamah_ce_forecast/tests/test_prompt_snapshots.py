"""Prompt snapshots of the LamaH-CE forecasting tasks."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            70445: "A complete history of 512 days.",
            298991: "Missing days in the history of a gauge.",
        }
    )
