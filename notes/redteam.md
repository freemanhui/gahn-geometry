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

## Cluster A: Luczak 2009 + Berkes 2011 pipelines (pending)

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
