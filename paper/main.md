# Three guards for subspace claims: chance, stability, and metric in the spontaneous-activity debate

Status: M4 DRAFT v2, post red-team (2026-08-22). Written from RESULTS.md
§1–§18 and notes/redteam.md; every number cites its section; verbatim
Methods characterizations of target papers were verified by the red-team
pass (sources in notes/redteam.md). Target: eLife; figures in
`paper/figs/`.

## Abstract

Whether evoked cortical activity lies within the space of spontaneous
activity has been answered in incompatible ways. The classic affirmative
studies made occupancy- and distribution-level claims with their own
controls; the field has since compressed the question into a subspace
form — what fraction of evoked variance falls in the top-k spontaneous
components — and it is this operationalization, now standard, that we
show requires three guards. First, chance: a randomly oriented
k-dimensional subspace captures exactly k/n of any signal's variance in
expectation — a 10–30-point floor at classic population sizes, negligible
at modern scale; we subtract it via rotation nulls (uniform and
covariance-weighted). Second, stability: the top-k projector is defined
only as sharply as the spectral boundary gap σ_k/σ_{k+1}. Across 60
Neuropixels populations from seven mice, ~10,000-neuron two-photon V1,
and monkey DMFC, measured spectra are locally flatter than their
power-law fits, and boundary gaps fall below 1.05 beyond k ≈ 3–5 — far
below the k ≈ 10–11 a pure α ≈ 1 power law would imply, and at the k
published comparisons use. Below ~100 neurons the diagnostic itself needs
a finite-size null: 20–64% of small random subsets of a non-identifiable
population cross the bare threshold. Third, metric: subspace containment
is not invariant to per-unit rescaling, and the literature's pipelines —
including two companion papers from one lab — sit on opposite sides.
Rate-normalizing strongly attenuates every cross-state containment we measured
(hippocampal maze-in-sleep, two rats: excess 0.32–0.61 → 0.02–0.19)
while within-state containment survives in five animals across two
systems (0.07–0.52, robust to interleaved-block splits that exclude
slow drift) and V1 evoked-in-spontaneous stays small in both metrics
across three sessions (raw 0.01–0.20, standardized 0.01–0.11 — an order
below the hippocampal raw values). Under all three guards the
disagreement decomposes: near-orthogonality at scale stands; cross-state
containment in the subspace idiom is largely stable firing-rate
structure; genuine within-state structure survives every guard.

## Introduction

A recurring question asks how ongoing, spontaneous population activity
relates to activity evoked by stimuli or produced during behavior. One
line of work found deep similarity: evoked population vectors lie close
to spontaneously occurring ones, beyond what single-cell rates predict
(Luczak et al. 2009), and the distribution of spontaneous patterns
converges over development toward the average evoked distribution
(Berkes et al. 2011). A second line, recording an order of magnitude
more neurons, found stimulus-driven activity nearly orthogonal to
spontaneous and behavioral dimensions (Stringer et al. 2019a), and
developmental studies report divergence rather than convergence (Avitan
et al. 2021; Trägenap et al. 2025; reviewed in Avitan & Stringer 2022).

We are careful about what the classic studies did and did not claim.
Luczak et al. computed nearest-neighbor distances between evoked and
spontaneous rate vectors against a shuffle preserving every cell's
spike-count distribution; Berkes et al. computed KL divergences between
distributions of binarized 16-channel patterns against factorized
surrogates and a split-half noise floor. Neither estimated a top-k
subspace; both shipped rate-preserving controls; and the pattern-level
version of the rate critique was already litigated for Berkes's data
(Okun et al. 2012; Fiser et al. 2013). What has become standard since is
a *subspace operationalization* of their conclusion — "evoked activity
is (not) contained in the top-k spontaneous components" — used across
the modern literature in several variants: top-k principal components
(Stringer et al. 2019a, k = 128), spans of selected patterns (Avitan et
al. 2021, k ≈ 27), single patterns against the leading spontaneous pixel
components (75%-variance criterion; Trägenap et al. 2025). Our claim: this operationalization, in
any variant, needs three guards it does not currently carry.

