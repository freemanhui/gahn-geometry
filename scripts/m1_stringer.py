#!/usr/bin/env python
"""M1 generality check, Stringer 2019 spontaneous arm (janelia.figshare 6163622).

Fsp is deconvolved activity (neurons x frames, ~10k neurons, ~3 Hz effective
frame rate per neuron). Frames play the role of time bins; robustness over
"bin width" is temporal pooling of 1/2/4 frames, plus neuron subsampling.
Gaps are singular-value ratios of the centered matrix, computed via the
covariance eigenspectrum (the N x N side is the tractable one at this scale);
sigma_k/sigma_{k+1} = sqrt(lambda_k/lambda_{k+1}).
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from scipy.io import loadmat

from geometry.metrics.nulls import IDENTIFIABILITY_GAP

KS = (2, 3, 5, 10, 20)


def sv_spectrum(x: np.ndarray) -> np.ndarray:
    """Descending singular values of the row-centered (neurons x bins) matrix."""
    xc = x - x.mean(axis=1, keepdims=True)
    cov = (xc @ xc.T) / (xc.shape[1] - 1)
    ev = np.sort(np.linalg.eigvalsh(cov))[::-1]
    ev = ev[ev > 1e-12]
    return np.sqrt(ev)


def alpha_of(s: np.ndarray) -> float:
    ev = s**2
    i = np.arange(1, min(len(ev), 100) + 1)
    return float(-np.polyfit(np.log(i), np.log(ev[: len(i)]), 1)[0])


def gap(s: np.ndarray, k: int) -> float:
    return float(s[k - 1] / s[k]) if len(s) > k else float("inf")


def pool(x: np.ndarray, f: int) -> np.ndarray:
    t = (x.shape[1] // f) * f
    return x[:, :t].reshape(x.shape[0], -1, f).sum(axis=2)


def report(x: np.ndarray, label: str) -> None:
    s = sv_spectrum(x)
    print(f"\n{label}: {x.shape[0]} neurons, {x.shape[1]} bins, alpha = {alpha_of(s):.2f}")
    print(f"{'k':>4} {'gap':>8}  identifiable?")
    for k in KS:
        g = gap(s, k)
        flag = "yes" if g >= IDENTIFIABILITY_GAP else "NO"
        print(f"{k:>4} {g:>8.4f}  {flag}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mat", nargs="+", help="spont_*.mat file(s)")
    args = p.parse_args()
    for f in args.mat:
        x = loadmat(f, variable_names=["Fsp"])["Fsp"].astype(np.float32)
        name = Path(f).stem
        report(x, f"{name} full")
        print("  robustness")
        for fac in (2, 4):
            s = sv_spectrum(pool(x, fac))
            gaps = " ".join(f"g{k}={gap(s, k):.3f}" for k in (3, 5, 10))
            print(f"    pool={fac} frames  alpha={alpha_of(s):.2f}  {gaps}")
        rng = np.random.default_rng(0)
        for n_sub, seeds in ((1000, 3), (x.shape[0] // 2, 3)):
            for sd in range(seeds):
                idx = rng.choice(x.shape[0], size=n_sub, replace=False)
                s = sv_spectrum(x[idx])
                gaps = " ".join(f"g{k}={gap(s, k):.3f}" for k in (3, 5, 10))
                print(f"    sub n={n_sub} seed={sd}  alpha={alpha_of(s):.2f}  {gaps}")


if __name__ == "__main__":
    main()
