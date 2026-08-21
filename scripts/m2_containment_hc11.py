#!/usr/bin/env python
"""M2: corrected containment on hc-11 (Grosmark & Buzsaki, DANDI:000044).

The Berkes-style question on hippocampus: is maze-run activity contained in
the subspace of sleep activity? References = Non-REM sleep counts inside the
PRE and POST epochs separately (states table x epoch bounds); probe = Maze
epoch counts. PRE vs POST is the interesting contrast: POST sleep has seen
the maze (replay), PRE has not. All through metrics.containment.containment()
on row-centered 100 ms counts.
"""
from __future__ import annotations

import argparse
import warnings

import numpy as np

from geometry.metrics.containment import containment

KS = (2, 3, 5, 10, 20)
BIN_S = 0.1


def interval_counts(spikes, intervals, bin_s=BIN_S) -> np.ndarray:
    cols = []
    for t0, t1 in intervals:
        bins = np.arange(t0, t1, bin_s)
        if len(bins) < 2:
            continue
        cols.append(np.stack([np.histogram(s, bins)[0] for s in spikes]))
    x = np.concatenate(cols, axis=1).astype(float)
    return x - x.mean(axis=1, keepdims=True)


def clip_intervals(iv, t0, t1) -> np.ndarray:
    iv = np.clip(iv, t0, t1)
    return iv[iv[:, 1] - iv[:, 0] > 1.0]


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
    p.add_argument("nwb")
    p.add_argument("--zscore", action="store_true")
    p.add_argument("--soft", action="store_true", help="floor per-unit std at its median (guards near-silent units)")
    args = p.parse_args()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        from pynwb import NWBHDF5IO

        with NWBHDF5IO(args.nwb, "r", load_namespaces=True) as io:
            nwb = io.read()
            units = nwb.units
            spikes = [np.asarray(units["spike_times"][i]) for i in range(len(units.id))]
            epochs = nwb.epochs.to_dataframe()
            states = nwb.processing["behavior"]["states"].to_dataframe()
    ep = {r["label"]: (r["start_time"], r["stop_time"]) for _, r in epochs.iterrows()}
    nrem = states[states["label"] == "Non-REM"][["start_time", "stop_time"]].to_numpy()
    maze = np.array([ep["MazeEpoch"]])
    probe = interval_counts(spikes, maze)
    print(f"{len(spikes)} units; maze {maze[0][1]-maze[0][0]:.0f} s; "
          f"NREM in PRE {clip_intervals(nrem, *ep['PREEpoch']).sum(axis=0) @ [-1,1]:.0f} s; "
          f"NREM in POST {clip_intervals(nrem, *ep['POSTEpoch']).sum(axis=0) @ [-1,1]:.0f} s")
    for name in ("PREEpoch", "POSTEpoch"):
        ref = interval_counts(spikes, clip_intervals(nrem, *ep[name]))
        pr = probe
        if args.zscore:
            sd = ref.std(axis=1, keepdims=True)
            sd[sd == 0] = 1.0
            if args.soft:
                sd = np.maximum(sd, np.median(sd))
            ref, pr = ref / sd, probe / sd
        report(ref, pr, f"maze in NREM({name})" + (" [zscored]" if args.zscore else ""))


if __name__ == "__main__":
    main()
