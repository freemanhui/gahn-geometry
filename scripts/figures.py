#!/usr/bin/env python
"""Paper figures, generated from the raw results files RESULTS.md cites.

Fig 1  Identifiability: spectral gap vs k across datasets, with the 1.05
       threshold and the analytic pure-power-law curve (RESULTS.md 1, 2,
       10, 11, 16).
Fig 3  The containment gradient under the metric guard: excess at k = 10,
       raw vs soft-z-scored, per system (RESULTS.md 12, 14, 15).

Colors are the dataviz reference categorical order (slots 1-3) on a light
surface; identity is never color-alone (direct labels on every series).
"""
from __future__ import annotations

import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e5e4e0"
KS = np.array([2, 3, 5, 10, 20])
OUT = Path("paper/figs")

plt.rcParams.update({
    "font.size": 8, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK,
    "axes.linewidth": 0.8, "font.family": "Helvetica",
})


def parse_gap_tables(path: str) -> list[dict[int, float]]:
    """Per-population {k: gap} from an m1_steinmetz-format results file."""
    out = []
    for m in re.finditer(
        r": \d+ units, \d+ bins, alpha = [\d.]+\n\s+k\s+gap\s+identifiable\?\n"
        r"((?:\s+\d+\s+[\d.]+\s+\S+\n)+)",
        open(path).read(),
    ):
        out.append({int(k): float(g) for k, g in re.findall(r"(\d+)\s+([\d.]+)\s+\S+", m.group(1))})
    return out


def fig1() -> None:
    steinmetz = (
        parse_gap_tables("results/archived/results_m1_steinmetz.txt")
        + parse_gap_tables("results/archived/results_m1_steinmetz_expansion.txt")
        + parse_gap_tables("results/archived/results_m1_steinmetz_mice67.txt")
    )
    gaps = np.array([[p[k] for k in KS] for p in steinmetz])
    dmfc = np.array([1.20, 1.05, 1.04, 1.02, 1.02])  # RESULTS.md section 1
    stringer = []
    for m in re.finditer(
        r": \d+ neurons.*\n\s+k\s+gap\s+identifiable\?\n((?:\s+\d+\s+[\d.]+\s+\S+\n)+)",
        open("results/archived/results_m1_stringer.txt").read(),
    ):
        t = {int(k): float(g) for k, g in re.findall(r"(\d+)\s+([\d.]+)\s+\S+", m.group(1))}
        stringer.append([t[k] for k in KS])

    fig, ax = plt.subplots(figsize=(3.5, 2.6), dpi=200)
    x = np.arange(len(KS))
    med = np.median(gaps, axis=0)
    lo, hi = np.percentile(gaps, 25, axis=0), np.percentile(gaps, 75, axis=0)
    ax.fill_between(x, lo, hi, color=BLUE, alpha=0.15, lw=0)
    ax.plot(x, med, color=BLUE, lw=2, marker="o", ms=4,
            label=f"Steinmetz ({gaps.shape[0]} populations, 7 mice)")
    ax.plot(x, dmfc, color=ORANGE, lw=2, marker="s", ms=4, label="monkey DMFC (54 units)")
    for i, s in enumerate(stringer):
        ax.plot(x, s, color=AQUA, lw=2, ls=("-" if i == 0 else "--"),
                marker="^", ms=4, label=("mouse V1 two-photon (~10k)" if i == 0 else None))
    analytic = ((KS + 1) / KS) ** 0.5
    ax.plot(x, analytic, color=MUTED, lw=1, ls=":", label=r"pure power law $\alpha=1$")
    ax.axhline(1.05, color=MUTED, lw=0.8, ls="--")
    ax.text(x[0] - 0.35, 1.056, "flag = 1.05", va="bottom", color=MUTED, fontsize=6.5)
    ax.set_xticks(x, [str(k) for k in KS])
    ax.set_xlabel("k")
    ax.set_ylabel(r"spectral gap  $\sigma_k/\sigma_{k+1}$")
    ax.set_ylim(0.98, 1.45)
    ax.legend(frameon=False, fontsize=6.5, loc="upper right")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"fig1_identifiability.{ext}")
    plt.close(fig)


def k10_excess(path: str, label_re: str) -> float:
    """excess at k=10 for the first analysis whose label matches label_re."""
    txt = open(path).read()
    m = re.search(label_re + r".*?\n(?:.*\n)*?\s+10\s+[\d.]+\s+[\d.]+\s+(-?[\d.]+)", txt)
    return float(m.group(1))


def interleaved_k10(path: str, tag: str) -> list[float]:
    """k=10 excesses of the given tag ('raw'/'zsoft') from an interleaved-splits file."""
    return [float(m) for m in re.findall(
        rf"\[{tag}\] k=10: captured [\d.]+ excess (-?[\d.]+)", open(path).read())]


def avg_pairs(vals: list[float]) -> list[float]:
    """Average consecutive (directed) estimates into one value per session."""
    return [(vals[i] + vals[i + 1]) / 2 for i in range(0, len(vals), 2)]


