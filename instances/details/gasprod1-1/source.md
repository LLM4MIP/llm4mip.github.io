# gasprod1-1 — numerical global optimum

The lowest serialized point passing the requested **1e-9** original-model checks has objective **291.5265300348231**. The numerical global lower bound is **291.52653003486193**; their signed difference is about **−3.88e-11**, treated as numerical zero. This is solver numerical optimality, not an exact rational optimality proof.

The official best headline is approximately **291.1753206**. Its published vector violates an original row by **9.41575e-6** and therefore is not a feasible baseline under this experiment's 1e-9 requirement. All four downloaded official vectors fail that requirement. Fixing each rounded integer pattern and reoptimizing every original continuous variable produces approximately **291.5265336024**. The final decrease of **3.56758e-6** is numerical polishing; no substantive structural primal improvement is claimed.

Two points are retained:

| File | Objective | Maximum row violation | Bound / integrality violation |
|---|---:|---:|---:|
| `best.sol.gz` | 291.5265300348231 | 8.65836e-10 | 0 / 0 |
| `robust_best.sol.gz` | 291.5265336024065 | 6.83778e-13 | 0 / 0 |

Neither has exact-zero row residuals. Checks use original decimal literals and Python `Fraction` arithmetic, then compare residuals with 1e-9.

## Offline replay

Python 3.10 or newer and the standard library suffice. Run without `-O` or `-OO`; optimized mode is explicitly rejected.

```sh
python verify.py
```

The official 838,936-byte original MPS is included under `input/`; no network or commercial solver is needed. The program checks model and solution hashes, all **10,920 variables**, **4,053 integer domains**, **27,695 rows**, objective sense and constant, both retained solutions, and the public ID4 tolerance discrepancy. Unknown, duplicate or nonfinite solution values fail closed. The parser's only instance-specific extension accepts the original redundant `BV BOUND name 1` syntax; its full matrix/domain/objective interpretation was independently matched to Gurobi13.

It also replays the stock/product and binary-pair-cut proofs directly from the original literals. The three saved branch-model hashes and independently recorded native-model crosswalks are checked against the numerical solver results. These checks validate provenance, structural cut validity and branch coverage. They do **not** re-prove the solvers' branch-and-bound computations or convert a numerical optimum into an exact certificate. Fresh outputs go to ignored `verification_output/`.

## Why the count representation worked

Fresh structural analysis identified 168 repeated blocks of 65 columns and 3,051 binary equivalence classes. Early whole-class crossover and block neighborhoods retained all original continuous recourse but repeatedly stalled with one fractional selector.

Within each block, original rows encode a gated flow `w=q*(1-b)`. The production lower bound `q>=L*a`, with binary `a,b` and positive literal `L`, gives two valid product inequalities. Original stock balance, nonnegative demand, a fixed-zero auxiliary and mode-dependent bounds prove stock never exceeds 610. The source audits replay those implications without a solver.

The decisive representation uses the integer total `N=sum(b)` of the 168 selectors. A redundant integer variable alone was removed by presolve; explicitly separating its values removed the difficult search tail:

| Full original-model branch | Numerical result |
|---|---|
| `N<=17` | Infeasible, COPT8.0.4 |
| `N=18` | Optimum/bound 291.52653003486193, Gurobi13.0.3 |
| `N>=19` | Optimum/bound 342.12173426788445, COPT8.0.4 |

These three branches cover every integer value of `N`. Every original binary domain remained free; only proved-valid stock bounds and cuts were added. Independent crosswalks cover all original variables, rows, coefficients, objective and domains, plus every added row. The count-18 Gurobi model additionally contains 45,108 independently checked binary-pair cuts. COPT independently closed count18 near 291.5265336024, consistent within numerical feasibility effects.

## Budget, failures and evidence scope

Research started at epoch 1791139186 with a 150-minute deadline at 1791148186, including analysis, unsuccessful trials, solving and final checks. Search stopped early because the complete numerical partition closed. The final primal original-model replay finished at epoch 1791143741.356732. Each research stream used seven assigned remote cores plus one local control core; remote helpers shared assigned cores. Affinity snapshots are retained and are not claimed to be a continuous scheduler trace.

COPT used zero relative/absolute gaps, `FeasTol=IntTol=1e-9`, and explicit thread counts. Gurobi used zero gaps, `FeasibilityTol=IntFeasTol=1e-9`, and one thread for count18. Per-run parameter files, logs, model hashes and complete scope descriptions are authoritative.

Retained failures include initial rejection of redundant BV syntax, a missing COPT version attribute in probe metadata, a Windows affinity-wrapper argument error before solving, and long mode-path searches superseded by the count representation. An automatic queue ran several individual count tests after count18 before coordination stopped it; those extra tests are recorded and are not the justification for exhaustive coverage. Time limits and interrupted searches are never treated as infeasibility.

`artifacts/research_primal.tgz` and `research_dual.tgz` are sanitized historical evidence, with complete transformation/omission manifests. All included numerical model, solution and parameter tokens were compared with the private originals. Sensitive metadata and unsupported binary caches were omitted. Historical sanitized scripts are reference material; the standalone `verify.py` and proof scripts are the replay entry points. This package contains the completed research evidence.

The official background is production planning for an industrial gas process. Sources: [MIPLIB instance page](https://miplib.zib.de/instance_details_gasprod1-1.html), [original model](https://miplib.zib.de/WebData/instances/gasprod1-1.mps.gz), [published solution ID4](https://miplib.zib.de/downloads/solutions/gasprod1-1/4/gasprod1-1.sol.gz).
