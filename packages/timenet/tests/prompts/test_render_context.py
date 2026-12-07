import dataclasses

import numpy as np
import pytest

from timenet.errors import TimeFValidationError
from timenet.prompts import RenderContext


def _draw(ctx: RenderContext, stream: str) -> float:
    return ctx.rng(stream).random()


def test_the_same_seed_task_and_stream_give_the_same_draws():
    one = RenderContext._for_task(7, "12").rng("options")
    two = RenderContext._for_task(7, "12").rng("options")

    assert [one.random() for _ in range(3)] == [two.random() for _ in range(3)]


def test_a_draw_is_pinned():
    # Guards the key format, and that a draw depends neither on PYTHONHASHSEED nor on the Python version.
    # ruff: ignore[float-equality-comparison] - the exact value is the point
    assert _draw(RenderContext._for_task(7, "12"), "options") == 0.004587704105601165


def test_streams_seeds_and_tasks_draw_independently():
    base = RenderContext._for_task(7, "12")
    draws = {
        _draw(base, "a"),
        _draw(base, "b"),
        _draw(RenderContext._for_task(8, "12"), "a"),
        _draw(RenderContext._for_task(7, "13"), "a"),
    }

    assert len(draws) == 4


def test_keys_are_not_ambiguous():
    assert _draw(RenderContext._for_task("1:2", "12"), "x") != _draw(RenderContext._for_task("1", "12"), "2:x")


@pytest.mark.parametrize(
    "ctx",
    [RenderContext(random_seed=3), dataclasses.replace(RenderContext._for_task(3, "12"))],
    ids=["built", "replaced"],
)
def test_rng_without_a_task_id_fails(ctx: RenderContext):
    with pytest.raises(TimeFValidationError, match="no task ID"):
        ctx.rng("options")


@pytest.mark.parametrize(
    "seed", [None, np.int64(3), 1.5, b"x", (1, 2)], ids=["none", "int64", "float", "bytes", "tuple"]
)
def test_a_seed_of_another_type_fails(seed):
    with pytest.raises(TimeFValidationError, match=type(seed).__name__):
        RenderContext(random_seed=seed)


def test_the_task_id_is_private():
    assert repr(RenderContext._for_task(7, "12")) == "RenderContext(random_seed=7)"
    assert RenderContext(random_seed=7)._task_id is None
    with pytest.raises(TypeError):
        RenderContext(random_seed=7, _task_id="12")  # ty: ignore[unknown-argument]
