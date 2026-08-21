#!/usr/bin/env python
"""M2: corrected containment on the Stringer stim/spont paired session.

The published question: is evoked activity contained in the subspace of
spontaneous activity? Reference = spontaneous frames (stimtpt == 0); probes =
trial-evoked responses (stim.resp, the published-style object) and raw
stimulus-period frames. Reported through metrics.containment.containment(),
i.e. always with the rotation null (mean k/n), z-score, and the reference's
identifiability flag. The reference is row-centered here before any call --
the module leaves centering to the caller (M1 lesson).
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from scipy.io import loadmat

from geometry.metrics.containment import containment

KS = (2, 3, 5, 10, 20)


def center(x: np.ndarray) -> np.ndarray:
    x = np.asarray(x, dtype=np.float64)
    return x - x.mean(axis=1, keepdims=True)


def run(reference: np.ndarray, probe: np.ndarray, label: str) -> None:
    print(f"\n{label}: reference {reference.shape}, probe {probe.shape}")
    hdr = f"{'k':>4} {'captured':>9} {'null(k/n)':>10} {'excess':>8} {'z':>7} {'ref gap':>8}  identifiable?"
    print(hdr)
    for k in KS:
        r = containment(reference, probe, k)
        flag = "yes" if r["identifiable"] else "NO"
        print(
            f"{k:>4} {r['variance_captured']:>9.4f} {r['rotation_null']:>10.4f} "
            f"{r['excess']:>8.4f} {r['z']:>7.1f} {r['reference_gap']:>8.4f}  {flag}"
        )


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mat", help="stimspont_*.mat file")
    p.add_argument("--zscore", action="store_true",
                   help="z-score neurons by spont-period std (floored at median)")
    args = p.parse_args()
    m = loadmat(args.mat, squeeze_me=True, struct_as_record=False,
                variable_names=["Fsp", "stimtpt", "stim"])
    fsp = m["Fsp"]
    tpt = m["stimtpt"].astype(bool)
    name = Path(args.mat).stem
    spont = center(fsp[:, ~tpt])
    resp = center(m["stim"].resp.T)
    frames = center(fsp[:, tpt])
    tag = ""
    if args.zscore:
        sd = spont.std(axis=1, keepdims=True)
        sd[sd == 0] = 1.0
        sd = np.maximum(sd, np.median(sd))
        spont, resp, frames = spont / sd, resp / sd, frames / sd
        tag = " [zscored-soft]"
    run(spont, resp, f"{name} evoked(resp) in spont{tag}")
    run(spont, frames, f"{name} stim-frames in spont{tag}")


if __name__ == "__main__":
    main()
