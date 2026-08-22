"""Known-answer battery for the identifiability-aware measures.

Every test has an answer known independently of the code. The battery exists
because the parent project (gahn) shipped an uncorrected version of these
measures and had to revise its headline effect down twofold; nothing here
touches real data until these pass.
"""
import numpy as np
import pytest

from geometry.metrics.containment import containment, variance_captured
from geometry.metrics.nulls import (
    IDENTIFIABILITY_GAP,
    corrected_overlap,
    covariance_weighted_frames,
    gap_size_null,
    rotation_null,
    spectral_gap,
    subspace_overlap,
    top_subspace,
)

RNG = np.random.default_rng


def planted(n=100, k=3, n_samples=2000, strength=5.0, seed=0):
    """Data with a known dominant k-dim subspace. Returns (data, basis)."""
    rng = RNG(seed)
    basis, _ = np.linalg.qr(rng.standard_normal((n, k)))
    latent = rng.standard_normal((k, n_samples)) * strength
    noise = rng.standard_normal((n, n_samples))
    return basis @ latent + noise, basis


def isotropic(n=100, n_samples=2000, seed=0):
    """No preferred directions: every subspace is as good as any other."""
    return RNG(seed).standard_normal((n, n_samples))


# --- spectral gap -----------------------------------------------------------

def test_gap_flags_isotropic_as_unidentifiable():
    x = isotropic()
    assert spectral_gap(x, 5) < IDENTIFIABILITY_GAP
    assert spectral_gap(x, 10) < IDENTIFIABILITY_GAP


def test_gap_detects_planted_structure():
    x, _ = planted(k=3)
    assert spectral_gap(x, 3) > 1.5, "gap at the planted rank should be large"
    assert spectral_gap(x, 10) < IDENTIFIABILITY_GAP, "past the plant: flat"


def test_gap_matches_power_law_analytics():
    """For sigma_i ~ i^(-a/2), gap at k is ((k+1)/k)^(a/2) -- the calculation
    behind 'alpha ~ 1 is unidentifiable past k~3'."""
    n, a = 200, 1.0
    s = np.arange(1, n + 1, dtype=float) ** (-a / 2)
    rng = RNG(0)
    u, _ = np.linalg.qr(rng.standard_normal((n, n)))
    x = u @ np.diag(s) @ rng.standard_normal((n, 4000)) / np.sqrt(4000)
    for k in (5, 10):
        expected = ((k + 1) / k) ** (a / 2)
        assert spectral_gap(x, k) == pytest.approx(expected, rel=0.05)


def smooth_power_law(n=300, n_samples=2000, a=1.0, seed=0):
    """Smooth (non-identifiable) spectrum sigma_i ~ i^(-a/2): no true gap."""
    rng = RNG(seed)
    s = np.arange(1, n + 1, dtype=float) ** (-a / 2)
    u, _ = np.linalg.qr(rng.standard_normal((n, n)))
    return u @ np.diag(s) @ rng.standard_normal((n, n_samples)) / np.sqrt(n_samples)


def test_gap_size_null_shows_small_n_inflation():
    """Small subsets of a smooth-spectrum population inflate the gap: the bare
    threshold fires at a nonzero rate and the size-matched q95 exceeds it.
    Synthetic version of the RESULTS.md section-4 measurement. Note a=0.8,
    k=10: a pure a=1 power law has an ANALYTIC gap of 1.095 at k=5 -- above
    the flag -- so the flat-premise regime needs shallower slope or larger k
    (real spectra sit below the pure power-law gap; the analytic test above
    encodes that ratio)."""
    x = smooth_power_law(a=0.8)
    full = spectral_gap(x, 10)
    null = gap_size_null(x, 50, 10, n_draws=30)
    assert full < IDENTIFIABILITY_GAP, "premise: full population is flat at k=10"
    assert null["median"] > full, "small-n draws should inflate the gap"
    assert null["q95"] > IDENTIFIABILITY_GAP, (
        "the bare constant must be beatable by size alone"
    )


def test_gap_size_null_does_not_drown_planted_structure():
    """Genuine k=3 structure in a small subset still beats the size-matched
    null of a smooth population: the corrected flag keeps its power."""
    planted_x, _ = planted(n=300, k=3, n_samples=2000, seed=20)
    null = gap_size_null(smooth_power_law(seed=21), 50, 3, n_draws=30)
    rng = RNG(22)
    sub = planted_x[rng.choice(300, size=50, replace=False)]
    assert spectral_gap(sub, 3) > null["q95"] * 1.2


# --- overlap and its null ---------------------------------------------------

def test_rotation_null_matches_analytic_expectation():
    """For random k-dim subspaces in R^n, expected mean sq. canonical corr = k/n."""
    n, k = 80, 8
    rng = RNG(1)
    v, _ = np.linalg.qr(rng.standard_normal((n, k)))
    assert rotation_null(v, n, k, n_draws=200) == pytest.approx(k / n, rel=0.15)


