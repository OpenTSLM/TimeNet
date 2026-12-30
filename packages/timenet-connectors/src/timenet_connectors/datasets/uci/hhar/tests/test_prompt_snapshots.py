"""Check the prompt fixture and the prompt snapshots of HHAR. See "Prompt snapshots" in docs/connectors.md."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            8295: (
                "A phone at the waist in the test split while the person walks downstairs. The gyroscope of the "
                "Galaxy S3 has twice as many readings as its accelerometer."
            ),
            9391: "A watch in the test split while the person sits. The Galaxy Gear records only a few seconds at a time.",
            7800: "A Nexus 4 at the waist in the test split while the person walks upstairs.",
        }
    )
