# ds-big: primal and dual research

Rank 51; completed 2026-10-01–03. All objectives are minimized.

| Frozen primal baseline | Accepted primal | Original global dual | Optimal |
|---:|---:|---:|---|
| 194.49841415 | 194.49841415 | 178.14457882305123 | No |

The global numerical lower bound is the minimum over a source-audited exhaustive dummy-count/parity partition, including syndrome-class trees. The conditional class bound alone is insufficient. Separate exact source/price certificates prove 118.008983109. The exact feasible primal remains 194.49841415; solver tolerance polishing is recorded separately.

## Method, parameters and evidence

Primal and dual research ran concurrently, each with at most eight physical CPU cores. The role budget was 2–2.5 hours, including construction, checks and sealing; two simultaneous instances used at most 32 cores. Solver: COPT 8.0.4 on research host. Actual native parameters, seeds, scope, solver logs and original-model validations are preserved byte-for-byte under `artifacts/research-20261003`. Historical configs and deadline fields describe the completed run; they must not be reused as a live clock.

The result record (`reports/result-20261003.json`) contains source and selected solution hashes, residuals, scope and qualifications. The witness (`artifacts/research-20261003/primal/integer-final.sol.gz`) is gzip-compressed without changing its represented point. The publication manifest (`artifacts/publication-manifest.json`) maps every retained file and byte-identical alias back to the campaign layout. Full logs are included, rather than only selected excerpts.

## Reproduce

Use a Linux server with Python 3 and NumPy/SciPy where imported by the frozen builders. Numerical reruns require a licensed matching COPT version. Download the original model and require SHA-256 `1114f15fea99c5719b3d80ff766da83b28b49ff1fe3b8912cf6d012bd39bacb9`.

```bash
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py verify --instance ds-big
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py materialize --instance ds-big --root /large-disk/replay-ds-big --download-source
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/run_frozen.py --root /large-disk/replay-ds-big verify_original.py inputs/ds-big.mps.gz instances/ds-big/primal/integer-final.sol fresh-primal-check.json
```

The first command checks all published stored and decompressed hashes without a solver. The second restores unchanged code, certificate data, configs, reports and logs. Original/derived MPS and large regenerable arrays are omitted; their locations are explicitly listed. Generate those models/caches from the hash-matched original source using the archived builders before running the corresponding full export audit. The study reproduction guide (`../../studies/primal-dual15-r51-r65-20261003/REPRODUCE.md`) explains source paths, CPU portability, solver reruns and limitations. Mathematical dual replay starts from these original English method documents:

- `artifacts/research-20261003/dual/README.md`
- `artifacts/research-20261003/dual/REPRODUCE.md`
- `artifacts/research-20261003/dual/LEAN_TRANSLATION.md`

The exact source implications and certificates specify obligations for later Lean translation. No compiled Lean proof is claimed. Numerical global COPT bounds and numerical optimality are accepted solver conclusions; restricted-model bounds enter the global result only with a complete, checked region cover.