**Guard 1 — what is chance?** The expected fraction of any signal's
variance captured by a randomly oriented k-dimensional subspace is
exactly k/n (§3). At k = 20 and n = 66 — classic scale — the floor is
0.30; at k = 128 and n ≈ 11,000 it is 0.011. Subspace-comparison nulls
are established in motor-cortex work: the alignment index of Elsayed et
al. (2016) draws random subspaces weighted by the data covariance
(deliberately stricter than uniform), and surrogate frameworks provide
structure-matched nulls (Elsayed & Cunningham 2017; Gallego et al. 2018;
Trägenap et al. 2025 use a spatial-correlation-matched null). We adopt
this lineage rather than invent it, reporting the uniform k/n floor as
the definitional chance level and the covariance-weighted null as the
stricter field-standard baseline; we found no prior application of
either to the spontaneous/evoked containment question.

**Guard 2 — is the subspace stable?** Containment measures are invariant
to rotations *within* the reference subspace, so the relevant object is
the projector onto the top k, whose stability under sampling noise is
governed by the spectral boundary gap at k (Davis & Kahan 1970; North et
al. 1982): when σ_k ≈ σ_{k+1}, dimensions straddling the boundary are
interchangeable, and "the top-k subspace" is an equivalence class whose
members differ in what they contain. Neural covariance spectra are
famously near power laws with exponent ≈ 1 (Stringer et al. 2019b). The
arithmetic matters: a *pure* α = 1.04 power law has boundary ratio
((k+1)/k)^{α/2} = 1.10 at k = 5 and first crosses a 1.05 criterion only
at k ≈ 11 — but measured spectra are locally *flatter* than their global
fits (§10), and measured boundary gaps fall below 1.05 beyond k ≈ 3–5 in
every dataset we examined (§1–§2). Prior dimensionality cautions are
complementary but distinct. Gao & Ganguli (2015) derive when sampling
and noise prevent recovering a low-dimensional subspace — including
subspace-overlap phase transitions — under a spiked, well-gapped
covariance model; Jazayeri & Ostojic (2021) warn that linear embedding
dimensionality differs from intrinsic dimensionality and is
overestimated under noise. Neither addresses the regime we measure:
well-sampled data whose spectrum makes the top-k projector ill-defined
at fixed, published k. Consistent with our reading, Pospisil & Pillow
(2025) show that cross-validated PCA on these datasets mis-estimates the
signal spectrum precisely because eigenvector estimation is the weak
link, and that the corrected signal spectrum is a broken power law with
roughly ten dominant modes.

**Guard 3 — in what metric?** Principal components of raw
(mean-subtracted) activity are anchored by high-variance, high-rate
units; after per-unit standardization all units weigh equally.
Containment is not invariant between these choices, and the literature
splits on it — strikingly, within one lab: the orthogonality analysis of
Stringer et al. (2019a) subtracts each neuron's mean and nothing else,
while the companion power-law paper (2019b) z-scores each cell against
its spontaneous-period statistics. Whether the orthogonality result
survives standardization had, to our knowledge, never been tested. We
test it (it does), and we show cross-state containment does not.

## Results

### The stability limit of top-k subspaces (Figure 1)

We measured boundary gaps σ_k/σ_{k+1} of row-centered activity matrices
at the k values published comparisons use. In monkey DMFC (54 units,
DANDI:000130), gaps fall from 1.20 at k = 2 to 1.04 at k = 5 and 1.02 at
k = 10–20 (§1). Across 60 populations from seven Steinmetz-2019 mice
(pooled populations of 582–1,769 good units and 26 single regions
spanning cortex, hippocampus, thalamus, midbrain, and basal ganglia),
the median gap is 1.042 at k = 5, 1.022 at k = 10, 1.017 at k = 20;
excursions above 1.05 at k ≥ 10 are rare, fail at neighboring k, and
collapse under bin-width changes and unit subsampling (§2, §11, §16). In
~10,000-neuron two-photon V1 (Stringer 2019 spontaneous), gaps fall
below 1.05 by k = 5 and reach 1.001–1.004 by k = 50–100 (§2).

