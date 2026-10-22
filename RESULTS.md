# Results — gahn-geometry

Running record, written as evidence lands. Withdrawn claims stay visible.

## 1. The identifiability limit of neural population subspaces (one dataset)

**2026-08-21 · monkey DMFC, Neural Latents `DMFC_RSG` (DANDI:000130), 54 units.**

Covariance eigenspectrum follows a power law, α ≈ 0.94–1.07 across bin widths
of 10–100 ms and across unit subsamples — matching Stringer et al.'s ~1.04 for
mouse V1. Resulting spectral gaps:

| k | σ_k/σ_{k+1} | identifiable? |
|---:|---:|---|
| 2 | 1.20 | yes |
| 3 | 1.05 | marginal |
| 5 | 1.04 | no |
| 10 | 1.02 | no |
| 20 | 1.02 | no |

Only the first 2–3 dimensions are identifiable; beyond that, top-k subspace
comparisons compare arbitrary bases. Published containment analyses routinely
use k = 10–20 or "80% variance".

**Limits:** one dataset, one area. Generality is M1's kill gate, not assumed.
And the precondition holding does not show any specific published result wrong —
that requires re-running those analyses with the rotation null (M2).

## 2. The identifiability limit generalizes (M1 kill gate: PASSED)

**2026-08-21 · Steinmetz 2019 (mouse, 3 sessions/3 mice, Neuropixels, figshare
9598406) and Stringer 2019 spontaneous (mouse V1, 2 sessions/2 mice, ~10k
neurons two-photon, janelia.figshare 6163622).** Scripts:
`scripts/m1_steinmetz.py`, `scripts/m1_stringer.py`; gaps on row-centered
count/activity matrices, as in the DMFC analysis.

**Steinmetz arm.** Sessions Cori_2016-12-14, Lederberg_2017-12-05,
Richards_2017-10-30; 23 populations = 3 pooled (598–979 good units) + 20
single regions with ≥ 40 good units (ACA, CA1, CA3, DG, LS, MD, MOs, OLF,
ORB, PL, SCm, SNr, SUB, TH, VISam, VISp), full-session span, primary bin
20 ms. Median spectral gap across populations:

| k | median σ_k/σ_{k+1} | populations ≥ 1.05 |
|---:|---:|---:|
| 2 | 1.112 | 15/23 |
| 3 | 1.092 | 18/23 |
| 5 | 1.042 | 11/23 |
| 10 | 1.022 | 3/23 |
| 20 | 1.017 | 1/23 |

Of the three k = 10 exceptions (Lederberg PL 1.052, Lederberg VISp 1.078,
Richards CA3 1.077), PL collapses under the robustness sweep (≥ 1.05 in
only 3 of 9 bin-width/subsampling configurations) — but **Lederberg VISp
(8/9) and Richards CA3 (7/9) survive it**. The same regions lead at k = 5
(Richards CA3 8/9, Cori CA3 and Lederberg VISp 6/9), where the other gaps
straddle the threshold (median 1.042) without robust survivors; at k = 20
there is one non-robust flicker (Cori VISp 1.052) and nothing else. So the
exceptions are not noise — visual cortex and hippocampal CA3 are
identifiable to k ≈ 10 in these sessions — but a finite-size caveat
applies: both survivors are small populations (66 and 43 units), gap
statistics inflate at small n, and the 10k-neuron Stringer V1 arm below
shows no such survival. Whether "V1/CA3 identifiable to k ≈ 10" is real
structure or small-n artifact is decidable (subsample Stringer to n = 66)
and is queued as the first M2 side-check.

Conversely, identifiability at k = 2–3 is *not* guaranteed: 5–8 of 23
populations fail even there (e.g. Richards SNr g2 = 1.035, g3 = 1.027).
The DMFC k ≈ 2–3 limit is an upper bound, not a floor.

**Stringer arm.** Deconvolved spontaneous activity (`Fsp`), frames as bins
(~3 Hz effective), robustness by 2×/4× frame pooling and neuron subsampling
(n = 1000/2500/5000, one draw each, plus half-population × 3 seeds); raw
output `results/archived/results_m1_stringer.txt`:

| session | neurons | α | g3 | g5 | g10 |
|---|---:|---:|---:|---:|---:|
| M161025_MP030_2016-11-20 | 10 164 | 0.60 | 1.133 | 1.050 | 1.034 |
| M160907_MP028_2016-09-26 | 9 392 | 0.73 | 1.180 | 1.033 | 1.078 |

Identifiable to k ≈ 3; beyond that gaps sit at 1.01–1.08 and every excursion
above 1.05 is non-robust — the second session's g10 = 1.078 drops below
threshold in 5 of 6 subsampling draws (1.005–1.067) and under 4× frame
pooling (1.035). Note α here is the raw spontaneous covariance
spectrum, flatter than the 1.04 Stringer et al. report — theirs is the
cvPCA *signal* spectrum for evoked responses; flatter only strengthens
non-identifiability.

