#!/usr/bin/env python
"""M1 generality check, Steinmetz 2019 arm (figshare 9598406).

Per session and per brain region (good units, region from the cluster's peak
channel): power-law fit of the covariance eigenspectrum and spectral gaps at
the k values published containment analyses use, with robustness over bin
width and unit subsampling. Same analysis as scripts/spectral_check.py ran on
DMFC; the format here is the Steinmetz npy/tsv layout, not NWB.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np

from geometry.metrics.nulls import IDENTIFIABILITY_GAP, spectral_gap

KS = (2, 3, 5, 10, 20)
BIN_WIDTHS = (0.01, 0.02, 0.05, 0.1)
MIN_UNITS = 40


def load_session(d: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Spike times, cluster ids, and per-good-cluster region labels."""
    ann = np.load(d / "clusters._phy_annotation.npy").ravel()
    peak = np.load(d / "clusters.peakChannel.npy").ravel().astype(int) - 1
    with open(d / "channels.brainLocation.tsv") as f:
        region = np.array([r["allen_ontology"] for r in csv.DictReader(f, delimiter="\t")])
    st = np.load(d / "spikes.times.npy").ravel()
    cl = np.load(d / "spikes.clusters.npy").ravel()
    labels = np.where(ann >= 2, region[peak], "_mua")
    return st, cl, labels


def count_matrix(
    st: np.ndarray, cl: np.ndarray, units: np.ndarray, bin_s: float
) -> np.ndarray:
    keep = np.isin(cl, units)
    st, cl = st[keep], cl[keep]
    bins = np.arange(st.min(), st.max(), bin_s)
    idx = {u: i for i, u in enumerate(units)}
    x = np.zeros((len(units), len(bins) - 1))
    t = np.searchsorted(bins, st) - 1
    ok = (t >= 0) & (t < len(bins) - 1)
    np.add.at(x, (np.array([idx[u] for u in cl[ok]]), t[ok]), 1.0)
    return x


def alpha_of(x: np.ndarray) -> float:
    x = x - x.mean(axis=1, keepdims=True)
    ev = np.sort(np.linalg.eigvalsh(np.cov(x)))[::-1]
    ev = ev[ev > 1e-12]
    i = np.arange(1, min(len(ev), 100) + 1)
    return float(-np.polyfit(np.log(i), np.log(ev[: len(i)]), 1)[0])


def report(x: np.ndarray, label: str) -> None:
    x = x - x.mean(axis=1, keepdims=True)  # gaps on centered counts, as in spectral_check
    print(f"\n{label}: {x.shape[0]} units, {x.shape[1]} bins, alpha = {alpha_of(x):.2f}")
    print(f"{'k':>4} {'gap':>8}  identifiable?")
    for k in KS:
        g = spectral_gap(x, k)
        flag = "yes" if g >= IDENTIFIABILITY_GAP else "NO"
        print(f"{k:>4} {g:>8.4f}  {flag}")


def robustness(
    st: np.ndarray, cl: np.ndarray, units: np.ndarray, label: str
) -> None:
    print(f"  robustness [{label}]")
    for b in BIN_WIDTHS:
        x = count_matrix(st, cl, units, b)
        x = x - x.mean(axis=1, keepdims=True)
        gaps = " ".join(f"g{k}={spectral_gap(x, k):.3f}" for k in (3, 5, 10))
        print(f"    bin={int(b * 1000):>3}ms  alpha={alpha_of(x):.2f}  {gaps}")
    rng = np.random.default_rng(0)
    for s in range(5):
        sub = rng.choice(units, size=len(units) // 2, replace=False)
        x = count_matrix(st, cl, sub, 0.02)
        x = x - x.mean(axis=1, keepdims=True)
        gaps = " ".join(f"g{k}={spectral_gap(x, k):.3f}" for k in (3, 5, 10))
        print(f"    half-units seed={s}  alpha={alpha_of(x):.2f}  {gaps}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("sessions", nargs="+", help="session directories")
    p.add_argument("--min-units", type=int, default=MIN_UNITS)
    args = p.parse_args()
    for d in map(Path, args.sessions):
        st, cl, labels = load_session(d)
        good = np.where(labels != "_mua")[0]
        print(f"\n=== {d.name}: {len(good)} good units ===")
        pooled = good[np.isin(labels[good], ["root"], invert=True)]
        x = count_matrix(st, cl, pooled, 0.02)
        report(x, f"{d.name} pooled(non-root)")
        robustness(st, cl, pooled, "pooled")
        for reg in sorted(set(labels[good]) - {"root"}):
            units = good[labels[good] == reg]
            if len(units) < args.min_units:
                continue
            x = count_matrix(st, cl, units, 0.02)
            report(x, f"{d.name} {reg}")
            robustness(st, cl, units, reg)


if __name__ == "__main__":
    main()