Two comparisons discipline the interpretation. First, the pure power
law: for σ_i ∝ i^{−α/2} with α = 1, the boundary ratio is 1.095 at k = 5
— *identifiable* — and first crosses 1.05 near k = 21. Measured gaps sit
far below this curve (Figure 1): the projector instability we report is
local flatness relative to the global fit, not a corollary of the power
law (§10). Second, the exponent itself is not the operative quantity: α
spans 0.38–1.55 across Steinmetz populations while the small-gap regime
holds everywhere (§2). Note for comparability: our spectra are computed
on raw spontaneous covariance; the α = 1.04 of Stringer et al. (2019b)
describes the cvPCA *signal* spectrum after per-cell z-scoring and
removal of the top 32 spontaneous components — different objects by
construction. cvPCA certifies reliable variance along directions fixed
from a training repeat and is blind to rotations within near-degenerate
blocks; it does not test the projector stability we measure, and its own
estimate degrades when signal and noise eigenvectors misalign (Pospisil
& Pillow 2025).

### The diagnostic needs a finite-size null (Figure 2)

Two small populations (66 and 43 units) initially survived robustness
sweeps at k = 10 (§2). They are artifacts of size: random 43- or
66-neuron subsets of the ~10k-neuron V1 populations — whose full spectra
are non-identifiable beyond k ≈ 3 — produce gaps ≥ 1.05 in 20–64% of
draws (§4). Gap statistics inflate at small n, and robustness across bin
widths does not protect against this (rebinned draws reuse the same
units). We therefore ship the flag with a size-matched subsampling null
(`gap_size_null`, §10): a small population's gap is evidence of
structure only if it beats the 95th percentile of size-matched draws
from a comparable smooth-spectrum population. In synthetic data with
planted rank-3 structure the corrected flag retains full power (§10).

### Containment under three guards (Figures 3, 4)

We report containment as *excess*: captured variance minus the rotation
null, with a Monte-Carlo z (the null's mean is exactly k/n for any
probe; only its spread depends on the probe, §3), alongside the
covariance-weighted null (§18).

A positive control fixes the scale. In mouse anterodorsal thalamus
(Peyrache, DANDI:000056; 65 units, 57% HD-tuned), split-half containment
within a continuous foraging block gives raw excess 0.54–0.76 (§14), and
the underlying structure is independently real: a linear decoder trained
on one half reads head direction in the other half to 16–19° median
error against a 69–81° chance floor (§14). Genuine containment of
genuine low-dimensional structure produces excesses above 0.5.

Against that benchmark, the tension datasets order themselves (raw
metric, k = 10): hippocampal maze-in-NREM-sleep (hc-11, 68 units)
0.55–0.59 and maze-in-awake-rest 0.56–0.61 (§8, §15); Steinmetz
task-in-spontaneous, pooled, 0.09–0.15 (0.04–0.33 across k and bin
widths, rising monotonically with bin width, §6, §9); VISp alone
0.28–0.36; Stringer V1 evoked-in-spontaneous 0.014–0.20 across three sessions and
k = 5–20 (§7, §22) — session 1, the lowest, is the one plotted in
Figures 3–4; the three-session range is quoted throughout — with z in
the thousands but magnitudes an order below the hippocampal raw values. For the
Stringer flagship numbers the k/n floor is 0.3–1.1% against measured
overlaps of 11–23% (their subspace analysis) — guard 1 changes nothing
there, which is what a well-behaved guard should do on a result that
never depended on the floor; our contribution to that corner is the
metric-robustness confirmation below.

The third guard reorders the rest. Standardizing each unit by its
reference-period s.d. (floored at its median) strongly attenuates every
cross-state containment: hc-11 maze-in-NREM falls to 0.04–0.19,
maze-in-awake-rest to 0.02–0.10, Steinmetz pooled to 0.00–0.05, and the
full-session HD split — which mixes wake and sleep — to ≈ 0 at k ≤ 10
(§12, §15). It leaves within-state containment essentially unchanged, in either
system tested: the foraging-block ring split retains 0.16–0.46 (z 24–41, §14),
replicating in two further HD animals (0.13–0.40, §20), and within-maze
splits retain 0.07–0.23 in both hc-11 rats (§17, §21); interleaved
60 s block splits exclude slow drift as the carrier in all of these
(§19–§21). And it does not qualitatively move the V1 corner: standardized
0.01–0.11 vs raw 0.01–0.20 across three sessions (§7, §12, §22). Soft and hard standardization barely differ (§12). The
covariance-weighted null corroborates independently: drawn from the
reference's own variance profile, it lands at 0.56–0.57 in hc-11
(uniform: 0.15), leaving weighted excesses of 0.13–0.23 — near the
z-scored values without any rescaling (§18). Stringer et al. (2019a)
themselves observed that their stimulus/spontaneous overlap concentrates
in a single dimension of population mean rate; our result generalizes
that observation across datasets, makes it quantitative under explicit
nulls, and adds the dissociation the rate account needs: the same
rescaling that kills cross-state containment *protects* within-state
containment (§14, §17), which pure rate-dynamics explanations do not
predict.

