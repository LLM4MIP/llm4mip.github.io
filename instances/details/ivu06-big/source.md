# ivu06-big: primal and dual research

Rank 63; completed 2026-10-01–03. All objectives are minimized.

| Frozen primal baseline | Accepted primal | Original global dual | Optimal |
|---:|---:|---:|---|
| 140.74366634 | 140.412332083 | 135.44891253182323 | No |

The selected 111-duty original 0/1 partition improves the frozen primal 140.74366634 to 140.412332083, with zero original row/domain residuals. Completed original-model COPT gives numerical dual 135.44891253182323. Separate exact raw-source branch-and-price replay proves 67723688451/500000000 by exhaustive region coverage and the minimum over the surviving frontier. Restricted column-pool bounds are excluded.

## Method, parameters and evidence

Primal and dual research ran concurrently, each with at most eight physical CPU cores. The role budget was 3–3.5 hours, including construction, checks and sealing; two simultaneous instances used at most 32 cores. Solver: COPT 8.0.6 on GPU-6. Actual native parameters, seeds, scope, solver logs and original-model validations are preserved byte-for-byte under `artifacts/research-20261003`. Historical configs and deadline fields describe the completed run; they must not be reused as a live clock.

The result record (`reports/result-20261003.json`) contains source and selected solution hashes, residuals, scope and qualifications. The witness (`artifacts/research-20261003/primal/best.sol.gz`) is gzip-compressed without changing its represented point. The publication manifest (`artifacts/publication-manifest.json`) maps every retained file and byte-identical alias back to the campaign layout. Full logs are included, rather than only selected excerpts.

## Reproduce

Use a Linux server with Python 3 and NumPy/SciPy where imported by the frozen builders. Numerical reruns require a licensed matching COPT version. Download the original model and require SHA-256 `804aef2f1868dbef52cdaf98acf1823c5b19bdc295be046fc043bf472a3c9894`.

```bash
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py verify --instance ivu06-big
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/replay.py materialize --instance ivu06-big --root /large-disk/replay-ivu06-big --download-source
python3 MIPLIB2017/studies/primal-dual15-r51-r65-20261003/run_frozen.py --root /large-disk/replay-ivu06-big verify_original.py inputs/ivu06-big.mps.gz instances/ivu06-big/primal/best.sol fresh-primal-check.json
```

The first command checks all published stored and decompressed hashes without a solver. The second restores unchanged code, certificate data, configs, reports and logs. Original/derived MPS and large regenerable arrays are omitted; their locations are explicitly listed. Generate those models/caches from the hash-matched original source using the archived builders before running the corresponding full export audit. The study reproduction guide (`../../studies/primal-dual15-r51-r65-20261003/REPRODUCE.md`) explains source paths, CPU portability, solver reruns and limitations. Mathematical dual replay starts from these original English method documents:

- `artifacts/research-20261003/dual/PROOF.md`
- `artifacts/research-20261003/dual/REPRODUCE.md`
- `artifacts/research-20261003/dual/sealed-final/README.md`
- `../../studies/primal-dual15-r51-r65-20261003/shared/research host/PARTITION_PRICE_PROOF.md`
- `artifacts/research-20261003/dual/sealed-final/REPRODUCE.md`
- `../../studies/primal-dual15-r51-r65-20261003/shared/research host/PARTITION_REDUCED_COST_PROOF.md`

The exact source implications and certificates specify obligations for later Lean translation. No compiled Lean proof is claimed. Numerical global COPT bounds and numerical optimality are accepted solver conclusions; restricted-model bounds enter the global result only with a complete, checked region cover.

The archived C++ sources and original helper executables are included. See native helper reproduction (`../../studies/primal-dual15-r51-r65-20261003/NATIVE_HELPERS.md`) for compiler flags, dependencies and historical executable-hash handling.
