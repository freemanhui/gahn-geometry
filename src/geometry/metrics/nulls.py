"""Identifiability-aware nulls for subspace comparisons.

Carried from freemanhui/gahn (src/gahn/metrics/connectivity.py, commit lineage
through 2026-08-21) where these corrections were developed the hard way: raw
subspace overlap confounds alignment with identifiability, and the uncorrected
version inflated that project's headline effect roughly twofold.

The core facts this module encodes:

1. When a spectrum is near-flat, the "top-k subspace" is not identifiable --
   any orthonormal set spanning roughly equal-variance directions is as good as
   any other -- so a measured overlap reflects the arbitrariness of the
   decomposition, not alignment. Neural population covariance follows a power
   law (alpha ~ 1), which sits at or past this limit for k beyond ~2-3
   (measured on monkey DMFC: sigma_k/sigma_k+1 = 1.04 at k=5, 1.02 at k=10).

2. The honest baseline is therefore empirical, not analytic: compare against
   randomly oriented subspaces of the same dimension. If the reference subspace
   is arbitrary, observed and null match and the excess is zero; if it is
   meaningful, the excess measures genuine alignment.
"""

from __future__ import annotations

import numpy as np

IDENTIFIABILITY_GAP = 1.05  # sigma_k/sigma_{k+1} below this: top-k arbitrary


def spectral_gap(x: np.ndarray, k: int) -> float:
    """sigma_k / sigma_{k+1} of a data matrix (rows = variables).

    Near 1 means dimensions k and k+1 are statistically interchangeable, so the
    top-k subspace is not identifiable and top-k comparisons at this k are
    comparing arbitrary bases.
    """
    s = np.linalg.svd(np.asarray(x, dtype=np.float64), compute_uv=False)
    s = s[s > 1e-12]
    if len(s) <= k:
        return float("inf")
    return float(s[k - 1] / s[k])


def gap_size_null(
    x: np.ndarray, n_sub: int, k: int, *, n_draws: int = 50, seed: int = 0
) -> dict[str, float]:
    """Finite-size null for the identifiability flag.

    Distribution of spectral_gap(k) over random n_sub-row subsets of a larger
    population x. Below n ~ 100 the bare IDENTIFIABILITY_GAP threshold fires
    on smooth spectra (20-64% of 43-66-unit draws from non-identifiable
    Stringer V1 populations cross it; RESULTS.md section 4), so a small
    population's gap is evidence of structure only if it beats size-matched
    draws from a comparable smooth-spectrum population: compare the observed
    gap to `q95`, not to the constant.
    """
    rng = np.random.default_rng(seed)
    gaps = []
    for _ in range(n_draws):
        idx = rng.choice(x.shape[0], size=n_sub, replace=False)
        gaps.append(spectral_gap(x[idx], k))
    g = np.asarray(gaps)
    return {
        "median": float(np.median(g)),
        "q95": float(np.quantile(g, 0.95)),
        "frac_flagged": float((g >= IDENTIFIABILITY_GAP).mean()),
    }


def covariance_weighted_frames(
    x: np.ndarray, k: int, *, n_draws: int = 50, seed: int = 0
) -> list[np.ndarray]:
    """Random k-frames with orientations weighted by x's covariance.

    The Elsayed et al. 2016 flavor of subspace null: sample basis vectors
    as C^(1/2) g (g standard normal) and orthonormalize, so the null
    subspaces live where the reference data actually has variance. A
    uniform rotation null is the definitional chance level ("how much
    would ANY k-dim subspace capture"); this one asks the stricter
    question "how much would a k-dim subspace drawn from the reference's
    own variance profile capture". For isotropic x the two coincide.
    """
    xc = np.asarray(x, dtype=np.float64)
    xc = xc - xc.mean(axis=1, keepdims=True)
    u, s, _ = np.linalg.svd(xc, full_matrices=False)
    root = u * s  # C^(1/2) up to scale; scale cancels in QR
    rng = np.random.default_rng(seed)
    frames = []
    for _ in range(n_draws):
        q, _ = np.linalg.qr(root @ rng.standard_normal((root.shape[1], k)))
        frames.append(q)
    return frames


def top_subspace(x: np.ndarray, k: int) -> np.ndarray:
    """Top-k left singular subspace of a (variables x samples) matrix."""
    u, _, _ = np.linalg.svd(np.asarray(x, dtype=np.float64), full_matrices=False)
    return u[:, :k]


def subspace_overlap(u: np.ndarray, v: np.ndarray) -> float:
    """Mean squared canonical correlation between two orthonormal bases."""
    c = np.linalg.svd(u.T @ v, compute_uv=False)
    return float((c**2).mean())


def rotation_null(
    v: np.ndarray, n: int, k: int, *, n_draws: int = 50, seed: int = 0
) -> float:
    """Expected overlap between `v` and a randomly oriented k-dim subspace."""
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(n_draws):
        q, _ = np.linalg.qr(rng.standard_normal((n, k)))
        vals.append(subspace_overlap(q, v))
    return float(np.mean(vals))


def corrected_overlap(
    reference: np.ndarray, probe: np.ndarray, k: int, *, seed: int = 0
) -> dict[str, float]:
    """Overlap of probe's top-k subspace with reference's, against its null.

    Returns the raw overlap, the rotation null, their difference (`excess` --
    the defensible quantity), and the reference's spectral gap at k so
    non-identifiable comparisons are flagged rather than silently reported.
    """
    n = reference.shape[0]
    u = top_subspace(reference, k)
    v = top_subspace(probe, k)
    obs = subspace_overlap(u, v)
    null = rotation_null(v, n, k, seed=seed)
    gap = spectral_gap(reference, k)
    return {
        "overlap": obs,
        "rotation_null": null,
        "excess": obs - null,
        "reference_gap": gap,
        "identifiable": gap >= IDENTIFIABILITY_GAP,
        "k": float(k),
    }
