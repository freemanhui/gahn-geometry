# Plan — gahn-geometry (RD3)

Milestones with kill gates, in the parent project's format. Weeks are elastic;
gate order is not.

## M0 — Scaffold ✔ (2026-08-21)

Metrics with rotation nulls and identifiability flags; known-answer battery
(11 tests); NWB ingest; spectral-check script reproducing the DMFC finding.

## M1 — Generality of the identifiability limit ★ KILL GATE ✔ PASSED (2026-08-21)

Verdict landed between the first two rows: 21/23 Steinmetz populations (3
sessions/3 mice, 16 regions) and both Stringer spont sessions are robustly
non-identifiable beyond k ≈ 3–5; two small-n exceptions (Lederberg VISp,
Richards CA3, identifiable to k ≈ 10) upgrade the identifiability map to a
deliverable. Full numbers: `RESULTS.md` §2. First M2 side-check queued there:
subsample Stringer to n = 66 to test the small-n artifact hypothesis.

Run the spectral check on ≥2 further datasets spanning areas and species:
Steinmetz 2019 (mouse, 42 regions, figshare 9598406, 8.9 GB) and Stringer 2019
spontaneous (mouse V1, ~10k neurons, janelia.figshare 6163622, 12.7 GB).
Per dataset: α fit, gap table, robustness over bin width and unit subsampling.

| outcome | action |
|---|---|
| Gaps < 1.05 beyond k ≈ 3 in both, robustly | methods framing confirmed → M2 |
| Replicates in some areas/datasets only | still publishable — the *map* of where top-k is identifiable is itself the contribution; reframe M2 around it |
| Identifiable to k = 10–20 generally | **methods framing dies.** Revert to the plain re-analysis paper; record the negative in RESULTS.md |

Also required at M1: the factor check — identifiability must actually vary
across something (k, area, condition), or there is nothing to correct for.

## M2 — Corrected containment on the tension datasets

Spontaneous-vs-evoked containment with `metrics/containment.py` (excess + z,
never raw capture) on: Stringer spont/natural-images pair, Peyrache th-1
(HD ring — the positive control where containment should survive correction),
hc-11. Multiverse over preprocessing. Question: which published-style results
survive the null, and which were riding identifiability?

## M3 — The synthesis

The Luczak/Berkes vs Stringer/Avitan tension restated with corrected measures:
where containment holds, where it fails, and how much of the disagreement was
measurement. COSYNE abstract carved from whatever is solid by late October.

## M4 — Paper

eLife-shaped; methods section leads with the identifiability result. Red-team
pass against: Stringer 2019 (their own high-dimensionality argument), Luczak
2009, Berkes 2011, Avitan 2021, Trägenap 2025, Gao & Ganguli 2015 and
Jazayeri & Ostojic 2021 (the prior dimensionality-caution literature — the
novelty claim must be positioned against these two in particular).
