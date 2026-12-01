# Feasibility validation of 22 primal candidates

Validation date 2026-09-08

## Findings

This directory records the feasibility checks for the 22 candidate vectors cited in the primal results table. Each candidate was checked on its paired original MPS.

- **Passed (22/22)**
- **Rejected (0/22)**
- **Inconclusive (0/22)**
- COPT 8.0.4 solved each model with the full candidate vector fixed and `FeasTol=1e-9`, `IntTol=1e-9`. All 22/22 passed.
- Across the 22 fixed-vector logs, the largest absolute row violation was `4.54747e-13`. The largest variable bound violation and integrality violation were both 0.
- The objectives recomputed on the original MPS agreed with the values declared in 22/22 candidate files.
- All 20/20 standard MPS files passed the official MIPLIB GMP checker.
- Both extended MPS files with `INDICATORS` passed COPT. An independent Python `Decimal` substitution check recorded 0 violations of ordinary rows, indicator rows, variable bounds, and integrality.

A pass establishes feasibility for the specified model and tolerances and agreement with the recorded objective. Incumbent improvement, priority, novelty, and global optimality are outside the scope of this check. Some original filenames contain `optimal`, `global-optimal`, or `improved`. Those labels come from the source records.

## Verification method

Each candidate underwent the following checks.

1. Pin the model and solution files by SHA-256. Reject nonfinite values, malformed records, duplicate variables, and unknown variables.
2. Fill omitted model variables in the sparse `.sol` file with 0 to obtain the complete vector.
3. Read the original MPS natively in COPT and recompute the objective, including its constant.
4. Load the complete vector as a MIP start and explicitly set `MipStartMode=1` to disable candidate repair through a sub-MIP.
5. Reload the model and **fix both bounds of every variable to its candidate value**. Solve the resulting feasibility problem. This is the primary check. Every variable remains fixed to its submitted value.
6. Cross-check standard MPS files using the official GMP solution checker with linear and objective tolerance `1e-5` and integer tolerance `1e-4`.
7. For the two extended indicator MPS files, use the independent `Decimal` checker to substitute the vector into every ordinary row and every active indicator row and to verify bounds and integrality.

COPT's `Solution status: integer optimal` applies to the model after every variable has been fixed. The original unfixed model has a separate optimality question.

## Instance results

| Instance | Declared objective | Objective recomputed by COPT | COPT `1e-9` | Independent check |
|---|---:|---:|:---:|---|
| allcolor58 | 42 | 42 | Pass | MIPLIB GMP pass |
| circ10-3 | 242 | 242 | Pass | MIPLIB GMP pass |
| liu | 1082 | 1082 | Pass | MIPLIB GMP pass |
| fhnw-binschedule0 | 15958 | 15958 | Pass | MIPLIB GMP pass |
| fhnw-binschedule1 | 55158 | 55158 | Pass | MIPLIB GMP pass |
| fhnw-schedule-paira200 | -19.369961204645204 | -19.369961204645207 | Pass | MIPLIB GMP pass |
| fhnw-schedule-pairb200 | -19.3699612046452058100 | -19.369961204645207 | Pass | MIPLIB GMP pass |
| fhnw-schedule-paira400 | -36.27696674236886 | -36.27696674236886 | Pass | MIPLIB GMP pass |
| fhnw-schedule-pairb400 | -36.27696674236886 | -36.27696674236886 | Pass | MIPLIB GMP pass |
| rmine15 | -5018.823005000000004879 | -5018.823005 | Pass | MIPLIB GMP pass |
| neos-5266653-tugela | 65257.573990387 | 65257.573990387 | Pass | MIPLIB GMP pass |
| supportcase39 | -1085083.856820570460 | -1085083.8568205705 | Pass | MIPLIB GMP pass |
| bley_xs1noM | 3855895.86 | 3855895.860000001 | Pass | MIPLIB GMP pass |
| cvrpb-n45k5vrpi | 751 | 751 | Pass | Decimal indicator checker, zero violations |
| cvrpa-n64k9vrpi | 1401 | 1401 | Pass | Decimal indicator checker, zero violations |
| neos-3594536-henty | 401092 | 401092 | Pass | MIPLIB GMP pass |
| nag | 930 | 930 | Pass | MIPLIB GMP pass |
| sing17 | 36161699.3779386893546367410 | 36161699.37793869 | Pass | MIPLIB GMP pass |
| nj1 | 382.0606208032 | 382.0606208032 | Pass | MIPLIB GMP pass |
| nj2 | 382.0606208032 | 382.0606208032 | Pass | MIPLIB GMP pass |
| nj3 | 382.0606208032 | 382.0606208032 | Pass | MIPLIB GMP pass |
| ns1905797 | 13.98258 | 13.98258 | Pass | MIPLIB GMP pass |

Differences in the last displayed digits come from COPT's double-precision output. All are within the manifest's objective agreement tolerance of `1e-5`. All applicable objective checks by the official GMP checker passed.

## Evidence files

- Machine-readable summary (source path: `docs/comparisons/miplib-v36-primal-copt-validation-20260908/summary-20260908.json`)
- Manifest of model and solution paths and SHA-256 hashes (source path: `docs/comparisons/miplib-v36-primal-copt-validation-20260908/manifest.json`)
- Strict COPT run summary and instance logs (source path: `docs/comparisons/miplib-v36-primal-copt-validation-20260908/evidence/copt-1e-9`)
- Official MIPLIB GMP checker summary and instance logs (source path: `docs/comparisons/miplib-v36-primal-copt-validation-20260908/evidence/miplib-gmp`)
- Independent exact substitution results for the two indicator models (source path: `docs/comparisons/miplib-v36-primal-copt-validation-20260908/evidence/indicator-exact`)
- Source, versions, download hashes, and environment records (source path: `docs/comparisons/miplib-v36-primal-copt-validation-20260908/SOURCE.md`)
- Reproduction scripts (source path: `docs/comparisons/miplib-v36-primal-copt-validation-20260908/scripts`)

To rerun the COPT checks here, obtain the missing official `sing17.mps.gz` following SOURCE.md and run the command below.

```bash
python scripts/copt_validate_primal.py \
  --manifest manifest.json \
  --root ../../.. \
  --output-dir reproduced-copt-1e-9 \
  --tolerance 1e-9 \
  --time-limit 300
```
