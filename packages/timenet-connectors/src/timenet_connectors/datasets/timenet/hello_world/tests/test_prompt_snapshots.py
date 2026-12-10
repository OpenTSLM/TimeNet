"""Check the prompt fixture and the prompt snapshots of hello-world."""

from pathlib import Path

from syrupy.assertion import SnapshotAssertion

from timenet_connectors.prompt_snapshots import assert_connector_prompt_snapshots


def test_prompt_snapshots(snapshot: SnapshotAssertion, prompt_fixture_registry: Path | None):
    assert_connector_prompt_snapshots(
        Path(__file__).parents[1],
        # A classification task of a whole Record, an answer task with a rationale, and a task that sees a window.
        [1, 2, 5],
        snapshot,
        refresh_from=prompt_fixture_registry,
    )
