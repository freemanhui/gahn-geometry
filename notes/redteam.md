# Red-team pass (2026-08-22) — findings and required paper changes

Three research agents, one per paper cluster. Verbatim-condensed findings;
required edits tracked at the bottom. Sources marked (read) were fetched in
full; (excerpt) verified from search excerpts only.

## Cluster C: dimensionality-caution + prior art (COMPLETE)

**Gao & Ganguli 2015** (CON B 32:148; arXiv:1503.08779, read). Headline:
trial-averaged dimensionality is bounded by neuronal task complexity;
recording more neurons without richer tasks won't raise it. **Danger:
their Fig. 3C-D analyzes "subspace overlap" — recoverability of the true
subspace under subsampling/noise, with phase transitions.** So our
"orthogonal to them" positioning is too strong. True distinction: they
assume a spiked, well-gapped low-rank covariance and ask when sampling
prevents recovering it; we show measured spectra are near-flat at
published k, so the top-k basis is ill-defined even well-sampled. Cite
their Fig. 3D before a reviewer does.

**Jazayeri & Ostojic 2021** (CON B 70:113; arXiv:2107.04084, read).
Intrinsic vs embedding vs ambient dimensionality; estimators overestimate
under noise; they explicitly sidestep estimation. No treatment of basis
identifiability, gaps, or containment — genuinely orthogonal. **Fix: split
the attribution** — "estimates reflect task complexity and sampling" is
G&G; J&O's warning is definitional (linear embedding ≠ intrinsic) plus
overestimation under noise.

**Prior-art risk 1 (HIGH): rotation null is adopted, not invented.**
Elsayed et al. 2016 Nat Commun (alignment index; null = ~1000 random
d-dim bases **weighted by the data covariance** — deliberately stronger
than uniform, because uniform subspaces bias toward low-variance
directions and inflate apparent alignment) (excerpt). Elsayed &
Cunningham 2017 Nat Neurosci (CFR/TME surrogates) (excerpt); Gallego 2018
(TME nulls for principal angles) (excerpt). E[overlap] = k/n is classical.
**Required:** cite the lineage; justify the uniform k/n floor for the
containment question or ALSO report a covariance-weighted null; relocate
novelty to (i) the gap-spectrum identifiability measurement at published
k, (ii) first application of any such correction to the spont/evoked
containment literature ("no prior application found", not "none exists"),
(iii) the metric-robustness check.

**Prior-art risk 2 (MEDIUM): gap criterion is old.** North et al. 1982
(the "North rule of thumb", eigenvector mixing when spacing ~ sampling
error) and Davis-Kahan sin-theta are the canonical sources; Szwagier &
Pennec arXiv:2307.15348 ("curse of isotropy") argues near-equal
eigenvalues force reporting subspaces not components (read/excerpt). No
neuroscience paper found connecting power-law spectra to top-k basis
non-identifiability — that link appears open. **Required:** cite North +
Davis-Kahan; claim the measurement and the propagation, not the
mathematics.

**Prior-art risk 3 (HIGH for guard 3): the Berkes fight happened once at
pattern level.** Okun et al. 2012 J Neurosci: Berkes 2011's spont/evoked
match is reproducible from population-rate fluctuations + single-neuron
rate marginals (raster-marginals surrogates) (excerpt). Fiser/Berkes
reply: arXiv:1301.6554 (read). **Required:** cite the exchange; state how
the subspace-level, identifiability-aware, metric-robust version differs
and what it adds. Also: Avitan & Stringer 2022 Neuron review "Not so
spontaneous" (excerpt only) is the survey to position against.

## Cluster A: Luczak 2009 + Berkes 2011 pipelines (COMPLETE)

**Headline: neither classic uses top-k PCA subspaces. Guards 1–2 do not
apply to their actual statistics; guard 3 applies to the geometry/imagery,
not their significance tests. The paper's target must be the field's later
subspace OPERATIONALIZATION of their claims, not the classics themselves.**

