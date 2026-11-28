# Exact optimum of proteindesign121hz512p19: 3382

The claim applies to the original MPS with SHA-256
`edec4a628aa744c36c63a3f42c21491ecd6ede6eeaab93a27020d78f04de0e8f`.
It is an exact integer certificate with an exact rational feasible solution,
not a conclusion inferred from a small MIP gap. It has not been formalized in Lean.

## 1. Mapping every original feasible point to a table labeling

`protein_dual_source_audit.py` reads the original compressed MPS and checks
every column coefficient, all 301 equality rows, all 2,589,931 integer
columns and the nonnegative bounds. It checks the original model digest and
the digests of `compact_tables.npz` and `compact_mapping.json`.

There are 12 shared label variables, 78 cost variables, one objective variable,
and 2,589,840 table selection variables. Each of 12 unary tables contains all
198 labels; each of 66 pair tables contains all 198 x 198 ordered pairs.
Every table has a partition equality with right hand side one. Its selection
variables are nonnegative integers, so exactly one entry is selected.
Coordinate equalities equate the selected labels to the corresponding shared
label variables. Cost equalities equate each table cost to its selected entry.
The last equality makes the minimized integer objective the sum of all costs.
Thus every original feasible solution has an energy

    E(x) = sum_i U_i(x_i) + sum_{i<j} C_ij(x_i,x_j),  x_i in {0,...,197}.

Additional original upper bounds may restrict these labelings. Dropping those
bounds is a relaxation and therefore safe for a lower-bound proof. No converse
mapping is needed. Feasibility of the upper bound is checked directly in the
original model.

## 2. Integer reparameterization

Let S = 1,000,000. The certificate gives integer messages m_ij,i(a) and
m_ij,j(b). Define

    A_i(a) = S U_i(a) + sum of incident messages at label a,
    B_ij(a,b) = S C_ij(a,b) - m_ij,i(a) - m_ij,j(b).

The messages cancel exactly for every labeling. Let

    L = sum_i min_a A_i(a) + sum_{i<j} min_{a,b} B_ij(a,b),
    alpha_i(a) = A_i(a) - min A_i,
    beta_ij(a,b) = B_ij(a,b) - min B_ij.

All residuals are nonnegative integers and

    S E(x) = L + sum_i alpha_i(x_i) + sum_{i<j} beta_ij(x_i,x_j).

The independently recomputed L is 3,379,549,571, yielding the initial exact
integer lower bound ceil(L/S) = 3380. The certificate is valid independently
of how the messages were found; the min-sum diffusion search is not trusted
by the checker.

## 3. Excluding every objective value at most 3381

If E(x) <= 3381, the sum of residuals must be at most
K = 3381 S - L = 1,450,429. Initially a label with alpha_i(a) > K is impossible.
For current domains D_i, let

    H(D) = sum_i min_{a in D_i} alpha_i(a)
           + sum_{i<j} min_{a in D_i,b in D_j} beta_ij(a,b).

Every residual energy over these domains is at least H(D). For a fixed label
x_i = a, replace the unary minimum at i by alpha_i(a), and replace every
incident pair minimum by its minimum with x_i fixed. The resulting number
is also a lower bound. A label is removed only when this lower bound exceeds
K. An empty domain or H(D) > K excludes the current domain product.

The finite certificate recursively applies those sound eliminations. At an
internal node it partitions on one variable and lists every remaining label
exactly once. Its complete 63-node tree has only excluded leaves. Therefore
no labeling, and consequently no original feasible solution, has objective
at most 3381. The original objective is integral, so its value is at least 3382.

`protein_dual_verify.py` reconstructs all factors using Python arbitrary-
precision integers, recomputes every elimination and checks complete branch
coverage. Neither a solver, NumPy arithmetic, a search time limit, nor an
unverified solver infeasibility status is used to accept the certificate.

## 4. Matching original feasible upper bound

`primal/best.sol`, SHA-256
`e448968cb12dac73e0eead7f56716fda667eaf520f646098377a1cdcbdbf415e`,
contains all original variables. The original-model Fraction checker reports
objective 3382 and exactly zero row, bound and integrality violations.
Thus the original minimum equals 3382. The solution is the verified public
baseline; primal improvement is zero. The contribution is the global proof.

## 5. Numerical baseline and interpretation

The fresh original-model COPT 8.0.4 baseline used seven remote threads,
RelGap = AbsGap = 0 and FeasTol = IntTol = 1e-9. Its 300-second run ended at
the time limit with primal 3382 and numerical global bound 3216.3519470641572.
The later exact bound 3382 comes from the source audit and finite certificate,
not from that solver run. Original logs, actual parameters and API results are
retained separately. Actual early-closure times are recorded rather than
represented as a completed two-hour search.

Background sources: [MIPLIB instance](https://miplib.zib.de/instance_details_proteindesign121hz512p19.html)
and [MiniZinc benchmark family](https://github.com/MiniZinc/minizinc-benchmarks/tree/master/proteindesign12).
The proof relies on the hashed MPS, not on potentially stale website statistics.