**A refinement the replication forced.** α is far less universal than the
spectral-gap structure: it spans 0.48 (Richards MOs, 281 units pooled over a
large region) to 1.55 (Lederberg DG) across Steinmetz populations, yet the
gap collapse past k ≈ 3–5 holds everywhere. The honest generalization is
"neural covariance spectra are smooth", not "α ≈ 1"; the DMFC framing
over-indexed on the exponent.

**Factor check (required at M1):** identifiability does move — across k
(78% of populations identifiable at k = 3 vs 13% at k = 10), across region
within a session (Richards CA3 g5 = 1.158 vs Richards OLF g5 = 1.012), and
across bin width (gaps at k = 3–5 grow with 50–100 ms bins). There is real
variation to correct for; the flag is not a constant.

**Gate verdict: PASSED, between the gate's first two rows.** In 21 of 23
Steinmetz populations and both Stringer sessions, gaps fall below 1.05
beyond k ≈ 3–5 and stay there under the robustness sweep — nowhere near the
kill row (identifiable to k = 10–20 generally). Methods framing confirmed;
proceed to M2. The two robust exceptions (Lederberg VISp and Richards CA3 at
k ≈ 10, both small-n, pending the Stringer subsample check above) plus the
k ≤ 3 failures upgrade the "map of where top-k is identifiable" from
footnote to deliverable.

**Limits:** 3 of 39 Steinmetz sessions (the ones extracted locally); 2 of 9
Stringer spont sessions. Species span is mouse + monkey only via the DMFC
result. Full-session span, not condition-split — task vs spontaneous
epochs within Steinmetz is an M2 concern.

## 3. A corrected premise of our own (method note)

The containment null's **mean** is exactly k/n for *any* probe, by symmetry —
an early draft of the measure claimed it grows for low-dimensional probes, and
the known-answer battery proved that wrong before it shipped. What probe
low-dimensionality changes is the null's **spread**, which is why the measure
reports `null_std` and a z-score rather than an excess alone.

## 4. The M1 small-n survivors are consistent with finite-size inflation

**2026-08-21 · Stringer spont sessions, subsample check queued in §2.**
Script: `scripts/m2_smalln_check.py` (50 draws per size, seeds fixed).

Drawing random subsets of n = 43 and n = 66 neurons (the sizes of the two
M1 robust survivors, Richards CA3 and Lederberg VISp) from the 9–10k-neuron
Stringer V1 populations — where the full-population spectrum is *not*
identifiable beyond k ≈ 3 — produces gap ≥ 1.05:

| | k = 5 | k = 10 |
|---|---|---|
| n = 43 | 56–64% of draws (median gap 1.056–1.065) | 20–40% |
| n = 66 | 30–48% | 24–30% |

So at these population sizes the identifiability flag itself has a
20–64% false-positive rate against a size-matched null. The M1 survivors'
robustness across bin widths does not rescue them: rebinnings reuse the
same units, so a lucky draw stays lucky. **Verdict: "VISp/CA3 identifiable
to k ≈ 10" is not claimable from M1; the identifiability map must be built
against a size-matched null, not the raw 1.05 threshold.** This tightens,
not weakens, the methods contribution — even the diagnostic needs its own
null — and `IDENTIFIABILITY_GAP` as a bare constant is now known to be
insufficient below n ≈ 100. §2's gate verdict is unaffected (it never
rested on the survivors), but its "map upgraded to deliverable" now reads
"map with size-matched nulls".

## 5. Positive control: HD-ring containment survives correction

**2026-08-21 · Peyrache ADn, DANDI:000056, sub-Mouse32 ses-140820, 65 units,
9763 s.** Script: `scripts/m2_peyrache_control.py`; raw output
`results/archived/results_m2_peyrache.txt`. Premise verified before interpretation: 57% of
units are HD-tuned (median resultant vector length 0.42) — this is the ring.

Split-half containment (reference = one half's top-k subspace, probe = the
other half, 100 ms bins), both directions:

| k | captured | rotation null (k/n) | excess | z |
|---:|---:|---:|---:|---:|
| 2 | 0.55–0.57 | 0.028 | 0.52–0.54 | 40 |
| 5 | 0.69–0.70 | 0.080 | 0.61–0.62 | 23–25 |
| 10 | 0.80–0.82 | 0.157 | 0.64–0.66 | 20 |
| 20 | 0.84–0.89 | 0.305 | 0.53–0.59 | 13–15 |

This is what genuine containment looks like after correction: captured
variance far above the k/n floor at every k, z an order of magnitude beyond
anything a rotation null produces. Contrast is the point — the measure is
not structurally incapable of large excesses, so small excesses elsewhere
will be informative. Two caveats recorded: (1) this NWB conversion carries
no sleep epochs, so this is a split-half control (tests the measure), not
the wake-vs-sleep biology; other sessions/conversions may allow the latter.
(2) n = 65 is inside §4's small-n inflation zone and the identifiability
flag duly flickers (k = 3: NO one direction, yes the other) — the
conclusion here rides on z ≈ 13–41, not on the flag.

