# Three guards for subspace claims: chance, identifiability, and metric in the spontaneous-activity debate

Status: M4 FULL DRAFT under the three-guard framing (ratified 2026-08-22).
Written from RESULTS.md §1–§16; every number cites its section. Red-team
pass (plan M4) still pending. Target: eLife; figures in `paper/figs/`.

## Abstract

Whether evoked cortical activity is contained in the subspace spanned by
spontaneous activity has been answered in incompatible ways: classic
recordings support containment, large-scale recordings support
near-orthogonality. All sides compare top-k subspaces. We show that such
comparisons need three guards, and that applying them decomposes the
disagreement. First, chance: a randomly oriented k-dimensional subspace
captures exactly k/n of any population's variance in expectation — a
10–30-point floor at the population sizes of the containment-era
literature, which we subtract via a rotation null. Second,
identifiability: across 60 Neuropixels populations from seven mice, ~10,000
neurons of two-photon V1, and monkey DMFC, covariance spectra are locally
smoother than their power-law fits, so the top-k basis is not recoverable
beyond k ≈ 3–5 — and below ~100 neurons the identifiability diagnostic
itself needs a finite-size null, because 20–64% of small random subsets of
a non-identifiable population cross the standard threshold. Third, metric:
containment in a covariance subspace is not invariant to per-unit
rescaling. Rate-normalizing collapses every cross-state containment we
measured — hippocampal maze-in-sleep falls from excess 0.32–0.61 to
0.02–0.19 — while a within-state head-direction-ring benchmark survives
(0.16–0.46) and V1 near-orthogonality is unchanged in both metrics. What
survives all three guards: near-orthogonality at scale, genuine
within-state attractor containment, and a small hippocampal residue. Much
of a decade's disagreement is chance floor, unrecoverable bases, and
undeclared metric.

## Introduction

A recurring question in systems neuroscience asks how ongoing, spontaneous
population activity relates to activity evoked by stimuli or produced
during behavior. One influential line of work reported that evoked activity
is largely confined to the subspace explored spontaneously — a
"vocabulary" that experience selects from rather than writes (Luczak et
al. 2009; Berkes et al. 2011). A second line, recording an order of
magnitude more neurons, reported the opposite: stimulus-driven activity
occupies dimensions largely orthogonal to spontaneous ones (Stringer et
al. 2019), and developmental work found spontaneous and evoked geometry
diverging rather than converging (Avitan et al. 2021; Trägenap et al.
2025). The disagreement has been treated as empirical — different areas,
species, ages, or scales.

We argue that before the disagreement can be interpreted, three questions
about the measurement itself must be answered, and that the standard
analysis answers none of them.

**What is chance?** Published analyses report the fraction of evoked
variance captured by the top-k spontaneous principal components. This
quantity has a hard floor: by symmetry, a randomly oriented k-dimensional
subspace captures k/n of any signal's variance in expectation, whatever
the signal (§3). At k = 20 and n = 66 — representative of containment-era
recordings — the floor is 0.30. A report of "60% captured" is 30 points of
geometry and 30 points of arithmetic.

**Is the subspace even there?** The top-k principal subspace is defined
only up to the spectral gap σ_k/σ_{k+1}: when successive singular values
are close, the k-th and (k+1)-th directions are statistically
interchangeable and the "top-k subspace" is an equivalence class, not an
object. Neural covariance spectra are famously close to power laws with
exponent near 1 (Stringer et al. 2019). The identifiability consequence
has not been drawn: we measure spectral gaps across areas, species, and
recording scales and find the basis unrecoverable beyond k ≈ 3–5
essentially everywhere — while published comparisons use k = 10–20 or "80%
of variance". Prior cautions about neural dimensionality concern
*estimating k* — how many dimensions the data has, and how task and
sampling bound that estimate (Gao & Ganguli 2015; Jazayeri & Ostojic
2021). Our point is prior to and independent of k-estimation: at a *fixed,
published* k, the basis being compared is not identifiable, and the
downstream containment statistic must be corrected for that. The two
cautions compose but do not overlap.

