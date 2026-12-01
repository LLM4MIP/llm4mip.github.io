# dlr2: primal and dual research

Rank 58; completed 2026-10-01–03. All objectives are minimized.

| Frozen primal baseline | Accepted primal | Original global dual | Optimal |
|---:|---:|---:|---|
| 18311711.896662273 | 18265839.45029593 | 11601762.345761254 | No |

The final original-validated primal improves the frozen 18311711.896662273 baseline by 45872.44636634365. The dual is the completed full-original LP optimum 11601762.345761254. Research ended within its original clock, but the initial evidence seal missed the deadline. A later artifact-only repair made zero optimization calls: late_delivery=true and within_original_hard_deadline=false. The published sparse SOL deletes only exactly zero entries from the dense archived SOL, preserving the represented point.

## Method, parameters and evidence

Primal and dual research ran concurrently, each with at most eight physical CPU cores. The role budget was 2–2.5 hours, including construction, checks and sealing; two simultaneous instances used at most 32 cores. Solver: COPT 8.0.6 on GPU-6. Actual native parameters, seeds, scope, solver logs and original-model validations are preserved byte-for-byte under `artifacts/research-20261003`. Historical configs and deadline fields describe the completed run; they must not be reused as a live clock.

The result record (`reports/result-20261003.json`) contains source and selected solution hashes, residuals, scope and qualifications. The witness (`artifacts/research-20261003/primal/best-sparse.sol.gz`) is gzip-compressed without changing its represented point. The publication manifest (`artifacts/publication-manifest.json`) maps every retained file and byte-identical alias back to the campaign layout. Full logs are included, rather than only selected excerpts.

## Reproduce

Use a Linux server with Python 3 and NumPy/SciPy where imported by the frozen builders. Numerical reruns require a licensed matching COPT version. Download the original model and require SHA-256 `fe0b3b3aa7efcd61de33702a82374ac90cbaf22c82c559e708e102c2d135e093`.

```bash
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py verify --instance dlr2
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py materialize --instance dlr2 --root /large-disk/replay-dlr2 --download-source
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/run_frozen.py --root /large-disk/replay-dlr2 verify_original.py inputs/dlr2.mps.gz instances/dlr2/primal/best-sparse.sol fresh-primal-check.json
```

The first command checks all published stored and decompressed hashes without a solver. The second restores unchanged code, certificate data, configs, reports and logs. Original/derived MPS and large regenerable arrays are omitted; their locations are explicitly listed. Generate those models/caches from the hash-matched original source using the archived builders before running the corresponding full export audit. The study reproduction guide (`../../studies/primal-dual15-r51-r65-20261003/REPRODUCE.md`) explains source paths, CPU portability, solver reruns and limitations. Mathematical dual replay starts from these original English method documents:

- `artifacts/research-20261003/dual/REPRODUCE.md`
- `artifacts/research-20261003/dual/STRUCTURAL_PROOFS.md`
- `artifacts/research-20261003/dual/FAILURES_AND_SCOPE.md`
- `artifacts/research-20261003/dual/sealed-post-budget/README.md`
- `artifacts/research-20261003/dual/sealed-post-budget/REPRODUCE.md`

The exact source implications and certificates specify obligations for later Lean translation. No compiled Lean proof is claimed. Numerical global COPT bounds and numerical optimality are accepted solver conclusions; restricted-model bounds enter the global result only with a complete, checked region cover.
