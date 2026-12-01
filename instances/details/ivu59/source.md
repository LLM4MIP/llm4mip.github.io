# ivu59: primal and dual research

Rank 64; completed 2026-10-01–03. All objectives are minimized.

| Frozen primal baseline | Accepted primal | Original global dual | Optimal |
|---:|---:|---:|---|
| 912.70015745 | 911.94105059 | 885 | No |

Validated original partition exchanges improve frozen primal 912.70015745 to 911.94105059. Exact reduced-cost exclusion preserves every solution in the cap-885 region; completed COPT INFEASIBLE in that region, together with the outside-cap cover, proves numerical global lower bound 885. Display the floating excess 885.0000000000076 as 885. The independent exact parity-price certificate is 884462983177/1000000000. Advisory reduced costs used for primal proposals are not asserted dual-feasible.

## Method, parameters and evidence

Primal and dual research ran concurrently, each with at most eight physical CPU cores. The role budget was 3–3.5 hours, including construction, checks and sealing; two simultaneous instances used at most 32 cores. Solver: COPT 8.0.6 on GPU-6. Actual native parameters, seeds, scope, solver logs and original-model validations are preserved byte-for-byte under `artifacts/research-20261003`. Historical configs and deadline fields describe the completed run; they must not be reused as a live clock.

The result record (`reports/result-20261003.json`) contains source and selected solution hashes, residuals, scope and qualifications. The witness (`artifacts/research-20261003/primal/best.sol.gz`) is gzip-compressed without changing its represented point. The publication manifest (`artifacts/publication-manifest.json`) maps every retained file and byte-identical alias back to the campaign layout. Full logs are included, rather than only selected excerpts.

## Reproduce

Use a Linux server with Python 3 and NumPy/SciPy where imported by the frozen builders. Numerical reruns require a licensed matching COPT version. Download the original model and require SHA-256 `b0c8915ad29aaab53aa809b62ca2bdf8398f03aad27b07c58d98f3217e67c48e`.

```bash
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py verify --instance ivu59
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py materialize --instance ivu59 --root /large-disk/replay-ivu59 --download-source
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/run_frozen.py --root /large-disk/replay-ivu59 verify_original.py inputs/ivu59.mps.gz instances/ivu59/primal/best.sol fresh-primal-check.json
```

The first command checks all published stored and decompressed hashes without a solver. The second restores unchanged code, certificate data, configs, reports and logs. Original/derived MPS and large regenerable arrays are omitted; their locations are explicitly listed. Generate those models/caches from the hash-matched original source using the archived builders before running the corresponding full export audit. The study reproduction guide (`../../studies/primal-dual15-r51-r65-20261003/REPRODUCE.md`) explains source paths, CPU portability, solver reruns and limitations. Mathematical dual replay starts from these original English method documents:

- `../ivu06-big/artifacts/research-20261003/dual/sealed-final/README.md`
- `../../studies/primal-dual15-r51-r65-20261003/shared/research host/PARTITION_PRICE_PROOF.md`
- `../ivu06-big/artifacts/research-20261003/dual/sealed-final/REPRODUCE.md`
- `../../studies/primal-dual15-r51-r65-20261003/shared/research host/PARTITION_REDUCED_COST_PROOF.md`

The exact source implications and certificates specify obligations for later Lean translation. No compiled Lean proof is claimed. Numerical global COPT bounds and numerical optimality are accepted solver conclusions; restricted-model bounds enter the global result only with a complete, checked region cover.
