# scpn2: primal and dual research

Rank 62; completed 2026-10-01–03. All objectives are minimized.

| Frozen primal baseline | Accepted primal | Original global dual | Optimal |
|---:|---:|---:|---|
| 485.0 | 485 | 352 | No |

Completed full-original COPT lower bound 351.0207653022212 gives 352 on the exact integer objective lattice. A separate complete-source rational price certificate proves 351 exactly. Restricted covering/repair masters do not give global bounds. Original validated primal remains 485.

## Method, parameters and evidence

Primal and dual research ran concurrently, each with at most eight physical CPU cores. The role budget was 3–3.5 hours, including construction, checks and sealing; two simultaneous instances used at most 32 cores. Solver: COPT 8.0.6 on GPU-6. Actual native parameters, seeds, scope, solver logs and original-model validations are preserved byte-for-byte under `artifacts/research-20261003`. Historical configs and deadline fields describe the completed run; they must not be reused as a live clock.

The result record (`reports/result-20261003.json`) contains source and selected solution hashes, residuals, scope and qualifications. The witness (`artifacts/research-20261003/primal/best.sol.gz`) is gzip-compressed without changing its represented point. The publication manifest (`artifacts/publication-manifest.json`) maps every retained file and byte-identical alias back to the campaign layout. Full logs are included, rather than only selected excerpts.

## Reproduce

Use a Linux server with Python 3 and NumPy/SciPy where imported by the frozen builders. Numerical reruns require a licensed matching COPT version. Download the original model and require SHA-256 `4dd5529879b2bde7051913d61968c9e731e226d3cf6e84eedb4ef0de735fbc69`.

```bash
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py verify --instance scpn2
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py materialize --instance scpn2 --root /large-disk/replay-scpn2 --download-source
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/run_frozen.py --root /large-disk/replay-scpn2 verify_original.py inputs/scpn2.mps.gz instances/scpn2/primal/best.sol fresh-primal-check.json
```

The first command checks all published stored and decompressed hashes without a solver. The second restores unchanged code, certificate data, configs, reports and logs. Original/derived MPS and large regenerable arrays are omitted; their locations are explicitly listed. Generate those models/caches from the hash-matched original source using the archived builders before running the corresponding full export audit. The study reproduction guide (`../../studies/primal-dual15-r51-r65-20261003/REPRODUCE.md`) explains source paths, CPU portability, solver reruns and limitations. Mathematical dual replay starts from these original English method documents:

- `artifacts/research-20261003/dual/PROOF.md`
- `../ivu06-big/artifacts/research-20261003/dual/sealed-final/README.md`
- `../ivu06-big/artifacts/research-20261003/dual/sealed-final/REPRODUCE.md`
- `artifacts/research-20261003/dual/gf2-oddsets-v2/RESEARCH.md`
- `artifacts/research-20261003/dual/reduced-cost-exclusion/PROOF.md`
- reduced-cost-exclusion/REPRODUCE.md (`artifacts/research-20261003/dual/reduced-cost-exclusion/PROOF.md`)

The exact source implications and certificates specify obligations for later Lean translation. No compiled Lean proof is claimed. Numerical global COPT bounds and numerical optimality are accepted solver conclusions; restricted-model bounds enter the global result only with a complete, checked region cover.
