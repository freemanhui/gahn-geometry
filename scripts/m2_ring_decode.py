#!/usr/bin/env python
"""Decode-level check behind RESULTS.md section 12's closing claim.

Cross-half head-direction decodability is the metric-free version of "the
ring is real": a least-squares linear decoder refit after any per-unit
rescaling x -> Dx has weights W D^-1 and identical predictions, so decoding
cannot be moved by the metric choice that collapses subspace containment.
Train on one half, test on the other; report median absolute angular error
against a label-shuffle chance floor (~90 deg for uniform HD).
"""
from __future__ import annotations

import argparse

import h5py
import numpy as np

BIN_S = 0.1


def load(path: str):
    with h5py.File(path, "r") as h:
        idx = h["units"]["spike_times_index"][:]
        st = h["units"]["spike_times"][:]
        spikes = np.split(st, idx[:-1])
        red = h["acquisition"]["RedLED"]["data"][:]
        blue = h["acquisition"]["BlueLED"]["data"][:]
        rate = h["acquisition"]["RedLED"]["starting_time"].attrs["rate"]
    hd = np.arctan2(*(blue - red).T[::-1])
    hd_t = np.arange(len(hd)) / rate
    return spikes, hd, hd_t


def design(spikes, hd, hd_t, t0, t1):
    bins = np.arange(t0, t1, BIN_S)
    x = np.stack([np.histogram(s, bins)[0] for s in spikes]).astype(float).T
    centers = bins[:-1] + BIN_S / 2
    a = hd[np.clip(np.searchsorted(hd_t, centers) - 1, 0, len(hd) - 1)]
    y = np.column_stack([np.cos(a), np.sin(a)])
    return np.column_stack([x, np.ones(len(x))]), y, a


def err_deg(pred, a):
    ang = np.arctan2(pred[:, 1], pred[:, 0])
    d = np.angle(np.exp(1j * (ang - a)))
    return float(np.median(np.abs(d)) * 180 / np.pi)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("nwb")
    args = p.parse_args()
    spikes, hd, hd_t = load(args.nwb)
    tmax = hd_t[-1]
    x1, y1, a1 = design(spikes, hd, hd_t, 0, tmax / 2)
    x2, y2, a2 = design(spikes, hd, hd_t, tmax / 2, tmax)
    for lbl, (xa, ya, _), (xb, _, ab) in (
        ("first->second", (x1, y1, a1), (x2, y2, a2)),
        ("second->first", (x2, y2, a2), (x1, y1, a1)),
    ):
        w, *_ = np.linalg.lstsq(xa, ya, rcond=None)
        e = err_deg(xb @ w, ab)
        rng = np.random.default_rng(0)
        chance = err_deg(xb @ w, rng.permutation(ab))
        print(f"{lbl}: median abs error {e:.1f} deg (shuffle chance {chance:.1f} deg)")


if __name__ == "__main__":
    main()