**Luczak 2009** (Neuron 62:413, verified from publisher PDF, read).
40–100 sorted units/experiment, rat auditory + somatosensory, urethane
(spont = upstates) + 3 awake recordings. NO PCA anywhere; "subspace" in
the paper means sub-region of a point cloud. Actual statistics: (a)
nearest-neighbor Euclidean distance of evoked rate vectors to real vs
SHUFFLED spontaneous vectors — the shuffle preserves each cell's full
spike-count distribution, destroying correlations: a rate-marginal-
preserving null, i.e. prior art adjacent to our guard 3; (b) correlation-
matrix similarity (Pearson — effectively per-unit normalized) vs
cell-identity randomization; (c) volume fraction (det ratio; per-cell
variances cancel). 2D MDS is display only. What IS rate-dominated: the
raw-count Euclidean geometry and the "realm" containment imagery — and
the way the paper is cited. Threats: implying Luczak computed subspace
overlap is factually wrong and fatal with Harris-orbit reviewers; their
E_spont < E_shuf result survives our critique and is a different claim.

**Berkes 2011** (Science 331:83, verified vs author MS + full SOM, read).
16 MUA channels (one linear array, ferret V1 L2/3), awake, dark-vs-movie
interleaved same-state; measure = KL divergence between distributions of
2 ms binarized 16-bit words, Bayesian bias-corrected, and — critically —
claimed similarity only where aEA–SA divergence reaches a split-half
within-condition noise floor (their analog of a chance correction), with
factorized rate-preserving surrogates (their analog of a rate control)
and stimulus-class specificity controls. Guards 1–2 inapplicable (no
projection, no eigenbasis, 16 channels). Guard 3's teeth here are Okun et
al. 2012 (J Neurosci 32:17108, raster-marginals model reproduces the
similarity from single-cell rates + population-rate dynamics); the
defender's strongest card is Berkes's adult stimulus-class specificity.
Threats: calling Berkes a "containment measure inflated by k/n and basis
non-identifiability" is false on both counts; we cannot correct their
number, only test whether the Berkes-style conclusion survives in modern
large-scale data under corrected subspace measures.

**Cross-cutting verdict (adopt as the paper's stance):** the classics made
occupancy/distribution-level claims with appropriate nulls at small n; the
field compressed those into "evoked ⊂ top-k spontaneous subspace"; THAT
measure carries the uncorrected k/n floor, the non-identifiable basis
past k ≈ 3–5, and the metric dependence. Guard 3 then adds: even the
compressed subspace version's raw-metric signal is rate-anchored
(consistent with, and citing, Okun 2012 at the pattern level).

## Cluster B: Stringer 2019 ×2 + Avitan 2021 + Trägenap 2025 (pending)

## Required paper edits (running list)

1. Intro positioning paragraph: split G&G vs J&O attributions; soften
   "orthogonal" for G&G to "complementary and downstream" with the
   spiked-model vs measured-near-flat-gap distinction; cite their Fig. 3D.
2. Methods, rotation null: cite Elsayed 2016 / Elsayed & Cunningham 2017 /
   Gallego 2018 as lineage; justify uniform k/n for containment (the
   question is "how much probe variance does a random subspace catch",
   where uniform is the definitional chance) AND add a covariance-weighted
   null variant as a robustness analysis (TODO: implement, cheap).
3. Methods/intro, gap criterion: cite North 1982 + Davis-Kahan; novelty =
   measurement on neural covariance at published k + propagation.
4. Discussion: engage Okun 2012 / Fiser 2013; differentiate guard 3 from
   the raster-marginals critique (subspace-level, works within-state,
   two-sided: it also *protects* genuine within-state containment §14/§17).
5. Cite Avitan & Stringer 2022 review in the intro's framing of the
   disagreement.
6. **Reframe abstract + intro (cluster A):** never attribute subspace/PCA
   containment to Luczak or Berkes. Their claims were occupancy-level
   (nearest-neighbor vs rate-preserving shuffle) and distribution-level
   (KL vs noise floor + factorized surrogates) — with their own guards.
   Target = the field's subspace operationalization ("evoked ⊂ top-k
   spontaneous PCs", "X% of evoked variance in the spontaneous subspace")
   and any modern re-analysis in that idiom. Note explicitly that the
   classics' rate-preserving nulls anticipate guard 3 at pattern level,
   and cite Okun 2012 / Fiser 2013 as the published round of that fight.
7. Results §"decomposition": drop "containment-style claims at classic
   scale were triply exposed" phrasing — replace with "the subspace
   operationalization at classic scale would be triply exposed"; we
   measured that operationalization on modern data, not their data.