## 6. Steinmetz task-in-spont: significant, but far from containment

**2026-08-21 · Same three Steinmetz sessions; reference = counts inside
`spontaneous.intervals`, probe = counts inside `trials.intervals`, 20 ms
bins, pooled non-root good units + VISp where ≥ 40 units.** Script:
`scripts/m2_containment_steinmetz.py`; raw `results/archived/results_m2_containment_steinmetz.txt`.

| population (n) | k=5 captured / null / excess | k=20 captured / null / excess | z range |
|---|---|---|---|
| Cori pooled (716) | 0.09 / 0.007 / 0.087 | 0.24 / 0.028 / 0.210 | 218–411 |
| Lederberg pooled (598) | 0.07 / 0.008 / 0.062 | 0.18 / 0.034 / 0.151 | 168–222 |
| Richards pooled (979) | 0.05 / 0.005 / 0.041 | 0.17 / 0.021 / 0.152 | 121–368 |
| Cori VISp (178) | 0.24 / 0.028 / 0.217 | 0.53 / 0.113 / 0.414 | 77–91 |
| Lederberg VISp (66) | 0.34 / 0.076 / 0.263 | 0.59 / 0.302 / 0.291 | 15–29 |

Three readings, in order of confidence:

1. **Task activity is not orthogonal to the spontaneous subspace.** Excess
   is positive everywhere with z ≫ 0; a strict Stringer-style orthogonality
   account would predict captured ≈ null. It does not hold here.
2. **But it is nowhere near contained.** The §5 positive control put genuine
   containment at excess ≈ 0.52–0.66; pooled populations reach 0.03–0.21.
   Task activity mostly lives outside the spontaneous top-k span at every k
   published analyses use.
3. **Raw capture is exactly as misleading as the programme predicted.** A
   published-style report would say "53–59% of task variance lies in the
   top-20 spontaneous PCs of VISp"; 11–30 points of that is the k/n floor,
   and the reference gap is < 1.05 at almost every (population, k) — the
   basis being "captured against" is arbitrary there, so the raw number is
   not a statement about a recoverable subspace at all.

**Caveats:** VISp numbers inherit the §4 small-n inflation problem (66 and
178 units); the excess-vs-z distinction matters — z is huge because
null_std shrinks with n, so z ranks evidence, excess ranks effect size.
Preprocessing multiverse (bin width, epoching, deconvolution choices) not
yet run on this analysis — single-pipeline numbers, rule 5 debt.

## 7. Stringer V1 evoked-in-spont: near-orthogonality survives correction

**2026-08-21 · Stringer stim/spont paired session
stimspont_M170717_MP033_2017-08-25 (11 591 neurons; 7 104 spont frames as
reference; probes = 3 168 trial-evoked responses `stim.resp`, and the raw
9 420 stimulus-period frames).** Script: `scripts/m2_containment_stringer.py`;
raw `results/archived/results_m2_containment_stringer.txt`.

| probe | k=5 captured / excess | k=20 captured / excess | z |
|---|---|---|---|
| evoked (resp) | 0.030 / 0.030 | 0.075 / 0.073 | ~1200–2400 |
| stim frames | 0.026 / 0.025 | 0.065 / 0.064 | ~1200–2400 |

With ~11.6k neurons the k/n floor is negligible (0.02–0.2%), so raw capture
and excess coincide: **92–99% of evoked variance lies outside the
spontaneous top-k subspace at every k measured.** The excess is
overwhelmingly significant (null_std shrinks with n, so z explodes) yet
tiny as an effect — the mirror image of a containment claim.

**The emerging M2 gradient** (excess at k = 5–20, all after identical
correction): HD ring 0.52–0.66 ≫ Steinmetz task-in-spont pooled 0.04–0.21 >
Stringer V1 evoked-in-spont 0.03–0.07. On corrected measures the tension
datasets do not disagree about a shared quantity — they sit at genuinely
different points on a containment axis. Provisional M3 reading: Stringer
2019's orthogonality was never riding identifiability (huge n keeps the
floor tiny); containment-style claims with tens of units and k = 10–20 are
the ones the k/n floor and non-identifiable references can inflate.

**Caveats:** one session, one pipeline (rule 5 debt: no deconvolution/
z-scoring/pooling multiverse yet); spont reference not identifiable past
k ≈ 5 here, so per-k numbers past that compare against an arbitrary basis —
the z-vs-null statement survives (rotation null is basis-free), the exact
captured fractions do not.

## 8. hc-11 maze-in-sleep: hippocampal containment survives correction

**2026-08-21 · Grosmark & Buzsáki hc-11, DANDI:000044, sub-Buddy
ses-06272013, 68 units.** Reference = Non-REM counts within PRE (5953 s) or
POST (2012 s) epoch; probe = maze-run counts (2328 s); 100 ms bins. Script:
`scripts/m2_containment_hc11.py`; raw `results/archived/results_m2_hc11.txt`.