### The decomposition of the published disagreement

Under all three guards: (1) Near-orthogonality at scale is the robust
corner — at the chance floor in both metrics, immune to rescaling. (2)
The subspace operationalization of containment at classic scale would
carry a k/n floor of 0.10–0.30, an unstable projector beyond k ≈ 3–5,
and metric dependence — three exposures the classic papers' own
statistics do not have (their claims were occupancy- and
distribution-level, with rate-preserving nulls). Our measurements test
whether the classic *conclusion* survives in modern data under the
corrected subspace idiom: cross-state it largely does not (it resolves
to rate structure); within-state it does (§14, §17). (3) The
developmental-divergence corner uses further variants our guards apply
to individually: Avitan et al.'s matched-k design neutralizes k/n
*between* conditions but leaves the developmental trend exposed if
population size drifts with age — a cheap re-analysis we propose;
Trägenap et al.'s k = 20 carries no sensitivity analysis, and its
stability for ferret widefield spectra is untested; their
phase-randomized null is, however, stronger than a uniform rotation null
and is the direction subspace nulls should evolve.

## Discussion

The containment-versus-orthogonality debate has been conducted as if
"fraction of evoked variance in the spontaneous subspace" were a single
well-posed quantity. It is not: it has a nonzero floor, an often-
unstable reference projector, and a hidden metric parameter. Once those
are controlled, the disagreement largely dissolves — not because one
side was wrong, but because the sides were measuring different things at
different scales in different metrics, and the classic results were
never subspace claims to begin with.

On rates: the pattern-level version of guard 3 was argued for Berkes's
data by Okun et al. (2012) — population-rate dynamics plus single-cell
rates reproduce the spontaneous/evoked match — and contested (Fiser et
al. 2013). What we add is the subspace-level version at single-unit
scale, its interaction with guards 1–2, and, critically, its
two-sidedness: a guard that only destroyed signals would be a blunt
instrument, but this one discriminates — within-state attractor
containment survives it in two systems while cross-state containment
does not. The raster-marginals critique cannot make that distinction.

On metrics: there is no canonical inner product on neural state space.
Rate-weighted and standardized analyses answer different questions —
which patterns carry variance, versus which patterns are shared — and
the field's pipelines split exactly here, including between companion
papers of one lab published two months apart (mean-subtracted-only in
the Science orthogonality analysis; per-cell z-scoring in the Nature
spectrum analysis). Declaring the metric, and showing robustness across
it, should be as routine as reporting a null. Our arms cover raw and
standardized spike counts/deconvolved traces; binarized patterns (Avitan
et al.) and unit-normalized pixel patterns (Trägenap et al.) are further
metric choices we do not span.

Limitations. Session counts are thin outside Steinmetz (one hc-11
session, one Stringer stim/spont pair, one Peyrache session);
deconvolution and epoching multiverse axes are unswept; the zebrafish
corner is untouched; species span rests on one monkey dataset. The
within-state/cross-state contrast holds in two systems but one session
each, and state-homogeneous halves share slow drifts (arousal,
electrode) that state-matching cannot separate from computation-level
shared structure. The three guards are necessary corrections, not a
complete theory; metric-free alignment probes (decoding transfer, §14)
complement rather than replace them, and structure-matched nulls
(phase-randomized, raster-marginal) are the natural strengthening of
guard 1.

## Methods

**Boundary gap and flag.** σ_k/σ_{k+1} of the row-centered activity
matrix (singular values). The criterion is a projector-stability
criterion in the sense of Davis-Kahan/North: containment measures are
invariant to rotations within the top k, so only the boundary gap at k
matters. Flag threshold 1.05; below n ≈ 100 the flag is referred to
`gap_size_null`, the distribution of gaps over random size-matched
subsets of a large reference population (50 draws; median, q95, fraction
flagged). Analytic anchor: for σ_i ∝ i^{−α/2}, the boundary ratio at k
is ((k+1)/k)^{α/2}.

