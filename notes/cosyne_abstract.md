# COSYNE abstract draft (2026-08-22, from RESULTS.md §1–§16)

~250 words, deadline-shaped; every number traces to RESULTS.md. The metric
guard is presented as the headline per §12–§14 — NB this framing awaits PI
sign-off (see plan/README.md M2 note).

---

**Which spontaneous-subspace claims survive an identifiability-aware null?**

Whether evoked cortical activity is contained in the subspace of spontaneous
activity is disputed: classic analyses find containment, larger-scale
recordings find near-orthogonality. All sides compare top-k subspaces. We
ask three prior questions. (1) Is the top-k basis identifiable? Across 60
Neuropixels populations (7 mice), ~10k-neuron two-photon V1, and monkey
DMFC, covariance spectra are locally smoother than their power-law fits and
the spectral gap falls below 1.05 beyond k ≈ 3–5 — the bases published
comparisons use at k = 10–20 are not recoverable. Below ~100 neurons the
identifiability diagnostic itself needs a finite-size null: 20–64% of
small random subsets of a non-identifiable population cross the threshold.
(2) What is chance? The expected variance a random k-dim subspace captures
is exactly k/n — a 10–30-point floor at classic population sizes, which we
subtract. (3) Is the result metric-invariant? Containment in a covariance
subspace is not invariant to per-unit rescaling. Rate-normalizing collapses
every cross-state containment we measured (hippocampal maze-in-sleep:
excess 0.32–0.61 → 0.02–0.19) while a within-state head-direction-ring
benchmark survives (0.16–0.46) and V1 near-orthogonality is robust in both
metrics. Under all three guards, the literature's disagreement decomposes
into chance-floor inflation, unrecoverable bases, and undeclared metric
plus state mixing; what survives is near-orthogonality at scale, genuine
within-state attractor containment, and a small hippocampal residue.
Corrected measures and known-answer battery: [repo].

---

Word count ≈ 250 (body). Venue variants: NeurReps/UniReps can lead with the
finite-size null of the diagnostic (§4/§10) as the methods hook.
