# Three guards for neural subspace claims

Code and evidence for **Three guards for subspace claims: chance, stability,
and metric in the spontaneous-activity debate**, accepted as a poster in the
NeurReps 2026 Extended Abstract Track (non-archival). Author: Freeman Hui.

The framework compares containment with a rotation null, screens spectral
boundary gaps, and compares raw with per-unit standardized activity.
`RESULTS.md` is the evidence authority, including corrections and limitations.
The work does not establish that a small boundary gap alone changes containment
or resolves the historical spontaneous/evoked-activity debate.

## Quick start

Install [uv](https://docs.astral.sh/uv/), then run from this repository:

```sh
bash reproduce.sh --tests
bash reproduce.sh --figures
```

These commands install the locked Python 3.12 environment and run the
known-answer tests. `--figures` additionally regenerates all four figures in
`paper/figs/` from the archived result tables and `smalln_draws.npz`; no neural
data download is required. Figure reproduction is not an independent rerun of
the underlying data analyses. Missing figure inputs cause an error.

## Paper and evidence

- `paper/neurreps/neurreps2026.tex`: workshop manuscript source.
- `paper/neurreps/neurreps2026.pdf`: archived anonymous submission PDF.
- `RESULTS.md`: measurements, provenance, caveats, and visible withdrawals.
- [`results/archived/`](results/archived/): archived analysis outputs cited by the results record.
- `src/geometry/metrics/`: containment, overlap, and null models.
- `tests/`: synthetic known-answer tests.
- `docs/reproduction.md`: dataset sources and analysis entry points.

The current de-anonymized PDF can be compiled from `paper/neurreps/` with
`pdflatex neurreps2026.tex`, `bibtex neurreps2026`, and two further pdflatex
passes. The AC-requested split-half projector analysis and threshold
sensitivity analysis remain outstanding; acceptance is not evidence that
those analyses have been completed.

## Interpretation and compatibility

Spectral and projector helpers row-center activity internally. All comparisons
require aligned neurons (rows). `gap_screen_passed` is the heuristic
`sigma_k / sigma_(k+1) >= 1.05` screen. It does **not** certify statistical
recoverability. For fewer than 100 neurons, `requires_size_matched_null` is
true: compare the observed gap with `gap_size_null(...)["q95"]` from an
appropriate comparable reference population. Passing that comparison still
does not replace direct projector-stability measurement.

`identifiable` is retained as a legacy alias of `gap_screen_passed` for
compatibility with archived analysis scripts. Historical output tables use
that older label. The rotation-null mean is analytically k/n; current
containment outputs estimate its mean and spread with seeded Monte Carlo,
so archived excesses use the sampled mean. Null-standardized z values measure
displacement from that rotation model, not conventional significance.

## Availability and reuse

Raw datasets stay outside Git in `data/`; use each dataset's own access and
reuse terms. No project license has yet been selected: availability alone
does not grant an open-source license. Third-party workshop template files
retain their own notices. The repository must be publicly accessible before
its link can serve readers of the manuscript.
