# neos-4535459-waipa: primal and dual research

Rank 59; completed 2026-10-01–03. All objectives are minimized.

| Frozen primal baseline | Accepted primal | Original global dual | Optimal |
|---:|---:|---:|---|
| 26040609.0 | 23331046 | 15474160.819061 | No |

Source-audited 800-job/200-machine flowshop single-job insertion descent improves primal from 26040609 to 23331046. Reconstruct the full original variable vector and verify all original rows/domains. Job head/tail inequalities plus nested-prefix assignment potentials prove the exact dual 15474160819061/1000000; the independent certificate checker verifies all 640000 potential inequalities. Relaxation optima are not original-model optimality results.

## Method, parameters and evidence

Primal and dual research ran concurrently, each with at most eight physical CPU cores. The role budget was 2–2.5 hours, including construction, checks and sealing; two simultaneous instances used at most 32 cores. Solver: COPT 8.0.6 on GPU-6. Actual native parameters, seeds, scope, solver logs and original-model validations are preserved byte-for-byte under `artifacts/research-20261003`. Historical configs and deadline fields describe the completed run; they must not be reused as a live clock.

The result record (`reports/result-20261003.json`) contains source and selected solution hashes, residuals, scope and qualifications. The witness (`artifacts/research-20261003/primal/best.sol.gz`) is gzip-compressed without changing its represented point. The publication manifest (`artifacts/publication-manifest.json`) maps every retained file and byte-identical alias back to the campaign layout. Full logs are included, rather than only selected excerpts.

## Reproduce

Use a Linux server with Python 3 and NumPy/SciPy where imported by the frozen builders. Numerical reruns require a licensed matching COPT version. Download the original model and require SHA-256 `ee0f4b75e65056cfb4a037871d815412299a6ecc13b5cae88618396345d3a591`.

```bash
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py verify --instance neos-4535459-waipa
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py materialize --instance neos-4535459-waipa --root /large-disk/replay-neos-4535459-waipa --download-source
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/run_frozen.py --root /large-disk/replay-neos-4535459-waipa verify_original.py inputs/neos-4535459-waipa.mps.gz instances/neos-4535459-waipa/primal/best.sol fresh-primal-check.json
```

The first command checks all published stored and decompressed hashes without a solver. The second restores unchanged code, certificate data, configs, reports and logs. Original/derived MPS and large regenerable arrays are omitted; their locations are explicitly listed. Generate those models/caches from the hash-matched original source using the archived builders before running the corresponding full export audit. The study reproduction guide (`../../studies/primal-dual15-r51-r65-20261003/REPRODUCE.md`) explains source paths, CPU portability, solver reruns and limitations. Mathematical dual replay starts from these original English method documents:

- `artifacts/research-20261003/dual/PROOF.md`
- `artifacts/research-20261003/dual/REPRODUCE.md`
- `artifacts/research-20261003/dual/sealed-final/README.md`
- `../dlr2/artifacts/research-20261003/dual/sealed-post-budget/REPRODUCE.md`
- `artifacts/research-20261003/dual/nested-prefix-exact/PROOF.md`
- `artifacts/research-20261003/dual/nested-prefix-extensions/PROOF.md`
- `artifacts/research-20261003/dual/nested-prefix-exact/PROOF.md`

The exact source implications and certificates specify obligations for later Lean translation. No compiled Lean proof is claimed. Numerical global COPT bounds and numerical optimality are accepted solver conclusions; restricted-model bounds enter the global result only with a complete, checked region cover.

The archived C++ sources and original helper executables are included. See native helper reproduction (`../../studies/primal-dual15-r51-r65-20261003/NATIVE_HELPERS.md`) for compiler flags, dependencies and historical executable-hash handling.
