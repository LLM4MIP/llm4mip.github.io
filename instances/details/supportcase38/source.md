# supportcase38 — completed research

The verified minimization objective improved from **32565.75628454652** (official solution ID 4, independently checked) to **32564.500162611843**. The improvement is **1.25612193468**. The numerical global lower bound is **32476.03269588074**, leaving a **0.271668%** gap. Global optimality remains unproved.

The complete original decimal MPS was checked with Python `Fraction` arithmetic, using feasibility and integrality tolerance `1e-9`. The final vector has maximum row violation `1.0446738451e-12`, bound violation `1.02e-13`, and zero integrality violation. This is tolerance-feasible, not an exact-zero rational feasibility certificate.

## Reproduce the original-model check

Use Python 3.10 or newer, without `-O` or `-OO`; the entry point rejects optimized mode because assertion checks are required. No solver or third-party package is required:

```sh
python verify.py --download
```

Or reuse the unmodified official model locally:

```sh
python verify.py --model /path/to/supportcase38.mps.gz
```

The checker checks both compressed and uncompressed model SHA256 (uncompressed SHA only for plain MPS), the solution hash, all 6,296,679 variable domains, 2,505 integer variables, 4,231,124 rows, and the literal objective. Sparse omitted values are zero. Unexpected variables, duplicates, nonfinite values and unsupported syntax fail closed. A fresh report is written to ignored `verification_output/`.

The model download is 128,289,125 bytes and is deliberately excluded from Git. Checking takes about 3–5 minutes on the research server and requires several GB of RAM; it streams matrix coefficients but retains row/domain/solution data. Downloading requires network access; `--model` does not.

## Methods and limits

Original-model auditing found 167 independent implication chains, each with 15 binary variables and 16 threshold states. Joint threshold neighborhoods initially released up to three million continuous variables while fixing the remaining variables to a verified solution. One neighborhood produced the first improvement; only zero-based group index 4's integer values actually changed, so joint-group necessity is not claimed.

Reoptimizing all original continuous variables at that integer pattern improved the objective further. Full continuous repair of one additional bit of zero-based group index 4 produced the final solution. With all other binary variables fixed, all 16 group-4 thresholds were subsequently solved numerically; this conditional result is not global MILP optimality. Official-vector crossover and LP-guided group pairs produced no further material improvement.

Verified trajectory: `32565.75628454652 → 32564.91155530251 → 32564.554326849717 → 32564.500162611843`.

The global lower bound comes from COPT on the original unrestricted model, not neighborhood bounds. Saved solver logs support that numerical bound; this portable checker does not certify it mathematically. COPT parameters used `RelGap=AbsGap=0`, `FeasTol=IntTol=1e-9`; exact per-run parameters and logs are in the sanitized research archives.

The 150-minute research allocation started at epoch 1791130375. New searches stopped by epoch 1791137875; the final original-model check completed at 1791138080.143285, before deadline 1791139375. Each concurrent research stream had at most seven assigned remote cores plus one local control core; remote helpers shared assigned cores. Recorded affinity snapshots are evidence, not a continuous scheduler trace. Packaging and portable replay are subsequent verification work, not additional optimization.

Failures are retained: a missing builder import path, cancellation-sensitive neighborhood RHS construction (replaced with direct fixed-variable contribution), and a serializer that incorrectly named `ONE_VAR_CONSTANT` as `x0`. The original-model checker rejected that candidate; it was never adopted. A complete variable-name crosswalk repaired the serializer. An empty exported MIP basis was rejected; an explicit LP supplied a usable basis. Time-limited recourse trials are not counted as closed neighborhoods.

The official page describes an unknown application from IBM developerWorks. The current original file has 15,728,584 matrix nonzeros; the official table reports 15,728,600. Explicit zeros do not explain that difference, and no speculative explanation is used.

## Evidence contents

`best.sol.gz` preserves the exact final serialized solution bytes. `reports/` holds the strict baseline/final checks, original-source provenance and completed research summaries. `artifacts/research_primal.tgz` and `research_dual.tgz` are sanitized historical core evidence: numeric solution/model/parameter tokens were checked unchanged, sensitive metadata was removed, and binary caches were omitted. Sanitized historical scripts are reference material, not the portable entry point.

Large generated models, matrix arrays and bases remain in private raw retention with per-file sizes and hashes. Both core omissions and additional publication transformations are explicitly inventoried; these archives are not represented as the complete raw experiment. No commercial solver binaries, licenses or full original model are included. This package contains the completed research evidence.

Official sources: [instance page](https://miplib.zib.de/instance_details_supportcase38.html), [model](https://miplib.zib.de/WebData/instances/supportcase38.mps.gz), [baseline ID 4](https://miplib.zib.de/downloads/solutions/supportcase38/4/supportcase38.sol.gz).
