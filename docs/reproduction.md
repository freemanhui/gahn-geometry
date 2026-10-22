# Reproduction guide

Run `uv sync --locked --extra dev` first. Use `uv run --locked --extra dev`
before the Python commands below. Raw datasets are not distributed here.
Download only the sessions needed: full datasets can be large.

## Dataset sources

| System | Source | Entry point |
| --- | --- | --- |
| Monkey DMFC | DANDI 000130 | `scripts/spectral_check.py FILE.nwb` |
| HD thalamus | DANDI 000056 | `scripts/m2_peyrache_control.py FILE.nwb` |
| Hippocampus hc-11 | DANDI 000044 | `scripts/m2_containment_hc11.py FILE.nwb` |
| Steinmetz Neuropixels | Figshare article 9598406 | `scripts/m1_steinmetz.py --help` and `scripts/m2_containment_steinmetz.py --help` |
| Stringer spontaneous V1 | Janelia Figshare article 6163622 | `scripts/m1_stringer.py spont_SESSION.mat` |

DANDI pages: https://dandiarchive.org/dandiset/000130,
https://dandiarchive.org/dandiset/000056,
https://dandiarchive.org/dandiset/000044.
Figshare pages: https://figshare.com/articles/dataset/9598406 and
https://janelia.figshare.com/articles/dataset/6163622.
Exact sessions, variants, and corrections are recorded in `RESULTS.md`.
Original text outputs live in [`results/archived/`](../results/archived/);
the figure script reads them directly from that directory.

Example download (downloads the dandiset, not just one session):

```sh
uv run --locked dandi download DANDI:000130 -o data/
bash reproduce.sh --dmfc
```

## Analysis recipes

Replace `FILE.nwb` and `spont_SESSION.mat` with downloaded files. Run commands
from the repository root; retain original archived outputs for comparison.

```sh
uv run --locked python scripts/m2_containment_hc11.py FILE.nwb
uv run --locked python scripts/m2_containment_hc11.py FILE.nwb --zscore --soft
uv run --locked python scripts/m2_interleaved_splits.py --hc11 FILE.nwb
uv run --locked python scripts/m2_interleaved_splits.py --peyrache FILE.nwb
uv run --locked python scripts/m2_smalln_check.py spont_SESSION.mat --draws 500 --dump results/smalln_draws.npz
```

Create `results/` before saving new outputs. `--help` on each script lists
its inputs and preprocessing switches. A complete automatic rerun of every
paper comparison is not yet provided; some archived variants require the
settings and session mapping in `RESULTS.md`.

## Figure mapping

`bash reproduce.sh --figures` regenerates figures under `paper/figs/`:

| Workshop figure | Generated filename | Evidence |
| --- | --- | --- |
| 1: boundary gaps | `fig1_identifiability` | M1 result tables |
| 2: raw vs soft-z | `fig3_gradient` | M2 containment and interleaved splits |
| 3: finite-size null | `fig2_smalln` | archived `smalln_draws.npz` |
| 4: chance floor | `fig4_floor` | archived M2 raw containment tables |

The workshop uses copies under `paper/neurreps/figs/`. Compare regenerated
figures before deliberately replacing those submission assets. Plot font
availability can affect layout across machines; numerical tests are the
primary automated check.
