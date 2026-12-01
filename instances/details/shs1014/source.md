# shs1014: primal and dual research

Rank 57; completed 2026-10-01–03. All objectives are minimized.

| Frozen primal baseline | Accepted primal | Original global dual | Optimal |
|---:|---:|---:|---|
| 22671.19742691869 | 22671.197423712114 | 22555.8775122676 | No |

The accepted global numerical bound is 22555.8775122676 from an audited network projection. Conflicting larger continuation dual values are quarantined. The displayed primal is a numerical point; the separate exact feasible witness has objective 22671.197441887947. This is numerical polishing only.

## Method, parameters and evidence

Primal and dual research ran concurrently, each with at most eight physical CPU cores. The role budget was 2–2.5 hours, including construction, checks and sealing; two simultaneous instances used at most 32 cores. Solver: COPT 8.0.6 on GPU-6. Actual native parameters, seeds, scope, solver logs and original-model validations are preserved byte-for-byte under `artifacts/research-20261003`. Historical configs and deadline fields describe the completed run; they must not be reused as a live clock.

The result record (`reports/result-20261003.json`) contains source and selected solution hashes, residuals, scope and qualifications. The witness (`artifacts/research-20261003/primal/best.sol.gz`) is gzip-compressed without changing its represented point. The publication manifest (`artifacts/publication-manifest.json`) maps every retained file and byte-identical alias back to the campaign layout. Full logs are included, rather than only selected excerpts.

## Reproduce

Use a Linux server with Python 3 and NumPy/SciPy where imported by the frozen builders. Numerical reruns require a licensed matching COPT version. Download the original model and require SHA-256 `5e952fcc3e11528f903d86d8a0a3eb54be694743c5e5a096fbaaf6edb4bd02a2`.

```bash
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py verify --instance shs1014
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py materialize --instance shs1014 --root /large-disk/replay-shs1014 --download-source
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/run_frozen.py --root /large-disk/replay-shs1014 verify_original.py inputs/shs1014.mps.gz instances/shs1014/primal/best.sol fresh-primal-check.json
```

The first command checks all published stored and decompressed hashes without a solver. The second restores unchanged code, certificate data, configs, reports and logs. Original/derived MPS and large regenerable arrays are omitted; their locations are explicitly listed. Generate those models/caches from the hash-matched original source using the archived builders before running the corresponding full export audit. The study reproduction guide (`../../studies/primal-dual15-r51-r65-20261003/REPRODUCE.md`) explains source paths, CPU portability, solver reruns and limitations. Mathematical dual replay starts from these original English method documents:

- `artifacts/research-20261003/dual/REPRODUCE.md`
- `artifacts/research-20261003/dual/STRUCTURAL_PROOFS.md`
- `artifacts/research-20261003/dual/FAILURES_AND_SCOPE.md`
- `../neos-2974461-ibar/artifacts/research-20261003/dual/sealed-final/README.md`
- `../dlr2/artifacts/research-20261003/dual/sealed-post-budget/REPRODUCE.md`

The exact source implications and certificates specify obligations for later Lean translation. No compiled Lean proof is claimed. Numerical global COPT bounds and numerical optimality are accepted solver conclusions; restricted-model bounds enter the global result only with a complete, checked region cover.
