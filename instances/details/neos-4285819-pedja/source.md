# neos-4285819-pedja: primal and dual research

Rank 60; completed 2026-10-01–03. All objectives are minimized.

| Frozen primal baseline | Accepted primal | Original global dual | Optimal |
|---:|---:|---:|---|
| 88.49933630640803 | 88.49933630640803 | 62.376611386884534 | No |

Exact interval propagation on both binary-gated branches justifies tightening 617068 big-M rows. The independent export audit verifies the complete matrix, bounds, types and objective. Full tight-M COPT tree gives global numerical bound 62.376611386884534, compared with initial 62.35413501686672. Primal is unchanged; local transplant bounds are excluded.

## Method, parameters and evidence

Primal and dual research ran concurrently, each with at most eight physical CPU cores. The role budget was 2–2.5 hours, including construction, checks and sealing; two simultaneous instances used at most 32 cores. Solver: COPT 8.0.6 on GPU-6. Actual native parameters, seeds, scope, solver logs and original-model validations are preserved byte-for-byte under `artifacts/research-20261003`. Historical configs and deadline fields describe the completed run; they must not be reused as a live clock.

The result record (`reports/result-20261003.json`) contains source and selected solution hashes, residuals, scope and qualifications. The witness (`artifacts/research-20261003/primal/best.sol.gz`) is gzip-compressed without changing its represented point. The publication manifest (`artifacts/publication-manifest.json`) maps every retained file and byte-identical alias back to the campaign layout. Full logs are included, rather than only selected excerpts.

## Reproduce

Use a Linux server with Python 3 and NumPy/SciPy where imported by the frozen builders. Numerical reruns require a licensed matching COPT version. Download the original model and require SHA-256 `b11153eab3dac1345a205fddb182b81dbef6f52e00cc645db4837f575951a266`.

```bash
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py verify --instance neos-4285819-pedja
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py materialize --instance neos-4285819-pedja --root /large-disk/replay-neos-4285819-pedja --download-source
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/run_frozen.py --root /large-disk/replay-neos-4285819-pedja verify_original.py inputs/neos-4285819-pedja.mps.gz instances/neos-4285819-pedja/primal/best.sol fresh-primal-check.json
```

The first command checks all published stored and decompressed hashes without a solver. The second restores unchanged code, certificate data, configs, reports and logs. Original/derived MPS and large regenerable arrays are omitted; their locations are explicitly listed. Generate those models/caches from the hash-matched original source using the archived builders before running the corresponding full export audit. The study reproduction guide (`../../studies/primal-dual15-r51-r65-20261003/REPRODUCE.md`) explains source paths, CPU portability, solver reruns and limitations. Mathematical dual replay starts from these original English method documents:

- `artifacts/research-20261003/dual/PROOF.md`
- `artifacts/research-20261003/dual/REPRODUCE.md`
- `../neos-2974461-ibar/artifacts/research-20261003/dual/sealed-final/README.md`
- `../dlr2/artifacts/research-20261003/dual/sealed-post-budget/REPRODUCE.md`

The exact source implications and certificates specify obligations for later Lean translation. No compiled Lean proof is claimed. Numerical global COPT bounds and numerical optimality are accepted solver conclusions; restricted-model bounds enter the global result only with a complete, checked region cover.
