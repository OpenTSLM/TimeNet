"""Check the prompt fixture and the prompt snapshots of TSAQA. See "Prompt snapshots" in docs/connectors.md."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            168118: "Classification, test row 117: the x position of a hand during a gesture, 150 values.",
            168186: (
                "Classification, test row 185: a gesture of the other class from the same source, so the pair covers "
                "both classes."
            ),
            174001: "Anomaly detection, test row 6000: an ECG, 170 values.",
            174002: (
                "Anomaly detection, test row 6001: room occupancy data, 33 values that barely change. With row 6000, "
                "the family covers a medical and an environmental source."
            ),
            181022: "Characterization, test row 13021: hourly Uber pickups in one zone, 209 values that are all 0.",
            184836: (
                "Characterization, test row 16835: daily sales of one Walmart product, 68 values that are all 0. Both"
                " characterization rows have a constant source series."
            ),
            193244: (
                "Comparison, test row 25243: two series of daily Wikipedia page views, 70 values each, from one domain."
            ),
            194779: (
                "Comparison, test row 26778: daily precipitation and daily Wikipedia page views, 142 values each, "
                "from two domains."
            ),
            199823: (
                "Data transformation, test row 31822: hourly Uber pickups, 33 values that are all 0. The raw series "
                "that the dataset keeps only for provenance is not an input."
            ),
            200887: (
                "Data transformation, test row 32886: hourly electricity load, 33 values from about 2,500 to 6,100 kW."
            ),
            186001: (
                "Temporal relationship, test row 18000: four patches of daily Walmart sales, 9 values each. Two "
                "patches are all 0, so the order of those two is ambiguous in the source."
            ),
            186006: (
                "Temporal relationship, test row 18005: 36 days of pasta sales and four candidates of 9 values from "
                "other sources. The dataset gives four descriptions for five series without saying which goes with "
                "which, so they stay on the Record."
            ),
        }
    )
