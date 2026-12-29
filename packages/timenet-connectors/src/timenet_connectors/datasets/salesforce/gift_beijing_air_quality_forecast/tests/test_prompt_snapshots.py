def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            186605: "A pollutant: the concentration of PM2.5 at the station Huairou.",
            247742: "A weather variable: the wind speed near the station Dongsi.",
        }
    )
