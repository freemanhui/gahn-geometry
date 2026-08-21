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

## 2. The identifiability limit generalizes (M1 kill gate: PASSED)

**2026-08-21 · Steinmetz 2019 (mouse, 3 sessions/3 mice, Neuropixels, figshare
9598406) and Stringer 2019 spontaneous (mouse V1, 2 sessions/2 mice, ~10k
neurons two-photon, janelia.figshare 6163622).** Scripts:
`scripts/m1_steinmetz.py`, `scripts/m1_stringer.py`; gaps on row-centered
count/activity matrices, as in the DMFC analysis.

**Steinmetz arm.** Sessions Cori_2016-12-14, Lederberg_2017-12-05,
Richards_2017-10-30; 23 populations = 3 pooled (598–979 good units) + 20
single regions with ≥ 40 good units (ACA, CA1, CA3, DG, LS, MD, MOs, OLF,
ORB, PL, SCm, SNr, SUB, TH, VISam, VISp), full-session span, primary bin
20 ms. Median spectral gap across populations:

| k | median σ_k/σ_{k+1} | populations ≥ 1.05 |
|---:|---:|---:|
| 2 | 1.112 | 15/23 |
| 3 | 1.092 | 18/23 |
| 5 | 1.042 | 11/23 |
| 10 | 1.022 | 3/23 |
| 20 | 1.017 | 1/23 |

Of the three k = 10 exceptions (Lederberg PL 1.052, Lederberg VISp 1.078,
Richards CA3 1.077), PL collapses under the robustness sweep (≥ 1.05 in
only 3 of 9 bin-width/subsampling configurations) — but **Lederberg VISp
(8/9) and Richards CA3 (7/9) survive it**. The same regions lead at k = 5
(Richards CA3 8/9, Cori CA3 and Lederberg VISp 6/9), where the other gaps
straddle the threshold (median 1.042) without robust survivors; at k = 20
there is one non-robust flicker (Cori VISp 1.052) and nothing else. So the
exceptions are not noise — visual cortex and hippocampal CA3 are
identifiable to k ≈ 10 in these sessions — but a finite-size caveat
applies: both survivors are small populations (66 and 43 units), gap
statistics inflate at small n, and the 10k-neuron Stringer V1 arm below
shows no such survival. Whether "V1/CA3 identifiable to k ≈ 10" is real
structure or small-n artifact is decidable (subsample Stringer to n = 66)
and is queued as the first M2 side-check.

Conversely, identifiability at k = 2–3 is *not* guaranteed: 5–8 of 23
populations fail even there (e.g. Richards SNr g2 = 1.035, g3 = 1.027).
The DMFC k ≈ 2–3 limit is an upper bound, not a floor.

**Stringer arm.** Deconvolved spontaneous activity (`Fsp`), frames as bins
(~3 Hz effective), robustness by 2×/4× frame pooling and neuron subsampling
(n = 1000/2500/5000, one draw each, plus half-population × 3 seeds); raw
output `results_m1_stringer.txt`:

| session | neurons | α | g3 | g5 | g10 |
|---|---:|---:|---:|---:|---:|
| M161025_MP030_2016-11-20 | 10 164 | 0.60 | 1.133 | 1.050 | 1.034 |
| M160907_MP028_2016-09-26 | 9 392 | 0.73 | 1.180 | 1.033 | 1.078 |

Identifiable to k ≈ 3; beyond that gaps sit at 1.01–1.08 and every excursion
above 1.05 is non-robust — the second session's g10 = 1.078 drops below
threshold in 5 of 6 subsampling draws (1.005–1.067) and under 4× frame
pooling (1.035). Note α here is the raw spontaneous covariance
spectrum, flatter than the 1.04 Stringer et al. report — theirs is the
cvPCA *signal* spectrum for evoked responses; flatter only strengthens
non-identifiability.

**A refinement the replication forced.** α is far less universal than the
spectral-gap structure: it spans 0.48 (Richards MOs, 281 units pooled over a
large region) to 1.55 (Lederberg DG) across Steinmetz populations, yet the
gap collapse past k ≈ 3–5 holds everywhere. The honest generalization is
"neural covariance spectra are smooth", not "α ≈ 1"; the DMFC framing
over-indexed on the exponent.

**Factor check (required at M1):** identifiability does move — across k
(78% of populations identifiable at k = 3 vs 13% at k = 10), across region
within a session (Richards CA3 g5 = 1.158 vs Richards OLF g5 = 1.012), and
across bin width (gaps at k = 3–5 grow with 50–100 ms bins). There is real
variation to correct for; the flag is not a constant.

**Gate verdict: PASSED, between the gate's first two rows.** In 21 of 23
Steinmetz populations and both Stringer sessions, gaps fall below 1.05
beyond k ≈ 3–5 and stay there under the robustness sweep — nowhere near the
kill row (identifiable to k = 10–20 generally). Methods framing confirmed;
proceed to M2. The two robust exceptions (Lederberg VISp and Richards CA3 at
k ≈ 10, both small-n, pending the Stringer subsample check above) plus the
k ≤ 3 failures upgrade the "map of where top-k is identifiable" from
footnote to deliverable.

**Limits:** 3 of 39 Steinmetz sessions (the ones extracted locally); 2 of 9
Stringer spont sessions. Species span is mouse + monkey only via the DMFC
result. Full-session span, not condition-split — task vs spontaneous
epochs within Steinmetz is an M2 concern.

## 3. A corrected premise of our own (method note)

The containment null's **mean** is exactly k/n for *any* probe, by symmetry —
an early draft of the measure claimed it grows for low-dimensional probes, and
the known-answer battery proved that wrong before it shipped. What probe
low-dimensionality changes is the null's **spread**, which is why the measure
reports `null_std` and a z-score rather than an excess alone.
