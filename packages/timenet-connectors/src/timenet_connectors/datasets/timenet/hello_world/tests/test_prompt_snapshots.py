"""Check the prompt fixture and the prompt snapshots of hello-world."""


def test_prompt_snapshots(check_prompt_snapshots):
    # A classification task of a whole Record, an answer task with a rationale, and a task that sees a window.
    check_prompt_snapshots([1, 2, 5])
