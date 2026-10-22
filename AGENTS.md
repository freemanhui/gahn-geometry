# Contributor guidance

Research code for neural population geometry. See [README.md](README.md) for
the project overview and [docs/reproduction.md](docs/reproduction.md) for data
sources and analysis commands.

- Treat `RESULTS.md` as the evidence authority. Record new measurements and
  corrections there; keep withdrawals visible and manuscript claims within
  the measured evidence.
- Verify that a tested factor changes the intended quantity before interpreting
  its effect. Use synthetic known-answer tests before real-data analyses.
- Row-center activity before spectral or projector computations; preserve neuron
  alignment between reference and probe.
- Report the three guards: rotation null (expectation k/n), boundary-gap
  stability screen, and raw-versus-standardized metric robustness.
- A 1.05 gap is a heuristic, not a recoverability guarantee. Below roughly
  100 neurons, use a size-matched null via `gap_size_null`. Do not infer an
  effect on containment from a small gap alone.
- Preserve archived outputs in `results/archived/`; save new exploratory
  outputs elsewhere in `results/`. Keep raw datasets in ignored `data/`.
- Use Python 3.12 and the locked uv environment. Run
  `bash reproduce.sh --tests` after code changes and
  `bash reproduce.sh --figures` after changes to figure inputs or paths.
  Figure regeneration from archives does not rerun neural-data analyses.
