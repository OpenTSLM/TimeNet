"""Snapshots of the prompts of representative forecasting tasks."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            47524: "The next 16 half-hours of demand in South Australia.",
            54304: "The last week of demand in South Australia, the horizon of the Monash archive.",
            57567: "Demand in Tasmania, with a history that has missing values in place of faulty ones.",
        }
    )
