"""Check the prompt fixture and the prompt snapshots of CHB-MIT. See "Prompt snapshots" in docs/connectors.md."""


def test_prompt_snapshots(check_prompt_snapshots):
    check_prompt_snapshots(
        {
            101917: (
                "The 2 s window of `chb02_16`, the shortest file with a seizure, from 128 s to 130 s. The seizure runs"
                " from 130 s to 212 s, so the window touches it without overlapping it and is `no seizure`."
            ),
            6138: (
                "The 2 s window of `chb01_04` from 1466 s to 1468 s. The seizure starts at 1467 s, so the window"
                " overlaps it by 1 s and is `seizure`."
            ),
        }
    )