def fig3() -> None:
    """Per-system dumbbells, one thin pair per SESSION (directed interleaved
    estimates averaged), thick = median. 15 session points total.

    k = 10 excess, raw vs soft-z. Sources: RESULTS.md sections 12, 14, 15,
    17-22 and the raw files parsed below.
    """
    ring_i = list(zip(avg_pairs(interleaved_k10("results/archived/results_m2_interleaved.txt", "raw")[:2]),
                      avg_pairs(interleaved_k10("results/archived/results_m2_interleaved.txt", "zsoft")[:2])))
    ring_new = list(zip(avg_pairs(interleaved_k10("results/archived/results_m2_interleaved_peyrache_new.txt", "raw")),
                        avg_pairs(interleaved_k10("results/archived/results_m2_interleaved_peyrache_new.txt", "zsoft"))))
    maze_b = list(zip(avg_pairs(interleaved_k10("results/archived/results_m2_interleaved.txt", "raw")[2:]),
                      avg_pairs(interleaved_k10("results/archived/results_m2_interleaved.txt", "zsoft")[2:])))
    maze_g = list(zip(avg_pairs(interleaved_k10("results/archived/results_m2_interleaved_gatsby.txt", "raw")),
                      avg_pairs(interleaved_k10("results/archived/results_m2_interleaved_gatsby.txt", "zsoft"))))
    nrem = [
        (k10_excess("results/archived/results_m2_hc11.txt", r"maze in NREM\(PREEpoch\)"),
         k10_excess("results/archived/results_m2_hc11_zscore_soft.txt", r"maze in NREM\(PREEpoch\)")),
        (k10_excess("results/archived/results_m2_hc11_gatsby.txt", r"maze in NREM\(PREEpoch\)"),
         k10_excess("results/archived/results_m2_hc11_gatsby_zsoft.txt", r"maze in NREM\(PREEpoch\)")),
    ]
    stein = []
    for sess in ("Cori\\S+", "Lederberg\\S+", "Richards\\S+", "Forssmann\\S+", "Moniz\\S+"):
        try:
            raw = k10_excess("results/archived/results_m2_containment_steinmetz.txt", sess + " pooled")
        except AttributeError:
            raw = k10_excess("results/archived/results_m2_containment_steinmetz_expansion.txt", sess + " pooled")
        try:
            soft = k10_excess("results/archived/results_m2_containment_steinmetz_zscore_soft.txt", sess + " pooled")
        except AttributeError:
            soft = k10_excess("results/archived/results_m2_containment_steinmetz_mice67_zscore.txt", sess + " pooled")
        stein.append((raw, soft))
    stringer = [
        (k10_excess("results/archived/results_m2_containment_stringer.txt", r"evoked\(resp\) in spont:"),
         k10_excess("results/archived/results_m2_containment_stringer_zscore.txt", r"evoked\(resp\) in spont \[zscored")),
        (k10_excess("results/archived/results_m2_containment_stimspont_M170714_MP032_2017-08-01.txt", r"evoked\(resp\) in spont:"),
         k10_excess("results/archived/results_m2_containment_stimspont_M170714_MP032_2017-08-01_zscore.txt", r"evoked\(resp\) in spont \[zscored")),
        (k10_excess("results/archived/results_m2_containment_stimspont_M170604_MP031_2017-06-27.txt", r"evoked\(resp\) in spont:"),
         k10_excess("results/archived/results_m2_containment_stimspont_M170604_MP031_2017-06-27_zscore.txt", r"evoked\(resp\) in spont \[zscored")),
    ]
    rows = [
        ("HD ring, within-wake\n(3 mice, interleaved)", ring_i + ring_new),
        ("hc-11 within-maze\n(2 rats, interleaved)", maze_b + maze_g),
        ("hc-11 maze in NREM sleep\n(2 rats)", nrem),
        ("Steinmetz task in spont\n(5 mice, pooled)", stein),
        ("Stringer V1 evoked in spont\n(3 sessions, ~12k neurons)", stringer),
    ]
    fig, ax = plt.subplots(figsize=(3.6, 2.8), dpi=200)
    y = np.arange(len(rows))[::-1].astype(float)
    rng = np.random.default_rng(0)
    for yi, (name, pairs) in zip(y, rows):
        offs = np.linspace(-0.16, 0.16, len(pairs)) if len(pairs) > 1 else [0.0]
        for (raw, soft), dy in zip(pairs, offs):
            ax.plot([soft, raw], [yi + dy, yi + dy], color=GRID, lw=1.0, zorder=1)
            ax.scatter([raw], [yi + dy], s=12, color=BLUE, alpha=0.55, lw=0, zorder=2)
            ax.scatter([soft], [yi + dy], s=12, color=ORANGE, alpha=0.55, lw=0, zorder=2)
        med_r = float(np.median([p[0] for p in pairs]))
        med_s = float(np.median([p[1] for p in pairs]))
        ax.scatter([med_r], [yi], s=46, color=BLUE, zorder=3, edgecolors="white", lw=0.7)
        ax.scatter([med_s], [yi], s=46, color=ORANGE, zorder=3, edgecolors="white", lw=0.7)
    ax.scatter([], [], s=46, color=BLUE, label="raw metric (median)")
    ax.scatter([], [], s=46, color=ORANGE, label="per-unit z-scored (median)")
    ax.set_yticks(y, [r[0] for r in rows], fontsize=6.3)
    ax.set_xlabel("containment excess over rotation null (k = 10)")
    ax.axvline(0, color=MUTED, lw=0.8)
    ax.legend(frameon=False, fontsize=6.3, loc="lower right")
    for s_ in ("top", "right", "left"):
        ax.spines[s_].set_visible(False)
    ax.grid(axis="x", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"fig3_gradient.{ext}")
    plt.close(fig)



