# kottenpark09: primal and dual research

Rank 65; completed 2026-10-01–03. All objectives are minimized.

| Frozen primal baseline | Accepted primal | Original global dual | Optimal |
|---:|---:|---:|---|
| 1715.0 | 1715 | 230 | No |

Two raw-source auditors prove integrality-preserving relaxation of 2734670 assignment columns: 1780414 unique binary-margin intersections and 954256 forced zeros. All original rows/domains/objective are retained. An equivalent global model adds 7920 source-proved gated-day cuts. Completed clean COPT API bound 229.199999999994 rounds to 230 using the exact 5Z objective lattice. F=0,z<=1710 pilots are conditional and cannot supply a standalone global bound. The primal 1715 is unchanged.

## Method, parameters and evidence

Primal and dual research ran concurrently, each with at most eight physical CPU cores. The role budget was 3–3.5 hours, including construction, checks and sealing; two simultaneous instances used at most 32 cores. Solver: COPT 8.0.6 on GPU-6. Actual native parameters, seeds, scope, solver logs and original-model validations are preserved byte-for-byte under `artifacts/research-20261003`. Historical configs and deadline fields describe the completed run; they must not be reused as a live clock.

The result record (`reports/result-20261003.json`) contains source and selected solution hashes, residuals, scope and qualifications. The witness (`artifacts/research-20261003/primal/best.sol.gz`) is gzip-compressed without changing its represented point. The publication manifest (`artifacts/publication-manifest.json`) maps every retained file and byte-identical alias back to the campaign layout. Full logs are included, rather than only selected excerpts.

## Reproduce

Use a Linux server with Python 3 and NumPy/SciPy where imported by the frozen builders. Numerical reruns require a licensed matching COPT version. Download the original model and require SHA-256 `d184489b964e4bba3ea0e550257e173fd1548a2a824ad6c96953f106e1b6f4c6`.

```bash
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py verify --instance kottenpark09
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py materialize --instance kottenpark09 --root /large-disk/replay-kottenpark09 --download-source
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/run_frozen.py --root /large-disk/replay-kottenpark09 verify_original.py inputs/kottenpark09.mps.gz instances/kottenpark09/primal/best.sol fresh-primal-check.json
```

The first command checks all published stored and decompressed hashes without a solver. The second restores unchanged code, certificate data, configs, reports and logs. Original/derived MPS and large regenerable arrays are omitted; their locations are explicitly listed. Generate those models/caches from the hash-matched original source using the archived builders before running the corresponding full export audit. The study reproduction guide (`../../studies/primal-dual15-r51-r65-20261003/REPRODUCE.md`) explains source paths, CPU portability, solver reruns and limitations. Mathematical dual replay starts from these original English method documents:

- `artifacts/research-20261003/dual/PROOF.md`
- `artifacts/research-20261003/dual/REPRODUCE.md`
- `artifacts/research-20261003/dual/STRUCTURAL_RESEARCH.md`
- `../ivu06-big/artifacts/research-20261003/dual/sealed-final/README.md`
- `artifacts/research-20261003/dual/gated-day-tree/PROOF.md`
- `../ivu06-big/artifacts/research-20261003/dual/sealed-final/REPRODUCE.md`
- `artifacts/research-20261003/dual/gated-dual-focused/REPRODUCE.md`
- `artifacts/research-20261003/dual/gated-conditional-f175/REPRODUCE.md`

The exact source implications and certificates specify obligations for later Lean translation. No compiled Lean proof is claimed. Numerical global COPT bounds and numerical optimality are accepted solver conclusions; restricted-model bounds enter the global result only with a complete, checked region cover.
