# neos-1423785 - fresh research

Strict primal: **21893.333343320162**. Global numerical dual: **20707.764318452540**. Relative gap: **5.415206%**. No optimality proof and no improved integer construction were found in this 150-minute run.

The latest official solution text has objective 21893.263821736073 but fails the requested absolute 1e-9 feasibility check. Fixing its integer pattern and repairing the original continuous variables gives the strict baseline shown above. It is not a new structural improvement. Exact decimal arithmetic checks the stored vector; feasibility is accepted at 1e-9, and residuals are nonzero.

From this directory, with Python 3 plus NumPy and SciPy (run without `-O`; assertions are required):

```sh
python scripts/replay.py
```

This checks the original model and solution hashes and re-evaluates all original rows, bounds, integer domains and the objective, then calls `dual/replay.py` to audit source mappings and saved numerical evidence. It does **not** rerun MIP optimization or re-prove the stored solver lower bounds. Use `python scripts/replay.py --primal-only` for the standard-library-only original feasibility check. The separate `dual/` evidence describes the five-component numerical Lagrangian bound. Exact arithmetic verification of source mappings is not an exact branch-and-bound optimality certificate.

The model is the freshly downloaded official MPS listed in `input/provenance.json`. `reports/primal_manifest.json` records immutable primal dependencies. `reports/primal_research_report.md` describes successful structural deductions, near points, unsuccessful searches and evidence limitations. All restricted neighborhood and pattern-master bounds are excluded from the global dual.

The sanitized `artifacts/research_primal.tgz` and `artifacts/research_dual.tgz` preserve current-campaign historical text evidence; their scripts are reference material, while the replay commands above are the supported verification entry points. Each archive contains a `PUBLIC_TRANSFORM_MANIFEST.json` recording included files, source/public hashes, and every omission. The dual nested candidate archive and binary caches are omitted explicitly, so these public archives are not a complete copy of the private raw evidence. All included noncomment model, solution, and parameter tokens are compared with their private source. See `reports/research_*_final_review.json` for scans and review results. `package_files.json` covers the complete portable package except itself, caches, and generated verification output. No solver environments, vendor binaries, or license files belong in this package.
