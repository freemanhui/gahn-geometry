#!/usr/bin/env python
"""Identifiability of neural population subspaces: the M1 generality check.

For each dataset: fit the covariance eigenspectrum power law, report spectral
gaps at the k values published containment analyses actually use, and flag
where the top-k subspace stops being identifiable.

First result (monkey DMFC, DANDI:000130, 54 units): alpha ~ 0.94-1.07 across
bin widths, gaps of 1.04 at k=5 and 1.02 at k=10 -- only the first 2-3
dimensions are identifiable. The M1 kill gate asks whether this replicates.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

from geometry.ingest.nwb import spike_count_matrix
from geometry.metrics.nulls import IDENTIFIABILITY_GAP, spectral_gap


def analyze(x: np.ndarray, label: str) -> None:
    x = x - x.mean(axis=1, keepdims=True)
    ev = np.sort(np.linalg.eigvalsh(np.cov(x)))[::-1]
    ev = ev[ev > 1e-12]
    i = np.arange(1, min(len(ev), 100) + 1)
    alpha = -np.polyfit(np.log(i), np.log(ev[: len(i)]), 1)[0]
    print(f"\n{label}: {x.shape[0]} units, {x.shape[1]} bins, alpha = {alpha:.2f}")
    print(f"{'k':>4} {'gap':>8}  identifiable?")
    for k in (2, 3, 5, 10, 20):
        g = spectral_gap(x, k)
        flag = "yes" if g >= IDENTIFIABILITY_GAP else "NO"
        print(f"{k:>4} {g:>8.4f}  {flag}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("nwb", nargs="+", help="NWB file(s)")
    p.add_argument("--bin", type=float, default=0.02)
    args = p.parse_args()
    for f in args.nwb:
        analyze(spike_count_matrix(f, args.bin), Path(f).stem)


if __name__ == "__main__":
    main()
