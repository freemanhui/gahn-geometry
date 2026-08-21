# Is the subspace even there? Identifiability-aware containment of neural population activity

Status: M4 SKELETON (2026-08-21). Methods and Results drafted strictly from
RESULTS.md §1–§11; Intro/Discussion are bullet drafts. Rule 3: nothing here
may run ahead of RESULTS.md; every number cites its section.

Target: eLife (fee waiver per plan); COSYNE abstract carved from §Results.

## Abstract (draft)

Published analyses disagree about whether evoked cortical activity is
contained in the subspace of spontaneous activity. We ask a prior question:
is the top-k subspace those analyses compare even identifiable? Across five
Neuropixels mice (39 populations), two ~10k-neuron two-photon V1 sessions,
monkey DMFC, rat hippocampus, and mouse ADn, covariance spectra are locally
smooth enough that the top-k basis is arbitrary beyond k ≈ 3–5 — while
published comparisons use k = 10–20. We introduce a corrected containment
measure (excess over an exact k/n rotation floor, with an identifiability
flag carrying its own finite-size null) and re-ask the published question.
A third guard completes the recipe: comparing excess across per-unit
rescalings (raw vs z-scored) separates shared geometry from shared
firing-rate hierarchy (§12–§14). Under all three guards, near-orthogonality
in large-scale V1 is robust (excess 0.01–0.07 in both metrics); genuine
within-state containment survives (head-direction ring in wake, z-scored
excess 0.16–0.46); and every state-mixing containment we measured
(maze-in-sleep, task-in-spontaneous, cross-state splits) collapses under
rescaling from raw excesses as large as 0.76 to ≤ 0.2 — rate-anchored
pseudo-containment. The published disagreement decomposes into chance-floor
inflation, unrecoverable bases, and undeclared metric plus state mixing.
[~170 words; tighten.]

## Introduction (bullets)

- The tension: Luczak 2009, Berkes 2011 (containment) vs Stringer 2019
  (orthogonality) vs Avitan 2021 (divergence). All rest on top-k subspace
  comparisons or variance capture.
- The skipped question: identifiability of the top-k basis. Smooth spectra
  → σ_k/σ_{k+1} ≈ 1 → the "spontaneous subspace" is an equivalence class,
  not a basis (§1).
- Positioning vs prior dimensionality caution (REQUIRED, plan M4):
  Gao & Ganguli 2015 (measured dimensionality reflects task/sampling, not
  the circuit) and Jazayeri & Ostojic 2021 (dimensionality estimates
  confound geometry with noise) both warn about *estimating k*; our claim
  is about *identifying the basis at fixed k*, and we correct the
  downstream containment statistic rather than the dimensionality estimate.
  Also engage Trägenap 2025. Stringer 2019's own power-law argument is an
  ally for the spectrum shape and an opponent for the conclusion.
- Contributions: (1) the identifiability limit measured across areas,
  species, scales; (2) the corrected containment recipe (rotation null +
  size-matched gap null), with known-answer battery; (3) the re-asked
  containment question and the gradient answer.

## Methods (draft)

**Spectral gap and flag.** σ_k/σ_{k+1} of the row-centered activity matrix;
flag threshold 1.05 (§1), valid only against a size-matched null below
n ≈ 100 (§4, §10): `gap_size_null` subsamples a large reference population
and reports the q95 of size-matched gaps. Note the analytic point (§10): a
pure α = 1 power law has gap ((k+1)/k)^{α/2} = 1.095 at k = 5; measured
non-identifiability comes from spectra being locally flatter than their
global power-law fit.

**Containment.** Fraction of probe variance in the reference's top-k
subspace, reported with: rotation null (mean exactly k/n for any probe, by
symmetry — §3), Monte-Carlo null spread (z-score; spread, not mean, depends
on probe dimensionality), excess = captured − null, and the reference's
identifiability flag. Row-centering precedes every spectral computation
(an uncentered first run of the M1 analysis produced a different exception
list before being caught — §2 provenance).

