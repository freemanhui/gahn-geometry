# gahn-geometry

RD3 of the GAHN programme: identifiability-aware geometry of neural population
activity, on public datasets. Sibling of `~/Coding/gahn` (RD1, complete), which
this project's methods and discipline are carried from.

## The question

Published analyses ask whether evoked activity is *contained in* the subspace of
spontaneous activity, and disagree (Luczak 2009 and Berkes 2011 pro-containment;
Stringer 2019 orthogonality; Avitan 2021 divergence). This project adds a prior
question those analyses skip: **is the top-k subspace those measures compare
even identifiable?** Neural covariance spectra follow a power law near α ≈ 1,
which makes the answer *no* past k ≈ 2–3 (first measurement in `RESULTS.md`).
The paper: are published containment measures inflated by identifiability, and
what do they show once corrected?

## Standing rules (paid for in the parent project; do not relearn them)

1. **No result is interpreted until its factor is shown to move something.**
   Three of six factors in RD1 were inert while producing clean nulls.
2. **Every subspace measure ships with a rotation null and an identifiability
   flag** (`metrics/nulls.py`, `metrics/containment.py`). Raw overlap confounds
   alignment with identifiability; uncorrected, it inflated RD1's headline 2×.
3. **`RESULTS.md` is written as evidence lands**, withdrawals visible. It is the
   authority for every number; the paper is written from it, never ahead of it.
4. **Known-answer tests before real data.** `tests/test_nulls.py` is the
   battery; it has already corrected one wrong premise of ours (the containment
   null's mean is k/n for *any* probe; only its spread depends on the probe).
5. **Preprocessing multiverse, not a single pipeline** — Stringer-orbit
   reviewers will check the orthogonality result carefully.

## State (2026-08-21, M1 session)

- Metrics + battery: done, 11 tests passing.
- First finding recorded: DMFC identifiability limit (see `RESULTS.md`).
- **M1 kill gate PASSED** (2026-08-21): the limit replicates on Steinmetz
  (3 sessions, 23 populations) and Stringer spont (2 sessions) — robustly
  non-identifiable beyond k ≈ 3–5, except small-n VISp/CA3 at k ≈ 10.
  Methods framing confirmed; the identifiability map is now a deliverable.
  `RESULTS.md` §2 is the authority; raw outputs in `results_m1_*.txt`.
  Caution: gaps must be computed on row-centered matrices (an uncentered
  first run gave a different exception list before being caught).
- Next milestone M2: corrected containment on the tension datasets, starting
  with the Stringer n = 66 subsample side-check queued in `RESULTS.md`.
- Venue intent: eLife (fee waiver) + NeurReps/UniReps workshop + COSYNE
  abstract. Dataset access details and venue logistics: see the parent repo's
  `GAHN-research-directives.md` §5–6 (all verified 2026-08).

## Practicals

Python 3.12 via uv (`.venv` exists). `data/` is gitignored; re-obtain via
`dandi download DANDI:000130` etc. Run the battery: `pytest -q`. Spectral
check: `python scripts/spectral_check.py <file.nwb>`.