def test_corrected_overlap_recovers_planted_alignment():
    """Two datasets sharing a planted subspace: excess must be large."""
    x, basis = planted(seed=0)
    y = basis @ (RNG(2).standard_normal((3, 2000)) * 5.0) + RNG(3).standard_normal((100, 2000))
    r = corrected_overlap(x, y, k=3)
    assert r["identifiable"]
    assert r["excess"] > 0.7


def test_corrected_overlap_is_zero_for_unrelated_flat_data():
    """The case that fooled the parent project: two isotropic datasets have NO
    alignment, and the excess must say so even though raw overlap is nonzero."""
    r = corrected_overlap(isotropic(seed=4), isotropic(seed=5), k=10)
    assert not r["identifiable"], "flat reference must be flagged"
    assert abs(r["excess"]) < 0.05, f"excess should vanish, got {r['excess']:.3f}"
    assert r["overlap"] > 0.05, "raw overlap is nonzero -- which is the trap"


def test_covariance_weighted_null_reduces_to_uniform_for_isotropic():
    """For an isotropic reference the covariance weighting is inert: the
    weighted null's mean captured variance equals the uniform k/n."""
    x = isotropic(n=80, n_samples=4000, seed=30)
    probe = isotropic(n=80, n_samples=1000, seed=31)
    p = probe - probe.mean(axis=1, keepdims=True)
    total = (p**2).sum()
    caps = [((q.T @ p) ** 2).sum() / total
            for q in covariance_weighted_frames(x, 8, n_draws=100)]
    assert np.mean(caps) == pytest.approx(8 / 80, rel=0.2)


def test_covariance_weighted_null_exceeds_uniform_for_contained_probe():
    """When the probe lives in the reference's high-variance subspace, the
    weighted null captures far more than k/n: it is the stricter baseline,
    per Elsayed et al.'s rationale for covariance-weighted orientations."""
    x, basis = planted(n=100, k=3, seed=32)
    probe = basis @ (RNG(33).standard_normal((3, 800)) * 5.0)
    p = probe - probe.mean(axis=1, keepdims=True)
    total = (p**2).sum()
    caps = [((q.T @ p) ** 2).sum() / total
            for q in covariance_weighted_frames(x, 3, n_draws=100)]
    assert np.mean(caps) > 3 * (3 / 100)


# --- containment ------------------------------------------------------------

def test_containment_full_when_probe_lives_in_reference():
    x, basis = planted(seed=6)
    probe = basis @ (RNG(7).standard_normal((3, 1000)) * 5.0)  # exactly inside
    r = containment(x, probe, k=3)
    assert r["variance_captured"] > 0.95
    assert r["excess"] > 0.85


def test_containment_null_for_orthogonal_probe():
    """Probe built orthogonal to the reference subspace: excess ~ 0 even though
    raw variance capture has a floor."""
    x, basis = planted(n=100, k=3, seed=8)
    q, _ = np.linalg.qr(np.concatenate([basis, RNG(9).standard_normal((100, 20))], axis=1))
    ortho = q[:, 3:23] @ (RNG(10).standard_normal((20, 1000)) * 3.0)
    r = containment(x, ortho, k=3)
    assert r["variance_captured"] < 0.1
    assert abs(r["excess"]) < 0.05


def test_containment_null_mean_is_k_over_n_for_any_probe():
    """By symmetry a random k-dim subspace captures k/n of ANY probe's variance
    in expectation, regardless of the probe's dimensionality. (An earlier
    version of this test asserted the null GROWS for low-d probes; the code
    proved the test wrong, and the property worth encoding is this one.)"""
    x, _ = planted(seed=11)
    lowd = RNG(12).standard_normal((100, 2)) @ RNG(13).standard_normal((2, 1000))
    iso = isotropic(seed=14)[:, :1000]
    r_low = containment(x, lowd, k=3, n_draws=300)
    r_iso = containment(x, iso, k=3, n_draws=300)
    assert r_low["rotation_null"] == pytest.approx(3 / 100, rel=0.15)
    assert r_iso["rotation_null"] == pytest.approx(3 / 100, rel=0.15)


def test_containment_null_spread_grows_with_probe_low_dimensionality():
    """What probe low-dimensionality DOES change is the null's spread: variance
    concentrated in few directions makes single random draws erratic. This is
    why the Monte Carlo reports null_std and a z-score."""
    x, _ = planted(seed=11)
    lowd = RNG(12).standard_normal((100, 2)) @ RNG(13).standard_normal((2, 1000))
    iso = isotropic(seed=14)[:, :1000]
    r_low = containment(x, lowd, k=3, n_draws=300)
    r_iso = containment(x, iso, k=3, n_draws=300)
    assert r_low["null_std"] > r_iso["null_std"] * 3


def test_variance_captured_bounds():
    x, basis = planted(seed=15)
    inside = basis @ RNG(16).standard_normal((3, 500))
    assert 0.99 < variance_captured(x, inside, 3) <= 1.0 + 1e-9