**In what metric?** Principal components of raw spike counts are anchored
by high-rate units; the same analysis after per-unit standardization
weights all units equally. These are different geometries, and containment
is not invariant between them. The literature's pipelines differ exactly
here — and, we show, most of the containment signal rides on that choice.

We formalize the three questions as three guards — a rotation null, an
identifiability flag with its own finite-size null, and a metric-
robustness check — validate them on a known-answer battery and a
positive-control dataset with ground-truth low-dimensional structure (the
head-direction ring), and re-ask the published question on the datasets
that generated the disagreement.

## Results

### The identifiability limit generalizes (Figure 1)

We first measured spectral gaps σ_k/σ_{k+1} of row-centered spike-count
matrices at the k values published comparisons use. In monkey DMFC (54
units, DANDI:000130), gaps fall from 1.20 at k = 2 to 1.04 at k = 5 and
1.02 at k = 10–20 (§1): only the first 2–3 dimensions are identifiable
against a 1.05 flag. Across 60 populations from seven Steinmetz-2019 mice
(23 + 18 + 19 populations; pooled populations of 582–1,769 good units and
26 single regions spanning cortex, hippocampus, thalamus, midbrain, and
basal ganglia), the median gap is 1.042 at k = 5, 1.022 at k = 10, and
1.017 at k = 20; excursions above 1.05 at k ≥ 10 are rare (4 of 120
population × k cells at 20 ms bins), fail at neighboring k, and collapse
under bin-width changes and unit subsampling (§2, §11, §16). In ~10,000-
neuron two-photon V1 (Stringer 2019 spontaneous), gaps fall below 1.05 by
k = 5 and reach 1.001–1.004 by k = 50–100 (§2). The limit is not a
power-law artifact: a pure α = 1 power law would have gap ((k+1)/k)^{1/2} =
1.095 at k = 5 — *identifiable* — so the measured non-identifiability
reflects spectra locally flatter than their global fits (§10). Consistent
with that, the fitted exponent varies widely (0.48–1.55 across Steinmetz
populations) while the gap collapse holds everywhere (§2): smoothness, not
the exponent, is the operative fact.

### The identifiability diagnostic needs its own null (Figure 2)

Two small populations (Lederberg VISp, 66 units; Richards CA3, 43 units)
initially survived robustness sweeps at k = 10 (§2). They are artifacts of
size: drawing random 43- or 66-neuron subsets from the ~10k-neuron V1
populations — whose full spectra are non-identifiable beyond k ≈ 3 —
produces gaps ≥ 1.05 in 20–64% of draws (§4). Gap statistics inflate at
small n, and robustness across bin widths does not protect against this
(rebinned draws reuse the same units). We therefore ship the flag with a
size-matched subsampling null (`gap_size_null`; §10): a small population's
gap is evidence of structure only if it beats the 95th percentile of
size-matched draws from a comparable smooth-spectrum population. In
synthetic data with planted rank-3 structure, the corrected flag retains
full power (§10).

### What genuine containment looks like — and guard 3 (Figures 3, 4)

We report containment as *excess*: captured variance minus the rotation
null, with a Monte-Carlo z (the null's mean is exactly k/n for any probe;
only its spread depends on the probe, §3).

A positive control fixes the scale. In mouse anterodorsal thalamus
(Peyrache, DANDI:000056; 65 units, 57% head-direction-tuned), split-half
containment within a continuous foraging block gives raw excess 0.54–0.76
(§14) — and the underlying structure is independently real: a linear
decoder trained on one half reads head direction in the other half to
16–19° median error against a 69–81° chance floor (§14). Genuine
containment of a genuine low-dimensional structure produces excesses above
0.5.

Against that benchmark, the tension datasets order themselves (raw metric,
k = 10): hippocampal maze-in-sleep (hc-11, 68 units) 0.55–0.59, and
maze-in-awake-rest 0.56–0.61 (§8, §15); Steinmetz task-in-spontaneous,
pooled populations 0.09–0.15 (0.04–0.33 across k and bin widths, rising
monotonically with bin width; §6, §9); VISp alone 0.28–0.36; Stringer V1
evoked-in-spontaneous 0.046 (0.014–0.073 across k), with z in the
thousands but magnitudes near zero (§7).

