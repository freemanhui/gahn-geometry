"""Spike-count matrices from NWB files."""

from __future__ import annotations

import warnings

import numpy as np


def spike_count_matrix(nwb_path: str, bin_s: float = 0.02) -> np.ndarray:
    """(units x bins) spike counts over the file's full span."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        from pynwb import NWBHDF5IO

        with NWBHDF5IO(nwb_path, "r", load_namespaces=True) as io:
            units = io.read().units
            st = [np.asarray(units["spike_times"][i]) for i in range(len(units.id))]
    st = [s for s in st if len(s)]
    tmin, tmax = min(s.min() for s in st), max(s.max() for s in st)
    bins = np.arange(tmin, tmax, bin_s)
    return np.stack([np.histogram(s, bins)[0] for s in st]).astype(float)
