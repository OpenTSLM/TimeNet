"""Prompt snapshots of the Oikolab weather forecasting tasks."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            2654: "A rolling task on the air temperature: the next 16 hours.",
            17750: "A rolling task on the pressure, whose history has a gap where the source values overflowed.",
            23375: "The horizon of the Monash archive: the last 48 stored hours of the pressure.",
            31520: "A rolling task on the solar radiation, which is 0 at night.",
        }
    )