The third guard reorders this picture. Standardizing each unit by its
reference-period standard deviation (with the s.d. floored at its median
to protect near-silent units) collapses every cross-state containment:
hc-11 maze-in-NREM falls to 0.04–0.19, maze-in-awake-rest to 0.02–0.10,
Steinmetz pooled to 0.00–0.05, and the full-session HD split — which mixes
wake and sleep — to ≈ 0 at k ≤ 10 (§12, §15). It does *not* collapse
within-state containment, in either system tested: the foraging-block ring
split retains excess 0.16–0.46 (z 24–41; §14), and a within-maze split of
the same hc-11 session retains 0.07–0.19 (z 5–23; §17) — an order above
that session's cross-state values under identical rescaling. And it does not move what was already at the
floor: Stringer V1 reads 0.010–0.035 z-scored versus 0.014–0.073 raw (§7,
§12). Soft and hard standardization barely differ, ruling out
noise-amplification artifacts (§12).

The interpretation we defend: raw-count containment across behavioral
states is dominated by stable firing-rate structure. High-rate units
anchor the reference top-k directions and carry the probe variance, so
"containment" largely restates the stability of the rate hierarchy across
states — a real but different fact. When reference and probe share a
behavioral state and a genuinely low-dimensional structure, containment
survives rescaling; when they do not, it evaporates. Figure 3 shows the
collapse; Figure 4 shows every raw analysis against its chance floor.

### The decomposition of the published disagreement

Under all three guards: (1) Stringer-style near-orthogonality is the
robust corner — at the chance floor in both metrics, immune to rescaling
by construction. (2) Containment-style claims at classic scale were
triply exposed: a k/n floor of 0.10–0.30 at their (n, k); reference bases
unrecoverable beyond k ≈ 3–5; and rate-weighted metrics that read
cross-state rate stability as shared geometry. The hippocampal residue
that survives (≈ 0.02–0.19 depending on state match) is consistent with
partial genuine sharing, an order of magnitude below the raw-metric
numbers. (3) The PRE ≈ POST structure of the hc-11 result (§8) — the
containing sleep subspace predates the maze experience — survives as a
statement about the rate-weighted metric and weakens under guard 3 with
everything else.

## Discussion

The containment-versus-orthogonality debate has been conducted as if
"fraction of evoked variance in the spontaneous subspace" were a single
well-posed quantity. It is not: it has a nonzero floor, an often-
unidentifiable reference basis, and a hidden metric parameter. Once those
are controlled, the disagreement largely dissolves — not because one side
was right, but because the sides were measuring different things at
different scales in different metrics.

Three positioning points. First, relative to the dimensionality-caution
literature: Gao & Ganguli (2015) and Jazayeri & Ostojic (2021) warn that
dimensionality *estimates* reflect task complexity, sampling, and noise.
Our claim is orthogonal — we hold k fixed at published values and show the
*basis* at that k is not recoverable, then correct the downstream statistic.
Second, relative to Stringer et al. (2019): their power-law spectrum is our
premise's neighbor, but the identifiability consequence cuts both ways —
their own cross-validated PCA sidesteps basis-identifiability for
dimensionality estimation, while any analysis that names "the spontaneous
subspace" at k = 10–128 inherits the problem. Third, the metric point is
not a technicality. There is no canonical inner product on neural state
space; rate-weighted and standardized analyses answer different questions
(which patterns carry variance vs. which patterns are shared), and the
literature's pipelines split exactly along this line. Declaring the metric
— and showing robustness across it — should be as standard as reporting a
null.