| reference | k=5 captured / excess | k=20 captured / excess | z |
|---|---|---|---|
| PRE NREM | 0.51 / 0.43 | 0.90 / 0.61 | 26–50 |
| POST NREM | 0.48 / 0.40 | 0.84 / 0.54 | 23–41 |

Maze activity genuinely lives in the sleep subspace: excess 0.32–0.61 is in
the same range as the §5 HD-ring positive control (0.52–0.66), an order of
magnitude above Steinmetz task-in-spont (pooled 0.03–0.21) and Stringer V1
evoked-in-spont (0.03–0.07). Two further readings: (1) **PRE ≈ POST** — the
containment is not (mostly) experience-written; the sleep subspace that
contains maze activity exists before the maze, Berkes/Luczak-flavored
preexisting structure rather than replay-specific. (2) The **M2 gradient is
now area-shaped**: hippocampus contains, V1 at scale does not, mixed
Neuropixels populations sit in between. Provisionally, the published
disagreement tracks brain area and population scale, not merely measurement
— but the k = 10–20 *raw capture* numbers remain inflated everywhere the
reference gap is < 1.05 (here: k ≥ 10 mostly), so the published magnitudes
still need correction even where the qualitative claim survives.

**Caveats:** one session, 68 units (§4 small-n zone — though excess here is
too large to be flag artifact), single pipeline (rule 5 debt), no
cell-type split yet (pyramidal vs interneuron), REM not analyzed.

## 9. Multiverse, first axis: bin width moves magnitudes, not conclusions

**2026-08-21 · Steinmetz task-in-spont at 10/20/50/100 ms.** Raw outputs:
`results/archived/results_m2_containment_steinmetz_bin*.txt` (20 ms in the §6 file).

Excess rises monotonically with bin width in every population (coarser bins
weight slow shared fluctuations): e.g. Cori pooled k = 20 excess 0.18 →
0.21 → 0.28 → 0.33 across 10 → 100 ms; Lederberg VISp k = 20 is flattest
(0.29 → 0.33). Orderings are bin-stable — pooled ≪ VISp at every width, z
never dips below ~10. Two consequences for the synthesis:

1. **Cross-dataset comparisons must be bin-matched.** §8's gradient quoted
   hc-11 and the HD ring at 100 ms against Steinmetz at 20 ms. At matched
   100 ms: HD ring 0.53–0.66, hc-11 0.54–0.61, Cori VISp 0.31–0.49,
   Steinmetz pooled 0.06–0.33, Stringer V1 (≈330 ms frames) 0.03–0.07.
   The hippocampus-vs-pooled-neocortex gap survives matching; **VISp alone
   at coarse bins is genuinely intermediate**, not clearly on the "no
   containment" side — §8's "V1 does not contain" is a statement about the
   10k-neuron two-photon scale, and softens for 66–178-unit ephys VISp.
2. Bin width is a real factor (rule 1: it moves the measure), so the paper
   must report containment as a function of bin width, not at one choice.

## 10. Method notes: size-matched flag null shipped; a framing correction

**2026-08-21.** `gap_size_null()` added to `metrics/nulls.py` (battery: 13
tests passing) — the §4 finding promoted from script-level observation to
shipped measure: compare a small population's gap to the size-matched q95,
not to the bare 1.05 constant.

Writing its known-answer test corrected our own framing: a **pure** α = 1
power law has an *analytic* gap of ((k+1)/k)^(α/2) = 1.095 at k = 5 —
above the flag. The measured non-identifiability at k = 5 (gaps 1.01–1.04,
§1–§2) therefore comes from real spectra being **locally flatter than their
fitted power law**, not from the power law itself. §1's "power law near
α ≈ 1 makes the answer no past k ≈ 2–3" should read "measured spectra are
locally smoother than their global power-law fit, which makes the answer
no"; the α narrative was already demoted in §2 and this finishes the job.

## 11. Expansion to mice 4–5: both M1 and M2 patterns hold

**2026-08-21 · Steinmetz sessions Forssmann_2017-11-01 (1769 good units,
3 probes) and Moniz_2017-05-15 (582 good units).** Raw outputs:
`results/archived/results_m1_steinmetz_expansion.txt`, `results/archived/results_m2_containment_steinmetz_expansion.txt`.

