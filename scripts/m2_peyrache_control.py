#!/usr/bin/env python
"""M2 positive control: containment on the Peyrache head-direction ring.

DANDI:000056 ADn recordings. The HD ring is genuinely low-dimensional, so a
split-half containment test should show what a *real* containment signal
looks like after correction: identifiable reference at k ~ 2-3, large excess
over the rotation null. (This conversion carries no sleep epochs, so the
wake-vs-sleep version of the control is not available in this file; the
split-half design tests the measure, not the sleep biology.)

Also verifies the premise before interpreting (standing rule 1): units must
actually be HD-tuned, measured by the resultant vector length of their
spike-triggered head-direction distribution.
"""
from __future__ import annotations

import argparse

import h5py
import numpy as np

from geometry.metrics.containment import containment

KS = (2, 3, 5, 10, 20)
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


def hd_tuning(spikes, hd, hd_t) -> np.ndarray:
    """Resultant vector length of each unit's spike-triggered HD distribution."""
    out = []
    for s in spikes:
        a = hd[np.clip(np.searchsorted(hd_t, s) - 1, 0, len(hd) - 1)]
        out.append(np.abs(np.exp(1j * a).mean()) if len(a) else 0.0)
    return np.array(out)


def counts(spikes, t0: float, t1: float) -> np.ndarray:
    bins = np.arange(t0, t1, BIN_S)
    x = np.stack([np.histogram(s, bins)[0] for s in spikes]).astype(float)
    return x - x.mean(axis=1, keepdims=True)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("nwb")
    p.add_argument("--zscore", action="store_true")
    p.add_argument("--soft", action="store_true", help="floor per-unit std at its median (guards near-silent units)")
    args = p.parse_args()
    spikes, hd, hd_t = load(args.nwb)
    r = hd_tuning(spikes, hd, hd_t)
    print(f"{len(spikes)} units; HD tuning (resultant length): "
          f"median {np.median(r):.2f}, {np.mean(r > 0.3):.0%} of units > 0.3")
    tmax = hd_t[-1]
    half = tmax / 2
    for label, (ref_rng, probe_rng) in {
        "first->second half": ((0, half), (half, tmax)),
        "second->first half": ((half, tmax), (0, half)),
    }.items():
        ref = counts(spikes, *ref_rng)
        probe = counts(spikes, *probe_rng)
        if args.zscore:
            sd = ref.std(axis=1, keepdims=True)
            sd[sd == 0] = 1.0
            if args.soft:
                sd = np.maximum(sd, np.median(sd))
            ref, probe = ref / sd, probe / sd
        print(f"\n{label}: reference {ref.shape}, probe {probe.shape}")
        print(f"{'k':>4} {'captured':>9} {'null(k/n)':>10} {'excess':>8} {'z':>7} {'ref gap':>8}  identifiable?")
        for k in KS:
            c = containment(ref, probe, k)
            flag = "yes" if c["identifiable"] else "NO"
            print(f"{k:>4} {c['variance_captured']:>9.4f} {c['rotation_null']:>10.4f} "
                  f"{c['excess']:>8.4f} {c['z']:>7.1f} {c['reference_gap']:>8.4f}  {flag}")


if __name__ == "__main__":
    main()
