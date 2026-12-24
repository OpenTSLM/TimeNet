def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            28001: "The univariate synthetic target uses a step axis with 128 samples.",
            60006: "The second synthetic channel reverses the first in time.",
            75528: "A single forecast describes six hours of corrected Jena weather data across 21 channels.",
            77872: "A walking description is paired with all 72 motion coordinates at 60 Hz.",
            92521: "The HUFL electricity window starts at zero and contains 120 samples at 15-minute intervals.",
            103302: "The overall Istanbul traffic index covers a full day at 10-minute intervals.",
        }
    )