Spectral: 18 further populations (2 pooled + 16 regions ≥ 40 units, incl.
new regions APN, LGd, LSr, VISa, VISpm, VPL). At k = 10: **1/18 ≥ 1.05**
(Moniz VISpm, 68 units, 1.136 — fails at k = 5 while passing k = 10, drops
to 1.011–1.021 on all five half-unit seeds and below 1.06 at 50–100 ms:
a §4-grade small-n flicker, not a survivor). At k = 20: two isolated
flickers that fail at k = 5–10 (spectrum noise). At k = 5: 5/18 above,
same marginal band as §2. *(Correction 2026-08-22: this section originally
read "16 populations, 0/16 at k = 10" — a truncated summary missed two
Moniz populations including the VISpm flicker; counts fixed against the
raw file.)* One genuinely new datum:
**Forssmann pooled (1769 units) has g5 = 1.28** — a population large enough
to rule out §4-style size inflation, identifiable at k = 5, likely because
pooling three probes across distant structures creates real coarse
cluster structure. The identifiability boundary stays at k ≈ 3–5; the M1
verdict is unchanged at five mice.

Containment (task-in-spont, 20 ms): Forssmann pooled excess 0.06–0.11,
Moniz pooled 0.14–0.30 — inside the §6/§9 neocortical band, an order below
the hippocampal/HD systems. Five mice, same picture.

## 12. The multiverse's second axis lands hard: containment is metric-dependent

**2026-08-21 · All containment testbeds re-run with per-unit z-scoring by
reference-period std (hard, and "soft" with std floored at its median to
protect near-silent units).** Raw outputs: `results/archived/results_m2_*zscore*.txt`.

| system | raw excess (§5–§9) | z-scored excess (soft) |
|---|---|---|
| HD ring split-half | 0.52–0.66 | **−0.01–0.12** |
| hc-11 maze-in-NREM | 0.32–0.61 | 0.04–0.19 (z 2–11) |
| Steinmetz pooled | 0.04–0.33 | 0.00–0.05 (hard; z 0.1–96) |
| Steinmetz VISp | 0.18–0.49 | ≈ 0 (z −1.1 to 3.0, hard) |

Soft vs hard barely differs, so the collapse is not a noise-amplification
artifact. The reading we defend: **containment in a top-k covariance
subspace is not invariant to per-unit rescaling, and the raw-count version
is dominated by stable firing-rate structure** — high-rate units anchor the
spontaneous top-k directions and also carry the task/probe variance, so
"containment" largely restates rate stability. Equalize scale and the
shared-geometry claim mostly evaporates everywhere, including the positive
control at k ≤ 10 (its structure partially re-emerges at k = 20 under hard
z-scoring: excess 0.34–0.43, z 10–12 — correlation-space ring structure is
spread over more dimensions).

Consequences, in order:
1. The §8/§9 "area gradient" is a **raw-metric statement**. It survives as
   "hippocampal rate-and-correlation structure is far more stable across
   states than neocortical", not as metric-free subspace containment.
2. The published question is under-specified without a declared metric;
   sides of the literature differ in preprocessing (rate-normalization
   practices), which plausibly explains part of the disagreement — a
   testable claim for M3 (map each paper's pipeline onto this axis).
3. Stringer-style near-orthogonality is the robust corner: already ≈ 0 in
   the raw metric, it cannot be un-collapsed by rescaling.
4. §5's "this is what genuine containment looks like" needs a caveat: it is
   what genuine containment looks like **in the rate-weighted metric**.

Not yet done: Stringer pair z-scored (its excess is already ≈ 0), REM and
cell-type splits, and the decode-level check (ring decodability across
halves survives any diagonal rescaling — the structure is real; it is the
top-k-subspace formalization that is metric-bound).

## 13. The decode check did not rescue the ring claim (withdrawal-grade note)

**2026-08-22 · Peyrache sub-Mouse32 ses-140820, linear cos/sin decoder,
100 ms bins.** Script: `scripts/m2_ring_decode.py` + inline diagnostics;
raw `results/archived/results_m2_ring_decode.txt`.

§12 closed by asserting the ring structure is "real, metric-free, decodable
across halves". Measured: **within-half** HD decoding works (median abs
error 11–27°), but **cross-half** generalization is near chance (49–62° vs
shuffle 65–78°), and restricting to moving bins does not fix it. Diagnosis
so far: heavily skewed HD occupancy (resultant 0.77 in half 1), ~half the
session immobile, and the split likely straddles wake/sleep blocks in which
tracked HD decouples from the internal ring. Cannot currently distinguish
"session structure artifact" from genuine cross-half instability of the
rate-to-HD mapping.

Two consequences recorded:
1. **§12's closing sentence is downgraded from claim to hypothesis.** The
   metric-bound-formalization story stands on the §12 measurements alone;
   the "but decoding survives" support is not yet earned. Follow-up: a
   session with explicit wake epoch labels (other DANDI:000056 sessions),
   decode within wake only.
2. **§5 inherits a caveat.** The positive control's split-half containment
   used these same halves; if the fine HD mapping does not generalize
   across them, the large raw-metric excess in §5 was carried by stable
   rate/coactivation structure rather than by a stable ring embedding —
   fully consistent with §12's collapse under z-scoring. The "what genuine
   containment looks like" benchmark is therefore itself a rate-weighted
   benchmark, which sharpens rather than contradicts the §12 conclusion.

## 14. Positive control restored — and the metric story sharpened