**Containment.** For reference R and probe P (rows = units, centered;
optionally standardized by reference-period s.d. floored at its median),
captured = ‖U_kᵀP‖²/‖P‖² with U_k the top-k left singular basis of R.
Uniform rotation null: mean captured variance over 50 random k-frames
(mean exactly k/n; the Monte Carlo estimates the spread → z). Excess =
captured − null. Covariance-weighted null (Elsayed et al. 2016 flavor):
random k-frames drawn as orthonormalized C^{1/2}-weighted Gaussian
frames from the reference covariance (§18). Every reported value carries
the reference's flag.

**Known-answer battery.** 15 tests with answers independent of the code
(planted subspaces, isotropic data, analytic power laws, the k/n
symmetry, null-spread asymmetries, size-null power and false-positive
behavior, weighted-null reductions). The battery corrected two of our
own premises before they shipped (§3, §10).

**Data.** Steinmetz et al. 2019 (figshare 9598406; 7 mice, 60
populations; good units `_phy_annotation ≥ 2`, regions from peak
channel; spontaneous vs trial epochs from released interval files; bins
10–100 ms). Stringer et al. 2019 spontaneous and stim/spont (janelia
figshare 6163622; deconvolved Fsp, frames ≈ 3 Hz; stimtpt split;
stim.resp trial responses; spectra on raw spontaneous covariance — see
Results for non-comparability with the published cvPCA signal spectrum).
Neural Latents DMFC_RSG (DANDI:000130). Peyrache et al. (DANDI:000056;
head direction from the two-LED angle; foraging block from smoothed LED
speed). Grosmark & Buzsáki hc-11 (DANDI:000044; PRE/Maze/POST epochs and
Non-REM/Awake state intervals from released tables; 100 ms bins). All
scripts and raw outputs in the repository; RESULTS.md is the
number-of-record.

## Figure captions

**Figure 1. The stability limit generalizes.** Boundary gap vs k:
Steinmetz median ± IQR (60 populations, 7 mice), monkey DMFC, two
~10k-neuron V1 sessions, the analytic pure α = 1 power law, and the 1.05
flag. All data series cross below the flag by k ≈ 5; the analytic curve
does not — measured spectra are locally flatter than their fits.

**Figure 2. The flag needs a finite-size null.** Gaps of random 43- and
66-neuron subsets of two non-identifiable ~10k-neuron V1 populations (50
draws each, both sessions pooled); percentages = draws crossing 1.05.
Diamonds: the full-population gaps the draws come from.

**Figure 3. Containment under the metric guard.** Excess over the
rotation null at k = 10, raw (blue) vs per-unit standardized (orange);
thin dumbbells = individual sessions/animals (11 total), thick = system
medians. Cross-state comparisons strongly attenuate; within-state interleaved
splits survive in five animals across two systems; the V1 corner stays
small in both metrics across three sessions.

**Figure 4. Raw capture against its chance floor.** Every containment
analysis in this study (11 sessions): raw captured variance vs its k/n
rotation null. Stringer V1 clusters near the chance line at tiny floors;
hippocampal/HD systems sit far above small floors; at classic (n, k) the
floor reaches 0.3–0.4.

## Red-team disposition

Resolved via notes/redteam.md (2026-08-22): classics' methods verified
from primary sources and the framing corrected (they never computed
subspace containment; cluster A); rotation-invariance objection fixed by
projector/boundary-gap wording; α-arithmetic reconciled via §10;
Pospisil & Pillow added as published corroboration; within-lab metric
split established; novelty repositioned (nulls adopted from the Elsayed
lineage; gap criterion from North/Davis-Kahan; our contribution = the
measurements and the three-guard application to this literature).
Remaining before submission: verify quotes against paywalled originals
(Elsayed 2016/2017, Okun 2012, Avitan & Stringer 2022, Trägenap
published Methods); implement the structure-matched (phase-randomized)
null variant; the Avitan K/N re-analysis (needs their data); decide a
binarized metric arm; reference list with DOIs.
