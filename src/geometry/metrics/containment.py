"""Containment: how much of one activity pattern lives inside another's subspace.

The RD3 instrument. The classical question -- "is evoked activity contained in
the space spanned by spontaneous activity?" (Luczak 2009; vs Stringer 2019's
orthogonality) -- is usually answered with variance-capture at a fixed k. Both
halves of that are fragile: variance capture has a nonzero floor for ANY
subspace, and a fixed k routinely exceeds the identifiability limit of neural
spectra. This measure ships with its own null and its own identifiability flag.
"""

from __future__ import annotations

import numpy as np

from .nulls import IDENTIFIABILITY_GAP, spectral_gap, top_subspace


def variance_captured(reference: np.ndarray, probe: np.ndarray, k: int) -> float:
    """Fraction of probe variance lying in reference's top-k subspace."""
    u = top_subspace(reference, k)
    p = np.asarray(probe, dtype=np.float64)
    p = p - p.mean(axis=1, keepdims=True)
    total = float((p**2).sum())
    if total == 0:
        return float("nan")
    proj = u.T @ p
    return float((proj**2).sum() / total)


def containment(
    reference: np.ndarray,
    probe: np.ndarray,
    k: int,
    *,
    n_draws: int = 50,
    seed: int = 0,
) -> dict[str, float]:
    """Containment of probe in reference's top-k subspace, against its null.

    The null draws randomly oriented k-dim subspaces and asks how much probe
    variance THEY capture. By symmetry its MEAN is exactly k/n for any probe,
    whatever the probe's dimensionality -- an early version of this docstring
    claimed otherwise and was corrected by its own test. What probe
    low-dimensionality changes is the null's SPREAD: a low-d probe concentrates
    variance in few directions, so single random subspaces catch wildly varying
    amounts. The Monte Carlo therefore earns its cost by estimating `null_std`,
    which turns an excess into a z-score; the mean could be had analytically.
    ``identifiable`` is a legacy alias of the heuristic ``gap_screen_passed``.
    Neither certifies recoverability; small populations require a size-matched
    null, as indicated by ``requires_size_matched_null``.
    """
    n = reference.shape[0]
    obs = variance_captured(reference, probe, k)

    rng = np.random.default_rng(seed)
    p = np.asarray(probe, dtype=np.float64)
    p = p - p.mean(axis=1, keepdims=True)
    total = float((p**2).sum())
    null_vals = []
    for _ in range(n_draws):
        q, _ = np.linalg.qr(rng.standard_normal((n, k)))
        null_vals.append(float(((q.T @ p) ** 2).sum() / total))
    null = float(np.mean(null_vals))
    null_std = float(np.std(null_vals))
    gap = spectral_gap(reference, k)

    return {
        "variance_captured": obs,
        "rotation_null": null,
        "null_std": null_std,
        "excess": obs - null,
        "z": (obs - null) / null_std if null_std > 0 else float("inf"),
        "reference_gap": gap,
        "identifiable": gap >= IDENTIFIABILITY_GAP,
        "gap_screen_passed": gap >= IDENTIFIABILITY_GAP,
        "requires_size_matched_null": n < 100,
        "k": float(k),
    }