**2026-08-22 · Peyrache ses-140820, restricted to the contiguous foraging
block (4800–7200 s, identified from smoothed LED speed; the session
alternates quiescent and active blocks and the §5/§13 halves mixed them).**
Inline analysis on `scripts/m2_ring_decode.py` machinery.

Within-wake, split-half (1200 s each):

- **Decoding generalizes**: cross-half median error 15.6–19.1° vs chance
  69–81°. §13's near-chance result was session structure, as hypothesized —
  the ring is real and temporally stable in wake. §13 stays recorded; its
  hypothesis is now confirmed and its downgrade of §12's closing sentence
  is reversed for wake data specifically.
- **Containment survives the metric change when the state is homogeneous**:
  raw excess 0.54–0.76; z-scored-soft excess 0.16–0.46 (z 24–41) — reduced
  but decisively nonzero, unlike every state-mixing comparison, which
  collapsed (§12).

The sharpened conclusion: **the z-scoring axis does not kill containment
per se — it kills rate-anchored pseudo-containment from state mixing.**
When reference and probe share a behavioral state and a genuine low-D
structure, excess survives per-unit rescaling; when the raw-metric excess
was carried by stable firing-rate hierarchy across states (full-session HD
split §5, maze-vs-sleep hc-11 §8, task-vs-spont Steinmetz §6), it
evaporates. The corrected recipe therefore has three guards: rotation null
(chance floor), identifiability flag with size-matched null (basis
recoverability), and **metric-robustness check (raw vs z-scored excess)** —
the third being the discriminator between shared geometry and shared rate
hierarchy. hc-11's small surviving z-scored excess (0.04–0.19, §12) now
reads as: mostly rate hierarchy, a residue of possibly-real shared
structure; the wake-only version of that analysis (maze vs awake-rest) is
the natural follow-up.

## 15. hc-11 under all guards: rate hierarchy with a small residue

**2026-08-22 · Maze vs Awake-state rest (states table ∩ PRE/POST epochs),
same pipeline as §8/§12.** Raw output `results/archived/results_m2_hc11_awake.txt`.

Awake-vs-awake removes the sleep/wake state confound, yet the picture
matches §12, not §14: raw excess 0.30–0.61, z-scored-soft excess only
0.02–0.10 (z 1.8–11.9, mostly significant). Contrast the HD ring's
within-state split (§14: z-scored 0.16–0.46). Home-cage rest vs maze
running still differ in behavioral state, so this is not a §14-grade
homogeneous split — but as the best state-matching this session allows,
the verdict for hippocampal maze-in-rest containment after all three
guards: **predominantly firing-rate hierarchy, with a small,
statistically solid residue of shared structure (excess ≈ 0.02–0.10).**
For the synthesis: Berkes/Luczak-style rate-weighted claims would read
this session as strong containment (raw 0.3–0.6); the metric-robust
shared-geometry content is an order of magnitude smaller.

## 16. Mice 6–7: seventh mouse, same three answers

**2026-08-22 · Steinmetz Hench_2017-06-15 (1153 good units) and
Tatum_2017-12-06 (789), 19 further populations (new regions ILA, LD, LP,
PO, RSP, TT).** Raw outputs: `results/archived/results_m1_steinmetz_mice67*.txt`,
`results/archived/results_m2_containment_steinmetz_mice67*.txt`.

Spectral: five marginal excursions at k = 10–20 (1.058–1.087, each failing
at the neighboring k), none robust-looking; boundary k ≈ 3–5 at seven mice
and 60 Steinmetz populations (23 + 18 + 19; §11 count corrected). Raw task-in-spont: pooled excess 0.04–0.13,
VISp 0.29–0.43 — in-band. Z-scored: 0.01–0.06 — the guard-3 collapse
reproduces in both new mice. The M1/M2 conclusions are stable; further
Steinmetz sessions are confirmatory-only and deprioritized.

## 17. Within-maze split-half: hippocampal containment survives guard 3 in-state

**2026-08-22 · hc-11 sub-Buddy, MazeEpoch split into 1164 s halves, 100 ms
bins, both directions, raw and soft-z.** Raw output
`results/archived/results_m2_hc11_mazehalves.txt`.

| metric | k=2 | k=5 | k=10 |
|---|---|---|---|
| raw excess | 0.33–0.39 | 0.46–0.50 | 0.57–0.59 |
| soft-z excess | 0.07 | 0.09–0.13 | 0.12–0.19 |

The prediction from §14 holds in hippocampus proper: when reference and
probe share a behavioral state, containment survives per-unit rescaling
(soft-z z-scores 5–23), an order above the same session's cross-state
soft-z values (0.02–0.10, §15) though below the HD ring's 0.16–0.46
(§14). The within-state/cross-state contrast is now shown in two systems,
closing the limitation flagged in the paper draft. Caveat: same 68 units,
single session; the two halves share slow drifts (arousal, electrode),
which state-homogeneity cannot distinguish from computation-level shared
structure — noted in the paper's discussion.

