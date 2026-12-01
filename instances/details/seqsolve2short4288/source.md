# seqsolve2short4288: primal and dual research

Rank 53; completed 2026-10-01–03. All objectives are minimized.

| Frozen primal baseline | Accepted primal | Original global dual | Optimal |
|---:|---:|---:|---|
| 83.99999999999942 | 83.99999983543596 | 17 | No |

The full source-audited global numerical bound 16.876334243370593 rounds upward to 17 on the proved integer objective lattice. The primal difference from 84 is numerical polishing, not a discrete improvement. Valid structural/site-gap cuts and complete exported-model audits are recorded; restricted primal neighborhoods never supply global bounds.

## Method, parameters and evidence

Primal and dual research ran concurrently, each with at most eight physical CPU cores. The role budget was 2–2.5 hours, including construction, checks and sealing; two simultaneous instances used at most 32 cores. Solver: COPT 8.0.6 on GPU-6. Actual native parameters, seeds, scope, solver logs and original-model validations are preserved byte-for-byte under `artifacts/research-20261003`. Historical configs and deadline fields describe the completed run; they must not be reused as a live clock.

The result record (`reports/result-20261003.json`) contains source and selected solution hashes, residuals, scope and qualifications. The witness (`artifacts/research-20261003/primal/best.sol.gz`) is gzip-compressed without changing its represented point. The publication manifest (`artifacts/publication-manifest.json`) maps every retained file and byte-identical alias back to the campaign layout. Full logs are included, rather than only selected excerpts.

## Reproduce

Use a Linux server with Python 3 and NumPy/SciPy where imported by the frozen builders. Numerical reruns require a licensed matching COPT version. Download the original model and require SHA-256 `ef0ee902bafaaa385e248146961f4ead0bb2fd1abd8e8097c10bf1c489b59f36`.

```bash
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py verify --instance seqsolve2short4288
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py materialize --instance seqsolve2short4288 --root /large-disk/replay-seqsolve2short4288 --download-source
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/run_frozen.py --root /large-disk/replay-seqsolve2short4288 verify_original.py inputs/seqsolve2short4288.mps.gz instances/seqsolve2short4288/primal/best.sol fresh-primal-check.json
```

The first command checks all published stored and decompressed hashes without a solver. The second restores unchanged code, certificate data, configs, reports and logs. Original/derived MPS and large regenerable arrays are omitted; their locations are explicitly listed. Generate those models/caches from the hash-matched original source using the archived builders before running the corresponding full export audit. The study reproduction guide (`../../studies/primal-dual15-r51-r65-20261003/REPRODUCE.md`) explains source paths, CPU portability, solver reruns and limitations. Mathematical dual replay starts from these original English method documents:

- `artifacts/research-20261003/dual/LEAN_TRANSLATION.md`
- `artifacts/research-20261003/dual/STRUCTURAL_PROOFS.md`
- `artifacts/research-20261003/dual/sealed-final/README.md`
- `../dlr2/artifacts/research-20261003/dual/sealed-post-budget/REPRODUCE.md`

The exact source implications and certificates specify obligations for later Lean translation. No compiled Lean proof is claimed. Numerical global COPT bounds and numerical optimality are accepted solver conclusions; restricted-model bounds enter the global result only with a complete, checked region cover.
