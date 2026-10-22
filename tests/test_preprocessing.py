"""Known-answer checks for preprocessing and stability-screen reporting."""
import numpy as np
import pytest

from geometry.metrics.containment import containment
from geometry.metrics.nulls import spectral_gap, top_subspace


def test_spectra_and_projectors_ignore_constant_row_offsets():
    rng = np.random.default_rng(42)
    x = rng.normal(size=(12, 200))
    shifted = x + 1000 * rng.normal(size=(12, 1))
    assert spectral_gap(shifted, 3) == pytest.approx(spectral_gap(x, 3))
    u, v = top_subspace(x, 3), top_subspace(shifted, 3)
    np.testing.assert_allclose(u @ u.T, v @ v.T, atol=1e-10)


@pytest.mark.parametrize("n,requires_null", [(20, True), (100, False)])
def test_screen_explicitly_reports_small_population_caveat(n, requires_null):
    x = np.random.default_rng(8).normal(size=(n, 150))
    r = containment(x, x, 3, n_draws=5)
    assert r["requires_size_matched_null"] is requires_null
    assert r["gap_screen_passed"] == r["identifiable"]
