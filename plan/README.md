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

## M2 — Corrected containment on the tension datasets — first pass done (2026-08-21)

Measured (RESULTS.md §4–§9): Stringer stim/spont pair (near-orthogonality
survives, excess 0.03–0.07), Steinmetz task-in-spont ×3 sessions ×4 bin
widths (significant but small, pooled excess 0.04–0.33), hc-11 maze-in-NREM
(containment survives, excess 0.32–0.61, PRE ≈ POST), Peyrache HD ring as
positive control (excess 0.52–0.66), small-n false-positive rate of the
identifiability flag (20–64% below n ≈ 100). Mice 4–5 confirm both
patterns (§11); size-matched null shipped as `gap_size_null` (§10).
**The metric axis resolved into the third guard (§12–§15): z-scoring
kills state-mixing rate-anchored containment (incl. hc-11 even
awake-matched: → 0.02–0.10) but within-state ring containment survives
(0.16–0.46, §14), with decode-level ground truth (§13–§14). Recipe is now
three guards: rotation null, size-matched flag null, metric-robustness.**
Outstanding: deconvolution/epoching axes, mapping each published pipeline
onto the metric axis, more hc-11/Stringer/Peyrache sessions, Avitan
decision. M3 synthesis note updated to the three-guard structure;
paper/main.md skeleton tracks it.

Spontaneous-vs-evoked containment with `metrics/containment.py` (excess + z,
never raw capture) on: Stringer spont/natural-images pair, Peyrache th-1
(HD ring — the positive control where containment should survive correction),
hc-11. Multiverse over preprocessing. Question: which published-style results
survive the null, and which were riding identifiability?

## M3 — The synthesis — three-guard framing ratified (2026-08-22)

PI ratified the three-guard framing (chance floor / identifiability with
size-matched null / metric robustness) as the paper's structure.
`notes/m3_synthesis.md` holds the synthesis; `notes/cosyne_abstract.md`
the abstract draft.

The Luczak/Berkes vs Stringer/Avitan tension restated with corrected measures:
where containment holds, where it fails, and how much of the disagreement was
measurement. COSYNE abstract carved from whatever is solid by late October.

## M4 — Paper — full draft under three-guard framing (2026-08-22)

`paper/main.md` is a complete prose draft (abstract, intro, results,
discussion, methods, captions) with all four figures. Remaining before
submission: the red-team pass below, citation verification, within-state
hippocampal split (maze halves), and the M2 loose ends that survived
prioritization (published-pipeline → metric-axis mapping in particular).

eLife-shaped; methods section leads with the identifiability result. Red-team
pass against: Stringer 2019 (their own high-dimensionality argument), Luczak
2009, Berkes 2011, Avitan 2021, Trägenap 2025, Gao & Ganguli 2015 and
Jazayeri & Ostojic 2021 (the prior dimensionality-caution literature — the
novelty claim must be positioned against these two in particular).
