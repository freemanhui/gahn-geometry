#!/usr/bin/env python
"""Interleaved-block splits for the within-state containment analyses.

The first-half/second-half splits of RESULTS.md sections 14 and 17 share
slow drifts (arousal, electrode) between reference and probe in a way a
contiguous split cannot separate from computation-level shared structure.
Here the same epochs are split into interleaved 60 s blocks (odd blocks
vs even blocks), so any drift slower than a minute contributes equally to
both sides. If within-state containment survives standardization under
this split too, the slow-drift account is excluded at the >60 s scale.

Runs both testbeds on one or more sessions each:
  --peyrache <nwb...>   foraging-block ring split (block found by LED speed)
  --hc11 <nwb...>       within-maze split (MazeEpoch from the epochs table)
"""
from __future__ import annotations

import argparse
import warnings

import h5py
import numpy as np

from geometry.metrics.containment import containment

BIN_S = 0.1
BLOCK_S = 60.0
KS = (2, 5, 10)


def block_split(t0: float, t1: float) -> tuple[list, list]:
    edges = np.arange(t0, t1, BLOCK_S)
    blocks = [(a, min(a + BLOCK_S, t1)) for a in edges]
    return blocks[0::2], blocks[1::2]


def counts(spikes, intervals) -> np.ndarray:
    cols = []
    for a, b in intervals:
        bins = np.arange(a, b, BIN_S)
        if len(bins) < 2:
            continue
        cols.append(np.stack([np.histogram(s, bins)[0] for s in spikes]))
    x = np.concatenate(cols, axis=1).astype(float)
    return x - x.mean(axis=1, keepdims=True)


def report(ref, probe, label) -> None:
    for tag, zs in (("raw", False), ("zsoft", True)):
        r, p = ref, probe
        if zs:
            sd = r.std(axis=1, keepdims=True)
            sd[sd == 0] = 1.0
            sd = np.maximum(sd, np.median(sd))
            r, p = r / sd, p / sd
        for k in KS:
            c = containment(r, p, k)
            print(f"  {label} [{tag}] k={k:>2}: captured {c['variance_captured']:.3f} "
                  f"excess {c['excess']:.3f} z {c['z']:.1f}")


def run_pair(spikes, t0, t1, name) -> None:
    odd, even = block_split(t0, t1)
    a, b = counts(spikes, odd), counts(spikes, even)
    print(f"\n{name}: {a.shape[0]} units, odd/even {a.shape[1]}/{b.shape[1]} bins "
          f"({len(odd)}+{len(even)} blocks of {BLOCK_S:.0f}s)")
    report(a, b, "odd->even")
    report(b, a, "even->odd")


def load_units_h5(path):
    with h5py.File(path, "r") as h:
        idx = h["units"]["spike_times_index"][:]
        st = h["units"]["spike_times"][:]
        return np.split(st, idx[:-1])


def foraging_block(path) -> tuple[float, float]:
    """Longest contiguous high-speed stretch from smoothed LED speed."""
    with h5py.File(path, "r") as h:
        red = h["acquisition"]["RedLED"]["data"][:]
        rate = h["acquisition"]["RedLED"]["starting_time"].attrs["rate"]
    sp = np.linalg.norm(np.diff(red, axis=0), axis=1) * rate
    k = int(10 * rate)
    sm = np.convolve(np.nan_to_num(sp), np.ones(k) / k, mode="same")
    hi = sm > np.nanpercentile(sm, 60)
    d = np.diff(np.concatenate([[0], hi.astype(int), [0]]))
    starts, ends = np.where(d == 1)[0], np.where(d == -1)[0]
    i = np.argmax(ends - starts)
    return starts[i] / rate, ends[i] / rate


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--peyrache", nargs="*", default=[])
    p.add_argument("--hc11", nargs="*", default=[])
    args = p.parse_args()
    for f in args.peyrache:
        spikes = load_units_h5(f)
        t0, t1 = foraging_block(f)
        run_pair(spikes, t0, t1,
                 f"{f.split('/')[-1]} foraging {t0:.0f}-{t1:.0f}s interleaved")
    for f in args.hc11:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            from pynwb import NWBHDF5IO

            with NWBHDF5IO(f, "r", load_namespaces=True) as io:
                nwb = io.read()
                u = nwb.units
                spikes = [np.asarray(u["spike_times"][i]) for i in range(len(u.id))]
                ep = {r["label"]: (r["start_time"], r["stop_time"])
                      for _, r in nwb.epochs.to_dataframe().iterrows()}
        t0, t1 = ep["MazeEpoch"]
        run_pair(spikes, t0, t1, f"{f.split('/')[-1]} maze interleaved")


if __name__ == "__main__":
    main()
