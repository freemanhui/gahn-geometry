#!/usr/bin/env python
"""M2: corrected containment on Steinmetz sessions, task-evoked in spontaneous.

Reference = spike counts inside spontaneous.intervals (the published-style
"spontaneous subspace"); probe = counts inside trials.intervals (task/evoked
epochs). Pooled good non-root units per session, plus VISp alone where it has
>= 40 good units (the Stringer-orbit region). Everything reported through
metrics.containment.containment() -- rotation null, z, identifiability flag --
on row-centered matrices.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np

from geometry.metrics.containment import containment

KS = (2, 3, 5, 10, 20)
BIN_S = 0.02
MIN_UNITS = 40


def load_session(d: Path):
    ann = np.load(d / "clusters._phy_annotation.npy").ravel()
    peak = np.load(d / "clusters.peakChannel.npy").ravel().astype(int) - 1
    with open(d / "channels.brainLocation.tsv") as f:
        region = np.array([r["allen_ontology"] for r in csv.DictReader(f, delimiter="\t")])
    st = np.load(d / "spikes.times.npy").ravel()
    cl = np.load(d / "spikes.clusters.npy").ravel()
    labels = np.where(ann >= 2, region[peak], "_mua")
    return st, cl, labels


def interval_counts(st, cl, units, intervals, bin_s=BIN_S) -> np.ndarray:
    """(units x bins) counts concatenated over the given [start, stop] rows."""
    keep = np.isin(cl, units)
    st, cl = st[keep], cl[keep]
    idx = {u: i for i, u in enumerate(units)}
    cols = []
    for t0, t1 in intervals:
        bins = np.arange(t0, t1, bin_s)
        if len(bins) < 2:
            continue
        x = np.zeros((len(units), len(bins) - 1))
        m = (st >= t0) & (st < bins[-1])
        t = np.searchsorted(bins, st[m]) - 1
        np.add.at(x, (np.array([idx[u] for u in cl[m]], dtype=int), np.clip(t, 0, None)), 1.0)
        cols.append(x)
    x = np.concatenate(cols, axis=1)
    return x - x.mean(axis=1, keepdims=True)


def report(ref, probe, label) -> None:
    print(f"\n{label}: reference {ref.shape}, probe {probe.shape}")
    print(f"{'k':>4} {'captured':>9} {'null(k/n)':>10} {'excess':>8} {'z':>7} {'ref gap':>8}  identifiable?")
    for k in KS:
        c = containment(ref, probe, k)
        flag = "yes" if c["identifiable"] else "NO"
        print(f"{k:>4} {c['variance_captured']:>9.4f} {c['rotation_null']:>10.4f} "
              f"{c['excess']:>8.4f} {c['z']:>7.1f} {c['reference_gap']:>8.4f}  {flag}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("sessions", nargs="+")
    p.add_argument("--bin", type=float, default=BIN_S, help="bin width (s)")
    p.add_argument("--zscore", action="store_true",
                   help="z-score units by their spontaneous-period std")
    p.add_argument("--soft", action="store_true", help="floor per-unit std at its median (guards near-silent units)")
    args = p.parse_args()
    print(f"bin width: {args.bin * 1000:.0f} ms; zscore: {args.zscore}")
    for d in map(Path, args.sessions):
        st, cl, labels = load_session(d)
        spont = np.load(d / "spontaneous.intervals.npy")
        trials = np.load(d / "trials.intervals.npy")
        good = np.where((labels != "_mua") & (labels != "root"))[0]
        pops = {"pooled(non-root)": good}
        visp = np.where(labels == "VISp")[0]
        if len(visp) >= MIN_UNITS:
            pops["VISp"] = visp
        for name, units in pops.items():
            ref = interval_counts(st, cl, units, spont, args.bin)
            probe = interval_counts(st, cl, units, trials, args.bin)
            if args.zscore:
                sd = ref.std(axis=1, keepdims=True)
                sd[sd == 0] = 1.0
                ref, probe = ref / sd, probe / sd
            report(ref, probe, f"{d.name} {name}: task in spont")


if __name__ == "__main__":
    main()