Limitations. Session counts are thin outside Steinmetz (one hc-11
session, one Stringer stim/spont pair, one Peyrache session);
deconvolution and epoching multiverse axes are unswept; the zebrafish
developmental corner (Avitan 2021) is untouched; species span rests on one
monkey dataset. The within-state/cross-state contrast is shown in two
systems (head-direction ring, §14; hippocampal maze halves, §17) but in
one session each, and state-homogeneous halves share slow drifts (arousal,
electrode) that state-matching cannot separate from computation-level
shared structure. The three guards are necessary corrections, not a complete
theory of subspace comparison; alignment measures that are metric-free by
construction (e.g., decoding transfer) complement rather than replace
them.

## Methods

**Spectral gap and flag.** σ_k/σ_{k+1} of the row-centered activity
matrix (singular values). Flag threshold 1.05; below n ≈ 100 the flag is
referred to `gap_size_null`, the distribution of gaps over random
size-matched subsets of a large reference population (50 draws; report
median, q95, fraction flagged). Analytic anchor: for σ_i ∝ i^{−α/2}, the
gap at k is ((k+1)/k)^{α/2}.

**Containment.** For reference R and probe P (rows = units, centered;
optionally standardized by reference-period s.d., floored at its median),
captured = ‖U_kᵀP‖²/‖P‖² with U_k the top-k left singular basis of R.
Rotation null: mean captured variance over 50 random k-frames (mean k/n
exactly; the Monte Carlo estimates the spread → z). Excess = captured −
null. Every reported value carries the reference's gap flag.

**Known-answer battery.** 13 tests with answers independent of the code
(planted subspaces, isotropic data, analytic power laws, the k/n symmetry,
null-spread asymmetries, size-null power and false-positive behavior). The
battery corrected two of our own premises before they shipped (§3, §10).

**Data.** Steinmetz et al. 2019 (figshare 9598406; 7 mice, 60
populations; good units `_phy_annotation ≥ 2`, regions from peak channel;
spontaneous vs. trial epochs from the released interval files; bins
10–100 ms). Stringer et al. 2019 spontaneous and stim/spont (janelia
figshare 6163622; deconvolved Fsp, frames ≈ 3 Hz; stimtpt split; stim.resp
trial responses). Neural Latents DMFC_RSG (DANDI:000130). Peyrache et al.
(DANDI:000056; head direction from the two-LED angle; foraging block from
smoothed LED speed). Grosmark & Buzsáki hc-11 (DANDI:000044; PRE/Maze/POST
epochs and Non-REM/Awake state intervals from the released tables; 100 ms
bins). All preprocessing scripts and raw outputs in the repository;
RESULTS.md is the number-of-record.

## Figure captions

**Figure 1. The identifiability limit generalizes.** Spectral gap vs. k:
Steinmetz median ± IQR (60 populations, 7 mice), monkey DMFC, two
~10k-neuron V1 sessions, the analytic pure α = 1 power law, and the 1.05
flag. All data series cross below the flag by k ≈ 5; the analytic curve
does not — measured spectra are locally flatter than their fits.

**Figure 2. The flag needs a finite-size null.** Gaps of random 43- and
66-neuron subsets of two non-identifiable ~10k-neuron V1 populations
(50 draws each, both sessions pooled); percentages = draws crossing 1.05.
Diamonds: the full-population gaps the draws come from.

**Figure 3. Containment under the metric guard.** Excess over the
rotation null at k = 10, raw (blue) vs. per-unit standardized (orange).
Cross-state comparisons collapse; the within-state ring survives;
V1 near-orthogonality is unchanged.

**Figure 4. Raw capture against its chance floor.** Every containment
analysis in this study: raw captured variance vs. its k/n rotation null.
Stringer V1 sits on the chance line; hippocampal/HD systems sit far above
small floors; at classic (n, k) the floor reaches 0.3–0.4.

## Red-team checklist (pending)

Stringer 2019 (cvPCA, their own orthogonality analysis details); Luczak
2009 and Berkes 2011 (exact pipelines → metric-axis mapping); Avitan 2021;
Trägenap 2025; Gao & Ganguli 2015 and Jazayeri & Ostojic 2021 (novelty
positioning as drafted above — verify against the papers' actual claims);
verify all dataset/citation details against sources before submission.
