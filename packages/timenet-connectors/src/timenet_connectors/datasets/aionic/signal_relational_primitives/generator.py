"""Deterministic synthetic generator for signal physics and multi-series relational primitives.

Generates three complementary families of composite multi-channel time-series tasks with
minimal counterfactual pairs kept inside the same source group:

1. ``relational``: pairwise correlation / anti-correlation and lead-lag propagation.
2. ``signal_physics``: white vs. colored AR(1) noise, SNR ranking, and stationarity /
   variance-regime identification.
3. ``anomaly_localization``: point spikes, sustained level shifts, and multi-channel
   anomaly onset ordering.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

import numpy as np

from timenet.errors import TimeFValidationError
from timenet.types import Split


class PrimitiveFamily(StrEnum):
    """Top-level temporal primitive family."""

    RELATIONAL = "relational"
    SIGNAL_PHYSICS = "signal_physics"
    ANOMALY_LOCALIZATION = "anomaly_localization"


class CounterfactualRole(StrEnum):
    """Whether an example is the base realization or its minimal counterfactual."""

    BASE = "base"
    COUNTERFACTUAL = "counterfactual"


@dataclass(frozen=True)
class PrimitiveSpec:
    """Lightweight, deterministic specification for one synthetic multi-channel example."""

    source_group: int
    family: PrimitiveFamily
    task_kind: str
    role: CounterfactualRole
    split: Split
    seed: int
    n_channels: int
    length: int
    prompt: str
    target: str
    rationale: str


_LENGTH_CHOICES: tuple[int, ...] = (96, 160, 256, 384, 512)
_SCALE_EXPONENTS: tuple[float, ...] = (-2.0, -1.0, 0.0, 1.0, 2.0, 3.0)
_SPLIT_MODULUS = 10
_TRAIN_BUCKET_LIMIT = 8
_VAL_BUCKET = 8
_STD_EPS = 1e-6
_EARLY_THIRD = 1.0 / 3.0
_MIDDLE_THIRD = 2.0 / 3.0
_SEED_STRIDE = 97


def _split_for_group(group_index: int) -> Split:
    """Assign a deterministic 80 / 10 / 10 split per source group."""
    bucket = group_index % _SPLIT_MODULUS
    if bucket < _TRAIN_BUCKET_LIMIT:
        return Split.TRAIN
    if bucket == _VAL_BUCKET:
        return Split.VALIDATION
    return Split.TEST


def _base_composite_wave(rng: np.random.Generator, length: int) -> np.ndarray:
    """Synthesize a smooth multi-harmonic wave with a mild random walk component."""
    t = np.linspace(0.0, 1.0, length, dtype=np.float64)
    freq_a = rng.uniform(1.5, 4.5)
    freq_b = rng.uniform(5.0, 11.0)
    phase_a = rng.uniform(0.0, 2.0 * np.pi)
    phase_b = rng.uniform(0.0, 2.0 * np.pi)
    wave = (
        np.sin(2.0 * np.pi * freq_a * t + phase_a)
        + 0.45 * np.cos(2.0 * np.pi * freq_b * t + phase_b)
        + 0.15 * np.cumsum(rng.normal(0.0, 0.08, size=length))
    )
    std = float(np.std(wave))
    if std > _STD_EPS:
        wave = (wave - float(np.mean(wave))) / std
    return wave


def _ar1_noise(rng: np.random.Generator, length: int, phi: float) -> np.ndarray:
    """Generate unit-variance AR(1) colored noise with autocorrelation ``phi``."""
    eps = rng.normal(0.0, 1.0, size=length)
    out = np.empty(length, dtype=np.float64)
    out[0] = eps[0]
    scale = float(np.sqrt(max(1.0 - phi * phi, 1e-4)))
    for idx in range(1, length):
        out[idx] = phi * out[idx - 1] + scale * eps[idx]
    std = float(np.std(out))
    return (out - float(np.mean(out))) / (std if std > _STD_EPS else 1.0)


def _segment_label(position_fraction: float) -> str:
    """Map a normalized position in ``[0, 1]`` to an interpretable window segment."""
    if position_fraction < _EARLY_THIRD:
        return "early third"
    if position_fraction < _MIDDLE_THIRD:
        return "middle third"
    return "late third"


def _apply_random_scale(rng: np.random.Generator, channels: np.ndarray) -> np.ndarray:
    """Apply a realistic physical-scale multiplier and offset across channels."""
    exponent = float(_SCALE_EXPONENTS[int(rng.integers(0, len(_SCALE_EXPONENTS)))])
    gain = 10.0**exponent
    offset = rng.uniform(-2.0, 2.0) * gain
    return (channels * gain + offset).astype(np.float32)


def _generate_relational_arrays(spec: PrimitiveSpec) -> np.ndarray:
    """Materialize float32 ``(n_channels, length)`` arrays for a relational task."""
    rng = np.random.default_rng(spec.seed)
    length = spec.length
    n_ch = spec.n_channels
    channels = np.empty((n_ch, length), dtype=np.float64)

    for idx in range(n_ch):
        channels[idx] = _base_composite_wave(rng, length) + rng.normal(0.0, 0.25, size=length)

    if spec.task_kind == "lead_lag":
        driver = int(rng.integers(0, n_ch))
        follower = (driver + int(rng.integers(1, n_ch))) % n_ch
        lag = int(rng.integers(max(4, length // 24), max(8, length // 10)))
        if spec.role is CounterfactualRole.COUNTERFACTUAL:
            driver, follower = follower, driver
        source_wave = _base_composite_wave(rng, length + lag)
        channels[driver] = source_wave[lag:] + rng.normal(0.0, 0.12, size=length)
        channels[follower] = 0.9 * source_wave[:length] + rng.normal(0.0, 0.14, size=length)
    elif spec.task_kind == "correlation_pair":
        ch_a = int(rng.integers(0, n_ch))
        ch_b = (ch_a + int(rng.integers(1, n_ch))) % n_ch
        shared = _base_composite_wave(rng, length)
        sign = 1.0 if spec.role is CounterfactualRole.BASE else -1.0
        channels[ch_a] = shared + rng.normal(0.0, 0.14, size=length)
        channels[ch_b] = sign * shared + rng.normal(0.0, 0.14, size=length)
    else:
        raise TimeFValidationError(f"Unsupported relational task_kind: {spec.task_kind}")

    return _apply_random_scale(rng, channels)


def _generate_signal_physics_arrays(spec: PrimitiveSpec) -> np.ndarray:
    """Materialize float32 ``(n_channels, length)`` arrays for signal-physics tasks."""
    rng = np.random.default_rng(spec.seed)
    length = spec.length
    n_ch = spec.n_channels
    t = np.linspace(0.0, 1.0, length, dtype=np.float64)
    channels = np.empty((n_ch, length), dtype=np.float64)

    if spec.task_kind == "snr_comparison":
        target_ch = int(rng.integers(0, n_ch))
        alt_ch = (target_ch + 1) % n_ch
        noisy_ch = target_ch if spec.role is CounterfactualRole.BASE else alt_ch
        for idx in range(n_ch):
            clean = np.sin(2.0 * np.pi * rng.uniform(2.0, 5.0) * t + rng.uniform(0.0, 2.0 * np.pi))
            noise_std = 1.45 if idx == noisy_ch else rng.uniform(0.08, 0.22)
            channels[idx] = clean + rng.normal(0.0, noise_std, size=length)
    elif spec.task_kind == "stationarity_regime":
        for idx in range(n_ch):
            wave = np.sin(2.0 * np.pi * rng.uniform(2.5, 6.0) * t + rng.uniform(0.0, 2.0 * np.pi))
            if idx == 0:
                if spec.role is CounterfactualRole.BASE:
                    split_pt = length // 2
                    noise = np.concatenate(
                        [
                            rng.normal(0.0, 0.12, size=split_pt),
                            rng.normal(0.0, 1.35, size=length - split_pt),
                        ]
                    )
                    channels[idx] = wave + noise
                else:
                    slope = float(rng.choice([-1.0, 1.0])) * rng.uniform(4.0, 6.5)
                    channels[idx] = wave + slope * t + rng.normal(0.0, 0.15, size=length)
            else:
                channels[idx] = wave + _ar1_noise(rng, length, phi=0.2) * 0.2
    else:
        raise TimeFValidationError(f"Unsupported signal_physics task_kind: {spec.task_kind}")

    return _apply_random_scale(rng, channels)


def _generate_anomaly_arrays(spec: PrimitiveSpec) -> np.ndarray:
    """Materialize float32 ``(n_channels, length)`` arrays for anomaly-localization tasks."""
    rng = np.random.default_rng(spec.seed)
    length = spec.length
    n_ch = spec.n_channels
    channels = np.empty((n_ch, length), dtype=np.float64)

    for idx in range(n_ch):
        channels[idx] = _base_composite_wave(rng, length) + rng.normal(0.0, 0.15, size=length)

    if spec.task_kind == "anomaly_type_and_segment":
        target_ch = int(rng.integers(0, n_ch))
        center_frac = float(rng.uniform(0.15, 0.85))
        center = int(center_frac * length)
        if spec.role is CounterfactualRole.BASE:
            shift = float(rng.choice([-1.0, 1.0])) * rng.uniform(3.2, 4.8)
            channels[target_ch, center:] += shift
        else:
            spike = float(rng.choice([-1.0, 1.0])) * rng.uniform(5.5, 7.5)
            span = max(2, length // 64)
            end = min(length, center + span)
            channels[target_ch, center:end] += spike
    elif spec.task_kind == "onset_ordering":
        ch_first = int(rng.integers(0, n_ch))
        ch_second = (ch_first + int(rng.integers(1, n_ch))) % n_ch
        if spec.role is CounterfactualRole.COUNTERFACTUAL:
            ch_first, ch_second = ch_second, ch_first
        onset_a = int(rng.uniform(0.22, 0.40) * length)
        onset_b = int(rng.uniform(0.58, 0.78) * length)
        channels[ch_first, onset_a:] += 3.8
        channels[ch_second, onset_b:] += 3.8
    else:
        raise TimeFValidationError(f"Unsupported anomaly_localization task_kind: {spec.task_kind}")

    return _apply_random_scale(rng, channels)


def materialize_channels(spec: PrimitiveSpec) -> np.ndarray:
    """Regenerate the deterministic float32 ``(n_channels, length)`` matrix for ``spec``.

    Args:
        spec: The primitive specification returned during planning.

    Returns:
        A float32 array with shape ``(spec.n_channels, spec.length)``.

    Raises:
        TimeFValidationError: If ``spec.family`` or ``spec.task_kind`` is unsupported.
    """
    if spec.family is PrimitiveFamily.RELATIONAL:
        return _generate_relational_arrays(spec)
    if spec.family is PrimitiveFamily.SIGNAL_PHYSICS:
        return _generate_signal_physics_arrays(spec)
    if spec.family is PrimitiveFamily.ANOMALY_LOCALIZATION:
        return _generate_anomaly_arrays(spec)
    raise TimeFValidationError(f"Unknown primitive family: {spec.family}")


@dataclass(frozen=True)
class _GroupContext:
    """Shared deterministic parameters for one counterfactual source group."""

    group_id: int
    local_idx: int
    split: Split
    seed: int
    length: int
    n_channels: int


def _plan_relational_pair(ctx: _GroupContext) -> list[PrimitiveSpec]:
    """Plan one base/counterfactual pair for the relational family."""
    task_kind = "lead_lag" if ctx.local_idx % 2 == 0 else "correlation_pair"
    pair: list[PrimitiveSpec] = []
    for role in (CounterfactualRole.BASE, CounterfactualRole.COUNTERFACTUAL):
        pair_rng = np.random.default_rng(ctx.seed)
        for _ in range(ctx.n_channels):
            _base_composite_wave(pair_rng, ctx.length)
            pair_rng.normal(0.0, 0.25, size=ctx.length)
        if task_kind == "lead_lag":
            driver = int(pair_rng.integers(0, ctx.n_channels))
            follower = (driver + int(pair_rng.integers(1, ctx.n_channels))) % ctx.n_channels
            lag = int(pair_rng.integers(max(4, ctx.length // 24), max(8, ctx.length // 10)))
            if role is CounterfactualRole.COUNTERFACTUAL:
                driver, follower = follower, driver
            prompt = (
                f"Channels ch_{driver} and ch_{follower} share a time-shifted waveform. Which channel leads the other?"
            )
            target = f"ch_{driver} leads ch_{follower}."
            rationale = f"Matching turning points appear in ch_{driver} roughly {lag} steps before ch_{follower}."
        else:
            ch_a = int(pair_rng.integers(0, ctx.n_channels))
            ch_b = (ch_a + int(pair_rng.integers(1, ctx.n_channels))) % ctx.n_channels
            is_pos = role is CounterfactualRole.BASE
            relation = "positively correlated" if is_pos else "negatively correlated (anti-correlated)"
            prompt = (
                f"Compare ch_{ch_a} and ch_{ch_b}. Are they positively correlated, negatively correlated, or unrelated?"
            )
            target = f"ch_{ch_a} and ch_{ch_b} are {relation}."
            phase_desc = "in phase with" if is_pos else "opposite to"
            rationale = f"Across the {ctx.length}-step window, ch_{ch_b} moves {phase_desc} ch_{ch_a}."
        pair.append(
            PrimitiveSpec(
                source_group=ctx.group_id,
                family=PrimitiveFamily.RELATIONAL,
                task_kind=task_kind,
                role=role,
                split=ctx.split,
                seed=ctx.seed,
                n_channels=ctx.n_channels,
                length=ctx.length,
                prompt=prompt,
                target=target,
                rationale=rationale,
            )
        )
    return pair


def _plan_signal_physics_pair(ctx: _GroupContext) -> list[PrimitiveSpec]:
    """Plan one base/counterfactual pair for the signal-physics family."""
    task_kind = "snr_comparison" if ctx.local_idx % 2 == 0 else "stationarity_regime"
    pair: list[PrimitiveSpec] = []
    for role in (CounterfactualRole.BASE, CounterfactualRole.COUNTERFACTUAL):
        pair_rng = np.random.default_rng(ctx.seed)
        if task_kind == "snr_comparison":
            target_ch = int(pair_rng.integers(0, ctx.n_channels))
            alt_ch = (target_ch + 1) % ctx.n_channels
            noisy_ch = target_ch if role is CounterfactualRole.BASE else alt_ch
            prompt = (
                "Which channel has the lowest signal-to-noise ratio (highest noise "
                "relative to its underlying oscillation)?"
            )
            target = f"ch_{noisy_ch}."
            rationale = (
                f"ch_{noisy_ch} exhibits much larger high-frequency fluctuations around "
                "its oscillation than the remaining channels."
            )
        else:
            if role is CounterfactualRole.BASE:
                regime = "variance-nonstationary"
                rationale = "Its noise spread increases sharply in the second half while its mean stays flat."
            else:
                regime = "trend-nonstationary"
                rationale = "Its mean drifts steadily across the window while its noise spread stays constant."
            prompt = (
                "Inspect ch_0. Is it variance-nonstationary (changing spread with flat mean) "
                "or trend-nonstationary (steady mean drift with constant spread)?"
            )
            target = f"ch_0 is {regime}."
        pair.append(
            PrimitiveSpec(
                source_group=ctx.group_id,
                family=PrimitiveFamily.SIGNAL_PHYSICS,
                task_kind=task_kind,
                role=role,
                split=ctx.split,
                seed=ctx.seed,
                n_channels=ctx.n_channels,
                length=ctx.length,
                prompt=prompt,
                target=target,
                rationale=rationale,
            )
        )
    return pair


def _plan_anomaly_pair(ctx: _GroupContext) -> list[PrimitiveSpec]:
    """Plan one base/counterfactual pair for the anomaly-localization family."""
    task_kind = "anomaly_type_and_segment" if ctx.local_idx % 2 == 0 else "onset_ordering"
    pair: list[PrimitiveSpec] = []
    for role in (CounterfactualRole.BASE, CounterfactualRole.COUNTERFACTUAL):
        pair_rng = np.random.default_rng(ctx.seed)
        for _ in range(ctx.n_channels):
            _base_composite_wave(pair_rng, ctx.length)
            pair_rng.normal(0.0, 0.15, size=ctx.length)
        if task_kind == "anomaly_type_and_segment":
            target_ch = int(pair_rng.integers(0, ctx.n_channels))
            segment = _segment_label(float(pair_rng.uniform(0.15, 0.85)))
            is_shift = role is CounterfactualRole.BASE
            anomaly_kind = "sustained level shift" if is_shift else "transient point spike"
            behavior = "persists through the remainder of the series" if is_shift else "immediately returns to baseline"
            prompt = (
                f"Examine ch_{target_ch}. Identify whether it contains a sustained "
                "level shift or a transient point spike, and state which third of the window it starts in."
            )
            target = f"ch_{target_ch} has a {anomaly_kind} starting in the {segment}."
            rationale = f"An abrupt departure begins in the {segment} of ch_{target_ch} and {behavior}."
        else:
            ch_first = int(pair_rng.integers(0, ctx.n_channels))
            ch_second = (ch_first + int(pair_rng.integers(1, ctx.n_channels))) % ctx.n_channels
            if role is CounterfactualRole.COUNTERFACTUAL:
                ch_first, ch_second = ch_second, ch_first
            prompt = (
                f"Both ch_{ch_first} and ch_{ch_second} experience an upward level shift. Which channel shifts first?"
            )
            target = f"ch_{ch_first} shifts before ch_{ch_second}."
            rationale = (
                f"The sustained upward step appears in ch_{ch_first} in the earlier "
                f"half of the window, followed later by ch_{ch_second}."
            )
        pair.append(
            PrimitiveSpec(
                source_group=ctx.group_id,
                family=PrimitiveFamily.ANOMALY_LOCALIZATION,
                task_kind=task_kind,
                role=role,
                split=ctx.split,
                seed=ctx.seed,
                n_channels=ctx.n_channels,
                length=ctx.length,
                prompt=prompt,
                target=target,
                rationale=rationale,
            )
        )
    return pair


def build_primitive_specs(
    *,
    groups_per_family: int = 200,
    base_seed: int = 20261201,
) -> list[PrimitiveSpec]:
    """Plan deterministic counterfactual-paired specs across all three primitive families.

    Each source group emits two records (``base`` and ``counterfactual``) assigned to the
    exact same split so counterfactual pairs never leak across train/validation/test.

    Args:
        groups_per_family: Number of counterfactual source groups per family.
        base_seed: Master deterministic seed.

    Returns:
        Ordered list of :class:`PrimitiveSpec` entries (``6 * groups_per_family`` items).

    Raises:
        TimeFValidationError: If ``groups_per_family`` is less than 1.
    """
    if groups_per_family < 1:
        raise TimeFValidationError("groups_per_family must be at least 1")

    specs: list[PrimitiveSpec] = []
    group_id = 0

    for family in (
        PrimitiveFamily.RELATIONAL,
        PrimitiveFamily.SIGNAL_PHYSICS,
        PrimitiveFamily.ANOMALY_LOCALIZATION,
    ):
        for local_idx in range(groups_per_family):
            split = _split_for_group(group_id)
            seed = base_seed + group_id * _SEED_STRIDE
            plan_rng = np.random.default_rng(seed)
            length = _LENGTH_CHOICES[int(plan_rng.integers(0, len(_LENGTH_CHOICES)))]
            max_ch = 6 if family is PrimitiveFamily.SIGNAL_PHYSICS else 7
            n_channels = int(plan_rng.integers(3, max_ch))
            ctx = _GroupContext(
                group_id=group_id,
                local_idx=local_idx,
                split=split,
                seed=seed,
                length=length,
                n_channels=n_channels,
            )

            if family is PrimitiveFamily.RELATIONAL:
                specs.extend(_plan_relational_pair(ctx))
            elif family is PrimitiveFamily.SIGNAL_PHYSICS:
                specs.extend(_plan_signal_physics_pair(ctx))
            else:
                specs.extend(_plan_anomaly_pair(ctx))
            group_id += 1

    return specs