## 18. Covariance-weighted null (red-team edit): converges with guard 3

**2026-08-22 · `covariance_weighted_frames` added to `metrics/nulls.py`
(Elsayed et al. 2016-style: random k-frames oriented by the reference
covariance; battery now 15 tests). Raw output
`results/archived/results_m2_covweighted_null.txt`.** Motivated by the red-team finding
that the uniform rotation null is adopted prior art (Elsayed lineage) and
that a covariance-weighted variant is the field's stricter baseline.

| comparison | captured | uniform null | weighted null | excess_u | excess_w |
|---|---:|---:|---:|---:|---:|
| hc-11 maze in NREM(PRE), k=10 | 0.73 | 0.15 | 0.56 ± 0.03 | 0.59 | 0.17 |
| hc-11 maze h1→h2, k=10 | 0.73 | 0.15 | 0.57 ± 0.03 | 0.59 | 0.17 |
| Cori pooled task-in-spont, k=10 | 0.17 | 0.014 | 0.052 | 0.151 | 0.113 |

Reading: the weighted null **independently corroborates guard 3 by a
different mechanism** — null subspaces drawn from the reference's own
variance profile already capture most of a probe that shares its
firing-rate hierarchy, so the weighted excess (0.13–0.23 in hc-11) lands
near the z-scored excess (0.07–0.19, §15/§17) without any rescaling.
Convention going forward: uniform k/n stays as the *definitional* chance
floor (the published question is "how much would any subspace capture");
the weighted null is reported alongside as the stricter field-standard
baseline. Within-state vs cross-state separation narrows under the
weighted null (0.17–0.23 vs 0.13–0.17 at these k), consistent with the
weighted null absorbing rate structure that the cross-state comparisons
were riding.

## 19. Interleaved-block splits: the slow-drift account is excluded (>60 s)

**2026-08-22 · Same two within-state testbeds, reference/probe now
interleaved 60 s blocks (odd vs even) instead of contiguous halves, both
directions, raw + soft-z.** Script: `scripts/m2_interleaved_splits.py`;
raw `results/archived/results_m2_interleaved.txt`. Motivation: §14/§17's caveat that
contiguous halves share slow drifts (arousal, electrode) that
state-matching cannot separate from shared computation.

| testbed | soft-z excess (contiguous, §14/§17) | soft-z excess (interleaved) |
|---|---|---|
| Peyrache foraging ring (65 u) | 0.16–0.46 | 0.12–0.52 (z 19–44) |
| hc-11 within-maze (68 u) | 0.07–0.19 | 0.11–0.23 (z 32–41) |

Any drift slower than a minute now contributes equally to reference and
probe; within-state containment survives unchanged (slightly stronger,
as expected when drift-induced mismatch between halves is removed). The
§14/§17 conclusion is no longer attributable to slow nonstationarity at
the > 60 s scale; sub-minute drift remains formally possible and is the
residual caveat. Note the Peyrache foraging block here is auto-detected
from LED speed (4940–5368 s, 8 blocks) — shorter than §14's manual
4800–7200 s window; the interleaving, not the window, is the point.

## 20. Session expansion I: within-state survival replicates in 3 HD animals

**2026-08-22 · Peyrache sub-Mouse24 ses-131213 (22 units, 91% HD-tuned,
median resultant 0.67) and sub-Mouse20 ses-130514 (17 units, 29% tuned).**
Raw outputs `results/archived/results_m2_peyrache_M2{0,4}*.txt`,
`results/archived/results_m2_interleaved_peyrache_new.txt`.

Soft-z split-half excess: Mouse24 0.17–0.29 (z 3.3–8.0), interleaved
k = 10: 0.32 (z 16). Mouse20 0.13–0.38, interleaved k = 10: 0.40 (z 12).
Within-state guard-3 survival now holds in **three animals** (with
Mouse32, §14/§19). Caveat these populations are tiny: at n = 17–22 the
k = 10 floor is 0.44–0.59 (captured 0.72–0.99 rides mostly on the floor),
so the k ≤ 5 numbers carry the claim; and per §4 the identifiability
flags at this n are referred to size-matched nulls, not the bare
threshold. Mouse20's weak tuning (29%) with surviving excess suggests
the surviving structure is not exclusively the HD ring — consistent with
ADn carrying additional slow within-state dynamics.

## 21. Session expansion II: hc-11 pattern replicates in a second rat

**2026-08-22 · Grosmark & Buzsáki sub-Gatsby ses-08022013, 80 units;
same pipelines as §8/§12/§17/§19.** Raw outputs
`results/archived/results_m2_hc11_gatsby*.txt`, `results/archived/results_m2_interleaved_gatsby.txt`.

- Cross-state (maze in NREM, PRE and POST): raw excess 0.51–0.59 →
  soft-z 0.09–0.12 (z 15–17). The collapse replicates; residue slightly
  above Buddy's (0.04–0.19 across variants), same order.
