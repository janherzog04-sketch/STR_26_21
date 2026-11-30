# Changelog

## 2026-11-30

- Added the `clt_slab_checks` analysis (Group 21, Structures): extracts all KLH
  floor slabs from the IFC and returns ULS and SLS utilisation per slab
  (GlobalId, storey, type, span) plus a verdict on the claim "SLS governs".
  Calculation modules were moved from `A4_old` into `clt_slab_checks/src/`.
- Registered `clt_slab_checks` in `runall.py`; added `pandas` and `numpy` to
  `requirements.txt`.
- Receiving teams: SLS covers final deflection (L/360) only; vibration and
  connections are not assessed. Material values come from KLH ETA-06/0138.

## 2026-11-16

- Grouped each analysis's source and results in its own top-level folder:
  `window_count/src/main.py` and `window_count/results/run-.../result.json`.
  The shared `runall.py` and `settings.py` are now at the template root.
  Register additional analysis folder names in `ANALYSES`.
- The optional `--results-dir` override retains its separate output-root layout.
  Existing results are left untouched.
  The shared runner opens the IFC once for the registered analyses.

- Initial starter: count IFC windows using an import-safe callable function.
- Added a local runner that writes JSON to a new folder on each run.
- Added `settings.py` for the local model path, keeping setup separate from
  the analysis. A command-line path can still override it.
- No automatic publishing, run metadata or engineering assessment.

Add dated entries for your meaningful changes and explain their effect on the
receiving team. Routine executions do not need changelog entries.
