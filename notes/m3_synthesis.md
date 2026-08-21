# M3 synthesis draft — the tension, restated with corrected measures

Status: DRAFT from RESULTS.md §1–§9 (single sessions, first-pass pipelines).
Every number here traces to a RESULTS.md section; nothing is ahead of it.
Written 2026-08-21; revise as M2 completeness items land.

> **REVISED READING (RESULTS.md §12–§14):** the gradient below is a
> raw-metric statement, and the final synthesis is the **three-guard
> recipe**: (1) rotation null — the k/n chance floor, exact; (2)
> identifiability flag with size-matched null — is the basis recoverable;
> (3) metric-robustness check (raw vs z-scored excess) — does the claim
> reflect shared geometry or shared firing-rate hierarchy. Applied to the
> table below: Stringer near-orthogonality survives all three guards;
> within-state HD-ring containment survives all three (z-scored excess
> 0.16–0.46, §14); every *state-mixing* containment (full-session HD
> split, hc-11 maze-vs-sleep, Steinmetz task-vs-spont) collapses under
> guard 3 to ≤ 0.2 — largely rate-anchored pseudo-containment. The
> published tension is thus: partly chance-floor inflation (guard 1),
> partly unrecoverable bases (guard 2), and mostly **undeclared metric +
> state-mixing** (guard 3). The decode-level ground truth (§13–§14): the
> underlying structure can be real and stable while its raw-metric
> subspace formalization overstates containment.

## The claim structure

Published disagreement: Luczak 2009 / Berkes 2011 (evoked ⊂ spontaneous)
vs Stringer 2019 (orthogonality) vs Avitan 2021 (divergence). All compare
top-k subspaces or variance capture without (a) a chance floor, (b) an
identifiability check on the reference spectrum.

Our two corrections: rotation null (floor = k/n exactly, §3) and spectral
gap flag (§1), now with the flag's own finite-size null required below
n ≈ 100 (§4).

## What the corrected measures show (bin-matched where possible, §9)

Containment excess (captured − k/n floor), k = 5–20:

| system | excess | reading |
|---|---|---|
| HD ring split-half (positive control, §5) | 0.52–0.66 | genuine containment looks like this |
| hc-11 maze-in-NREM, PRE and POST (§8) | 0.32–0.61 | hippocampal containment is real |
| Steinmetz VISp task-in-spont (§6, §9) | 0.18–0.49 | intermediate, bin-sensitive |
| Steinmetz pooled task-in-spont (§6, §9) | 0.04–0.33 | small, significant |
| Stringer V1 evoked-in-spont, 10k neurons (§7) | 0.03–0.07 | near-orthogonal |

Everything is z ≫ 0 (nothing is strictly orthogonal); nothing but the
hippocampal systems approaches the positive control.

## The synthesis, in three sentences

1. The containment-vs-orthogonality disagreement is partly *real* — a
   brain-area and scale gradient (hippocampus contains; large-scale V1 does
   not; mixed neocortical populations sit between), visible only after both
   sides are put on the same corrected scale.
2. It is partly *measurement* — raw capture at k = 10–20 carries a k/n
   floor of 10–30 points for the population sizes of the containment-era
   papers, and their reference subspaces are non-identifiable past k ≈ 3–5
   (§2), so the specific published magnitudes are inflated and
   basis-arbitrary even where the qualitative claim survives.
3. The identifiability limit generalizes across areas, species, and scales
   (§2), so the corrected recipe — excess over rotation null + gap flag
   with size-matched null — is the portable contribution.

## Notable secondary findings

- PRE ≈ POST in hc-11 (§8): the containing sleep subspace predates the
  experience; Berkes-flavored preexisting structure, not replay-specific.
- α is not universal (0.48–1.55, §2); "smooth spectrum" is the honest
  premise, which *widens* the applicability of the identifiability
  critique beyond α ≈ 1 systems.
- Bin width is a factor everywhere (§9): report containment as a function
  of bin width, never at a single choice.

## COSYNE abstract skeleton (carve by late October per plan)

Title candidate: "Which spontaneous-subspace claims survive an
identifiability-aware null?"
- Setup: the published tension + the skipped prior question (2 sentences).
- Methods: rotation null + spectral-gap flag + finite-size null (2).
- Results: the gradient table above compressed to one sentence each for
  hc-11, Stringer, Steinmetz; identifiability limit generality (3).
- Punch: disagreement = area/scale gradient + measurement inflation;
  recipe is portable (1).

## Holes to close before any of this is submitted

- Session counts: 1 hc-11, 1 Stringer pair, 1 Peyrache, 3 Steinmetz.
- Multiverse: only bin width swept; z-scoring, deconvolution, epoching
  pending (rule 5).
- Size-matched identifiability nulls not yet in metrics/ (currently a
  script-level result, §4).
- Avitan 2021 (zebrafish tectum) not touched — the fourth corner of the
  published tension; decide whether in scope.