- PRE ≈ POST again (raw 0.51 vs 0.55 at k = 5).
- Within-maze interleaved blocks: raw 0.66, soft-z 0.21–0.22 (z 38–39) —
  within-state survival replicates.

Standing counts: cross-state collapse in 2 rats (hc-11) + 5 mice
(Steinmetz) + 1 mixed-state HD session; within-state guard-3 survival in
2 rats (hc-11 maze) + 3 mice (HD ring). Stringer pair replication still
running.

## 22. Session expansion III: the V1 corner replicates qualitatively, with a wider range than session 1 suggested

**2026-08-22 · Stringer stimspont sessions M170714_MP032 (13 101 neurons)
and M170604_MP031 (12 060 neurons), same pipelines as §7/§12.** Raw
outputs `results/archived/results_m2_containment_stimspont_M170*.txt`.

Evoked(resp)-in-spont excess, k = 5–20:

| session | raw | soft-z |
|---|---|---|
| M170717 (§7, first) | 0.014–0.073 | 0.010–0.035 |
| M170714 | 0.123–0.174 | 0.062–0.089 |
| M170604 | 0.143–0.198 | 0.081–0.113 |

Three-session picture: raw 0.01–0.20, soft-z 0.01–0.11. The qualitative
decomposition stands — V1 evoked-in-spont stays an order below the
hippocampal raw values (0.51–0.61) and far below the within-state
benchmark, in both metrics, with z in the thousands (never strictly
orthogonal). But **"excess ≈ 0 / sits on the chance line" was a
first-session statement**: sessions 2–3 run 3–4× higher, and the paper
must quote the range, not the minimum. Fig. 3/4's Stringer points
(session 1) need a range annotation or all three sessions plotted.
Also noted: M170604's spont reference has gaps 1.06–1.07 at k = 5–10
(large-n, so not §4-type inflation) — flagged for the identifiability
map; not yet robustness-swept.

## 23. Corrections from an external editorial review (visible per rule 3)

**2026-08-22.** An external editorial pass on the NeurReps abstract found
five substantive issues; all are now fixed across the abstract,
`paper/main.md`, and `notes/redteam.md`:

1. **Arithmetic error (ours, propagated from the red-team cluster B
   note):** the pure-power-law crossing used ((k+1)/k)^α instead of
   ((k+1)/k)^{α/2}. Correct values: gap 1.099 at k = 5 for α = 1.04,
   crossing 1.05 at k ≈ 11 (not 21). §10's formula was always right; the
   prose claim built on the wrong exponent was not. Qualitative point
   unchanged (measured boundary k ≈ 3–5 ≪ 11).
2. **α range:** with 60 populations the minimum is 0.38 (Hench ACA), not
   the 0.48 of the first 23 populations; all "0.48–1.55" replaced.
3. **§4 percentages re-estimated at 500 draws** (was 50):
   per-session 22–68% of draws ≥ 1.05 at n = 43–66, k = 5–10
   (`results/archived/results_m2_smalln_check_500.txt`); fig 2 regenerated.
4. **Claim-language calibration:** "collapses" → "strongly attenuates"
   (residues reach 0.19); "identifiability" → heuristic boundary-gap
   stability screen (a small gap does not preclude asymptotic
   recoverability — Davis–Kahan does not justify a universal 1.05
   cutoff); "attractor containment" → "metric-robust within-state
   containment" (decoding backs the ring reading only in Mouse32;
   Mouse20 is 29% tuned); interleaved splits "balance sub-minute drift"
   rather than "exclude slow drift" (a shared slow latent survives
   interleaving); z described as rotation-null standardized scores.
5. **Reference fixes:** Elsayed & Cunningham 2017 = "an *expected*
   byproduct"; Pospisil & Pillow title/issue completed and attribution
   narrowed; Trägenap 2025 uses a 75%-variance leading-PC criterion, not
   fixed k = 20; Okun et al. 2013 reply added to the Okun/Fiser exchange
   citations; figure counts corrected (15 unique sessions; fig 3 now one
   averaged point per session).

Follow-ups this creates: direct projector-stability measurement
(split-half principal angles under autocorrelation-preserving nulls) and
detrending/phase-randomized drift controls are now explicitly promised
as planned work.
## Software maintenance (2026-10-22)

Public-release preparation adds a locked Python environment, documentation,
CI configuration, and explicit heuristic stability-screen fields. The legacy
`identifiable` output is retained for compatibility; it does not certify
recoverability. `requires_size_matched_null` reports the small-population
caveat. `spectral_gap` and `top_subspace` now row-center internally, matching
the standing preprocessing convention. Known-answer tests verify invariance
to constant per-neuron offsets. The expanded battery passes 18 tests.
All four figures regenerate from archived result inputs. This verifies the
software paths, not a new analysis of neural data; historical measurements
below have not been rerun or revised. Direct split-half projector stability
and the AC-requested threshold-sensitivity analysis remain outstanding.
