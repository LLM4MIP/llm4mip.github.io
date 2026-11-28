# pizza78i: primal and dual research

Rank 56; completed 2026-10-01–03. All objectives are minimized.

| Frozen primal baseline | Accepted primal | Original global dual | Optimal |
|---:|---:|---:|---|
| 564039.0 | 564039 | 564039 | Yes: exact source proof |

Exact original-model optimum: a source-derived voucher projection proves a lower bound of 564039 and an independently checked original integer witness attains it. This conclusion comes from the finite combinatorial proof, not the earlier COPT bound 495580.380952381. Read reports/PROOF.md for the implication chain and Lean obligations.

## Method, parameters and evidence

Primal and dual research ran concurrently, each with at most eight physical CPU cores. The role budget was 2–2.5 hours, including construction, checks and sealing; two simultaneous instances used at most 32 cores. Solver: COPT 8.0.6 on GPU-6. Actual native parameters, seeds, scope, solver logs and original-model validations are preserved byte-for-byte under `artifacts/research-20261003`. Historical configs and deadline fields describe the completed run; they must not be reused as a live clock.

The result record (`reports/result-20261003.json`) contains source and selected solution hashes, residuals, scope and qualifications. The witness (`artifacts/research-20261003/primal/best.sol.gz`) is gzip-compressed without changing its represented point. The publication manifest (`artifacts/publication-manifest.json`) maps every retained file and byte-identical alias back to the campaign layout. Full logs are included, rather than only selected excerpts.

## Reproduce

Use a Linux server with Python 3 and NumPy/SciPy where imported by the frozen builders. Numerical reruns require a licensed matching COPT version. Download the original model and require SHA-256 `76b4436000fe2a70c04d64542b70c24db6a56c7a73a2d86e489c7757da10dd4b`.

```bash
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py verify --instance pizza78i
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py materialize --instance pizza78i --root /large-disk/replay-pizza78i --download-source
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/run_frozen.py --root /large-disk/replay-pizza78i verify_original.py inputs/pizza78i.mps.gz instances/pizza78i/primal/best.sol fresh-primal-check.json
```

The first command checks all published stored and decompressed hashes without a solver. The second restores unchanged code, certificate data, configs, reports and logs. Original/derived MPS and large regenerable arrays are omitted; their locations are explicitly listed. Generate those models/caches from the hash-matched original source using the archived builders before running the corresponding full export audit. The study reproduction guide (`../../studies/primal-dual15-r51-r65-20261003/REPRODUCE.md`) explains source paths, CPU portability, solver reruns and limitations. Mathematical dual replay starts from these original English method documents:

- `artifacts/research-20261003/dual/sealed-final/README.md`
- `artifacts/research-20261003/dual/voucher-proof/PROOF.md`
- `artifacts/research-20261003/dual/sealed-final/REPRODUCE.md`

The exact source implications and certificates specify obligations for later Lean translation. No compiled Lean proof is claimed. Numerical global COPT bounds and numerical optimality are accepted solver conclusions; restricted-model bounds enter the global result only with a complete, checked region cover.
