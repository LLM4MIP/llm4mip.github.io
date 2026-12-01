# tpl-tub-ws1617: primal and dual research

Rank 61; completed 2026-10-01–03. All objectives are minimized.

| Frozen primal baseline | Accepted primal | Original global dual | Optimal |
|---:|---:|---:|---|
| 121065 | 121065 | 120885 | No |

The completed full-original COPT API lower bound 120884.16551379114 rounds to 120885 through an independently audited optimum-equivalent integer-objective projection. The source proof covers the necessary continuous-variable rounding without deleting costs or constraints. Frozen public baseline is 121065, not the historical headline 121066.

## Method, parameters and evidence

Primal and dual research ran concurrently, each with at most eight physical CPU cores. The role budget was 3–3.5 hours, including construction, checks and sealing; two simultaneous instances used at most 32 cores. Solver: COPT 8.0.6 on GPU-6. Actual native parameters, seeds, scope, solver logs and original-model validations are preserved byte-for-byte under artifacts/research-20261003. Historical configs and deadline fields describe the completed run; they must not be reused as a live clock.

The result record contains source and selected solution hashes, residuals, scope and qualifications. The witness is gzip-compressed without changing its represented point. The publication manifest maps every retained file and byte-identical alias back to the campaign layout. Full logs are included, rather than only selected excerpts.

## Reproduce

Use a Linux server with Python 3 and NumPy/SciPy where imported by the frozen builders. Numerical reruns require a licensed matching COPT version. Download the original model and require SHA-256 `b1364d3147834de324008686b08508b915e702096141c469b952f9b659691c97`.

```bash
python3 studies/primal-dual15-r51-r65-20261003/replay.py verify --instance tpl-tub-ws1617
python3 studies/primal-dual15-r51-r65-20261003/replay.py materialize --instance tpl-tub-ws1617 --root /large-disk/replay-tpl-tub-ws1617 --download-source
python3 studies/primal-dual15-r51-r65-20261003/run_frozen.py --root /large-disk/replay-tpl-tub-ws1617 verify_original.py inputs/tpl-tub-ws1617.mps.gz instances/tpl-tub-ws1617/primal/best.sol fresh-primal-check.json
```

The first command checks all published stored and decompressed hashes without a solver. The second restores unchanged code, certificate data, configs, reports and logs. Original/derived MPS and large regenerable arrays are omitted; their locations are explicitly listed. Generate those models/caches from the hash-matched original source using the archived builders before running the corresponding full export audit. The study reproduction guide explains source paths, CPU portability, solver reruns and limitations. Mathematical dual replay starts from these original English method documents:

- RESEARCH.md
- REPRODUCE.md
- sealed-final/README.md
- course-capacity/PROOF.md
- student-cliques/PROOF.md
- sealed-final/REPRODUCE.md
- integer-projection/PROOF.md
- student-odd-cycles/PROOF.md
- integer-projection/REPRODUCE.md
- weighted-student-cliques/PROOF.md
- weighted-student-cliques-round2/PROOF.md

The exact source implications and certificates specify obligations for later Lean translation. No compiled Lean proof is claimed. Numerical global COPT bounds and numerical optimality are accepted solver conclusions; restricted-model bounds enter the global result only with a complete, checked region cover.
