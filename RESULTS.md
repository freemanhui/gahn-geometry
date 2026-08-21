# Results — gahn-geometry

Running record, written as evidence lands. Withdrawn claims stay visible.

## 1. The identifiability limit of neural population subspaces (one dataset)

**2026-08-21 · monkey DMFC, Neural Latents `DMFC_RSG` (DANDI:000130), 54 units.**

Covariance eigenspectrum follows a power law, α ≈ 0.94–1.07 across bin widths
of 10–100 ms and across unit subsamples — matching Stringer et al.'s ~1.04 for
mouse V1. Resulting spectral gaps:

| k | σ_k/σ_{k+1} | identifiable? |
|---:|---:|---|
| 2 | 1.20 | yes |
| 3 | 1.05 | marginal |
| 5 | 1.04 | no |
| 10 | 1.02 | no |
| 20 | 1.02 | no |

Only the first 2–3 dimensions are identifiable; beyond that, top-k subspace
comparisons compare arbitrary bases. Published containment analyses routinely
use k = 10–20 or "80% variance".

**Limits:** one dataset, one area. Generality is M1's kill gate, not assumed.
And the precondition holding does not show any specific published result wrong —
that requires re-running those analyses with the rotation null (M2).

## 2. A corrected premise of our own (method note)

The containment null's **mean** is exactly k/n for *any* probe, by symmetry —
an early draft of the measure claimed it grows for low-dimensional probes, and
the known-answer battery proved that wrong before it shipped. What probe
low-dimensionality changes is the null's **spread**, which is why the measure
reports `null_std` and a z-score rather than an excess alone.
