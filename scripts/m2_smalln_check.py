#!/usr/bin/env python
"""M2 side-check: are the M1 small-n survivors a finite-size artifact?

Lederberg VISp (66 units) and Richards CA3 (43 units) stayed identifiable to
k ~ 10 in M1 while 10k-neuron Stringer V1 did not. If drawing 66-neuron
subsets from the Stringer data routinely produces gaps >= 1.05 at k = 5-10,
small-n gap inflation explains the survivors; if such draws stay near 1.0,
the Steinmetz result stands as real structure.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from scipy.io import loadmat

from geometry.metrics.nulls import IDENTIFIABILITY_GAP

N_DRAWS = 50


def gaps_of(x: np.ndarray, ks: tuple[int, ...]) -> dict[int, float]:
    xc = x - x.mean(axis=1, keepdims=True)
    s = np.linalg.svd(xc, compute_uv=False)
    return {k: float(s[k - 1] / s[k]) for k in ks}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mat", nargs="+", help="spont_*.mat file(s)")
    p.add_argument("--n", type=int, nargs="+", default=[43, 66])
    p.add_argument("--dump", help="write per-draw gaps to this .npz")
    p.add_argument("--draws", type=int, default=N_DRAWS)
    args = p.parse_args()
    dump = {}
    for f in args.mat:
        x = loadmat(f, variable_names=["Fsp"])["Fsp"].astype(np.float64)
        print(f"\n{Path(f).stem}: {x.shape[0]} neurons, {x.shape[1]} frames")
        for n in args.n:
            rng = np.random.default_rng(0)
            g5, g10 = [], []
            for _ in range(args.draws):
                idx = rng.choice(x.shape[0], size=n, replace=False)
                g = gaps_of(x[idx], (5, 10))
                g5.append(g[5])
                g10.append(g[10])
            dump[f"{Path(f).stem}|{n}|5"] = np.array(g5)
            dump[f"{Path(f).stem}|{n}|10"] = np.array(g10)
            for k, gs in ((5, g5), (10, g10)):
                gs = np.array(gs)
                frac = (gs >= IDENTIFIABILITY_GAP).mean()
                print(
                    f"  n={n:>3} k={k:>2}: median gap {np.median(gs):.3f}, "
                    f"IQR {np.percentile(gs, 25):.3f}-{np.percentile(gs, 75):.3f}, "
                    f"{frac:.0%} of {args.draws} draws >= {IDENTIFIABILITY_GAP}"
                )


    if args.dump:
        np.savez(args.dump, **dump)


if __name__ == "__main__":
    main()