**Data.** Steinmetz 2019 (5 mice, 39 populations §2/§11); Stringer 2019
spont (2 sessions) and stim/spont pair (1 session); DMFC_RSG (DANDI:000130);
Peyrache ADn (DANDI:000056); Grosmark & Buzsáki hc-11 (DANDI:000044).
Preprocessing multiverse: bin width 10–100 ms swept (§9); z-scoring swept
(pending); deconvolution/epoching pending.

**Known-answer battery.** 13 tests, each with an answer independent of the
code; two of our own premises were corrected by it (§3, §10).

## Results (draft, numbers from RESULTS.md)

1. **The identifiability limit generalizes.** §1–§2, §11: monkey DMFC
   identifiable to k ≈ 2–3; 39 Steinmetz populations across five mice —
   boundary k ≈ 3–5, no robust survivor at k = 10 once size-matched nulls
   are applied (§4); 10k-neuron V1 identifiable to k ≈ 3. α spans
   0.48–1.55; smoothness, not the exponent, is the operative fact (§2, §10).
2. **The flag itself needs a null.** §4: at n = 43–66, 20–64% of random
   draws from non-identifiable populations cross the bare threshold;
   `gap_size_null` fixes this and the battery guards it (§10).
3. **What genuine containment looks like.** §5 HD ring split-half: excess
   0.52–0.66, z 13–41. §8 hc-11 maze-in-NREM: excess 0.32–0.61, PRE ≈ POST
   (the containing subspace predates the experience).
4. **What V1 looks like.** §7: evoked-in-spont excess 0.03–0.07 at 11.6k
   neurons — significant, tiny; near-orthogonality survives correction.
5. **The middle.** §6, §9, §11: Steinmetz task-in-spont pooled 0.04–0.33
   (bin-width dependent, monotone), VISp 0.18–0.49. Report as function of
   bin width, never a point estimate.
6. **The metric axis (guard 3).** §12–§15: per-unit z-scoring collapses
   every state-mixing containment (raw up to 0.76 → ≤ 0.2; hc-11 even
   awake-matched: 0.30–0.61 → 0.02–0.10) while within-state ring
   containment survives (0.16–0.46) and V1 near-orthogonality is robust in
   both metrics. Decode-level ground truth (§13–§14): structure can be
   real and stable while raw-metric containment overstates it.
7. **The re-read of the literature.** Raw capture at containment-era n and
   k carries a 10–30-point floor (§6); references non-identifiable past
   k ≈ 3–5 (§2); and rate-weighted pipelines read rate hierarchy as
   containment (§15). The disagreement decomposes into chance floor,
   unrecoverable bases, and undeclared metric + state mixing; what
   survives all guards: V1 near-orthogonality, within-state attractor
   containment, and a small hippocampal residue.

## Discussion (bullets)

- The disagreement was partly about different brains and scales, partly
  about measurement; both parts only visible on a corrected common scale.
- PRE ≈ POST (§8) favors preexisting-structure accounts over
  replay-specific ones at the subspace level; connect to Dragoi preplay,
  Luczak vocabulary.
- Forssmann pooled g5 = 1.28 at 1769 units (§11): multi-structure pooling
  creates real coarse clusters — identifiability can *return* at
  anatomical scale; the map is non-monotone in population composition.
- Limits: session counts (1 hc-11, 1 pair, 1 Peyrache), multiverse
  incomplete, Avitan/zebrafish corner untouched; species span thin.
- Red-team list (plan M4): Stringer 2019, Luczak 2009, Berkes 2011,
  Avitan 2021, Trägenap 2025, Gao & Ganguli 2015, Jazayeri & Ostojic 2021.

## Figures (planned)

1. Spectra + gap curves across datasets; the identifiability boundary.
2. Small-n inflation and the size-matched null (§4 synthetic + real).
3. The containment gradient, bin-matched (§9 table as figure).
4. Raw capture vs excess for the literature's (n, k) choices — the
   inflation figure.