def fig2() -> None:
    """Small-n inflation of the identifiability flag (RESULTS.md section 4)."""
    d = np.load(OUT / "smalln_draws.npz")
    sessions = sorted({k.split("|")[0] for k in d.files})
    fig, axes = plt.subplots(1, 2, figsize=(3.5, 2.2), dpi=200, sharey=True)
    rng = np.random.default_rng(0)
    for ax, k in zip(axes, (5, 10)):
        for xi, n in enumerate((43, 66)):
            vals = np.concatenate([d[f"{s}|{n}|{k}"] for s in sessions])
            x = xi + rng.uniform(-0.14, 0.14, len(vals))
            ax.scatter(x, vals, s=5, color=BLUE, alpha=0.5, lw=0)
            frac = (vals >= 1.05).mean()
            ax.text(xi, 1.315, f"{frac:.0%}", ha="center", color=INK, fontsize=7)
        # full-population gaps (the truth these draws come from), section 2
        full = {5: [1.050, 1.033], 10: [1.034, 1.078]}[k]
        ax.scatter([2, 2], full, s=22, color=ORANGE, zorder=3, marker="D")
        ax.axhline(1.05, color=MUTED, lw=0.8, ls="--")
        ax.set_xticks([0, 1, 2], ["43", "66", "full\n(~10k)"], fontsize=7)
        ax.set_title(f"k = {k}", fontsize=8)
        for s_ in ("top", "right"):
            ax.spines[s_].set_visible(False)
        ax.grid(axis="y", color=GRID, lw=0.6)
        ax.set_axisbelow(True)
    axes[0].set_ylabel(r"gap $\sigma_k/\sigma_{k+1}$")
    axes[0].set_ylim(0.99, 1.34)
    n_draws = len(d[f"{sessions[0]}|43|5"])
    fig.supxlabel(f"neurons drawn (Stringer V1 spont, 2 sessions, {n_draws} draws each)",
                  fontsize=7, color=MUTED)
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"fig2_smalln.{ext}")
    plt.close(fig)


def fig4() -> None:
    """Raw capture vs the k/n chance floor, every containment analysis run."""
    files = {
        "hippocampus / HD": ["results/archived/results_m2_hc11.txt", "results/archived/results_m2_hc11_awake.txt",
                              "results/archived/results_m2_hc11_gatsby.txt", "results/archived/results_m2_peyrache.txt",
                              "results/archived/results_m2_peyrache_M24.txt", "results/archived/results_m2_peyrache_M20.txt"],
        "Steinmetz": ["results/archived/results_m2_containment_steinmetz.txt",
                       "results/archived/results_m2_containment_steinmetz_expansion.txt",
                       "results/archived/results_m2_containment_steinmetz_mice67.txt"],
        "Stringer V1": ["results/archived/results_m2_containment_stringer.txt",
                         "results/archived/results_m2_containment_stimspont_M170714_MP032_2017-08-01.txt",
                         "results/archived/results_m2_containment_stimspont_M170604_MP031_2017-06-27.txt"],
    }
    colors = {"hippocampus / HD": BLUE, "Steinmetz": ORANGE, "Stringer V1": AQUA}
    fig, ax = plt.subplots(figsize=(3.0, 2.8), dpi=200)
    for fam, fs in files.items():
        pts = []
        for f in fs:
            for m in re.finditer(r"^\s+\d+\s+([\d.]+)\s+([\d.]+)\s+-?[\d.]+",
                                 open(f).read(), re.M):
                pts.append((float(m.group(2)), float(m.group(1))))
        pts = np.array(pts)
        ax.scatter(pts[:, 0], pts[:, 1], s=14, color=colors[fam], alpha=0.75,
                   lw=0, label=fam)
    lim = 1.0
    ax.plot([0, lim], [0, lim], color=MUTED, lw=0.8, ls="--")
    ax.annotate("chance (k/n floor)", xy=(0.40, 0.40), xytext=(0.24, 0.52),
                color=MUTED, fontsize=6.5,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.6))
    ax.set_xlabel("rotation null (k/n)")
    ax.set_ylabel("raw variance captured")
    ax.set_xlim(0, 0.42)
    ax.set_ylim(0, 1.0)
    ax.legend(frameon=False, fontsize=6.5, loc="upper left")
    for s_ in ("top", "right"):
        ax.spines[s_].set_visible(False)
    ax.grid(color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"fig4_floor.{ext}")
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    fig1()
    fig3()
    fig2()
    fig4()
    print("done:", sorted(p.name for p in OUT.iterdir()))
