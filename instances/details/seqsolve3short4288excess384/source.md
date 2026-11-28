# seqsolve3short4288excess384: primal and dual research

Rank 54; completed 2026-10-01–03. All objectives are minimized.

| Frozen primal baseline | Accepted primal | Original global dual | Optimal |
|---:|---:|---:|---|
| -40035.0 | -40035 | -41168 | No |

The accepted global numerical lower bound -41168.198039877134 rounds to -41168 on the audited integer objective lattice. The original incumbent -40035 is unchanged. Linked/network extensions and unsuccessful routes remain attributed separately from the accepted complete global run.

## Method, parameters and evidence

Primal and dual research ran concurrently, each with at most eight physical CPU cores. The role budget was 2–2.5 hours, including construction, checks and sealing; two simultaneous instances used at most 32 cores. Solver: COPT 8.0.6 on GPU-6. Actual native parameters, seeds, scope, solver logs and original-model validations are preserved byte-for-byte under `artifacts/research-20261003`. Historical configs and deadline fields describe the completed run; they must not be reused as a live clock.

The result record (`reports/result-20261003.json`) contains source and selected solution hashes, residuals, scope and qualifications. The witness (`artifacts/research-20261003/primal/best.sol.gz`) is gzip-compressed without changing its represented point. The publication manifest (`artifacts/publication-manifest.json`) maps every retained file and byte-identical alias back to the campaign layout. Full logs are included, rather than only selected excerpts.

## Reproduce

Use a Linux server with Python 3 and NumPy/SciPy where imported by the frozen builders. Numerical reruns require a licensed matching COPT version. Download the original model and require SHA-256 `f21e0e0fd71f39f9297de1b7ed93e16e7ec8536896e6b0afb4bb4c93f76fd8ba`.

```bash
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py verify --instance seqsolve3short4288excess384
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py materialize --instance seqsolve3short4288excess384 --root /large-disk/replay-seqsolve3short4288excess384 --download-source
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/run_frozen.py --root /large-disk/replay-seqsolve3short4288excess384 verify_original.py inputs/seqsolve3short4288excess384.mps.gz instances/seqsolve3short4288excess384/primal/best.sol fresh-primal-check.json
```

The first command checks all published stored and decompressed hashes without a solver. The second restores unchanged code, certificate data, configs, reports and logs. Original/derived MPS and large regenerable arrays are omitted; their locations are explicitly listed. Generate those models/caches from the hash-matched original source using the archived builders before running the corresponding full export audit. The study reproduction guide (`../../studies/primal-dual15-r51-r65-20261003/REPRODUCE.md`) explains source paths, CPU portability, solver reruns and limitations. Mathematical dual replay starts from these original English method documents:

- `../seqsolve2short4288/artifacts/research-20261003/dual/LEAN_TRANSLATION.md`
- `../seqsolve2short4288/artifacts/research-20261003/dual/sealed-final/README.md`
- `../dlr2/artifacts/research-20261003/dual/sealed-post-budget/REPRODUCE.md`

The exact source implications and certificates specify obligations for later Lean translation. No compiled Lean proof is claimed. Numerical global COPT bounds and numerical optimality are accepted solver conclusions; restricted-model bounds enter the global result only with a complete, checked region cover.
