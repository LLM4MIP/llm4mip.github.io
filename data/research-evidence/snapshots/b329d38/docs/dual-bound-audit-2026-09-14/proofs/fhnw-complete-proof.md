# Five fhnw instances: complete shared proof from the original MPS to exact lower bounds

Applies to paira100, paira200, pairb200, paira400 and pairb400, whose full names all begin with fhnw-schedule-. Per-instance values, certificates and feasible solutions are in exact_five_results.json. The common argument is stated once below, but all original-model conditions and certificates are replayed separately for each instance.

## 1. Necessary scheduling conditions from the original model

The original variables include binary selections z_i, start times s_i and binary ordering variables. The checker matches every relevant row against the original MPS coefficients, senses, RHS values and variable bounds. It verifies minimization, a zero objective constant and an objective containing only selection variables.

For each pair of jobs, PairA has

s_i−s_j−n y_ij≤−p_i^(ij), −s_i+s_j+n y_ij≤n−p_j^(ij).

When y=0, the second job follows the first; when y=1, the order is reversed. Selected jobs also satisfy s_i≤b_i−n, derived from n z_i+s_i≤b_i, and the original start-time upper bound. Explicitly fixed z_i=0 jobs are excluded.

The three PairB AND rows force a_ij=1 when both jobs are selected. The other two rows then reduce to

s_i−s_j−2y_ij≤−p_i^(ij), −s_i+s_j+2y_ij≤2−p_j^(ij).

The binary ordering variable still separates selected jobs pairwise. The start-time lower bound is release r_i and the upper bound is latest start ℓ_i; ℓ_i must not be interpreted as a completion deadline.

Because literal decimal exports differ in their final digits, define each job duration p_i as the minimum duration implied by all relevant pairwise rows. The checker computes this exactly with Fraction and verifies p_i>0. The selected intervals [s_i,s_i+p_i) of every original feasible solution are therefore pairwise disjoint: each original pairwise separation is at least the corresponding p_i.

## 2. Construct a globally valid relaxation

Set D=max_i(ℓ_i+p_i), taking the maximum only over jobs not explicitly fixed to zero. Every selected shortened interval finishes by D. For each observed release value t, selected shortened intervals with r_i≥t lie in [t,D] and are disjoint, hence

**Σ(i:r_i≥t)p_i z_i≤D−t.**

These are the release-suffix inequalities used by the certificates. D, p, r and the RHS are constructed directly from the literal rational values in the original MPS, without historical proof MPS files, old energy cuts or floating-point D_safe. They relax the original problem and cover every original feasible solution, rather than restricting a neighborhood.

Rewrite the original minimization objective Σ c_i z_i as maximization of profit Σ q_i z_i, with q_i=−c_i. Proving that this binary relaxation has profit at most U implies original objective≥−U.

## 3. Complete binary branching coverage

The certificate root fixes no variables. Each branch selects an unfixed job j and records both children z_j=0 and z_j=1. The checker derives the fixed state along the tree rather than trusting certificate-reported states; duplicate nodes, cycles, invalid indices, repeated branching variables and unvisited nodes are rejected.

Every binary selection vector therefore follows a unique root-to-leaf path, so no original solution is omitted. The branching contains no local-neighborhood restrictions.

At a leaf, let O be the set fixed to 1 and F the free set. The original suffix matrix A is nonnegative, with remaining capacity b′=b−Σ(j∈O)A_j. If any row has b′<0, the remaining nonnegative free variables cannot satisfy it, and the leaf is rigorously infeasible.

## 4. Exact weak-duality proof at each leaf

Every other leaf records nonnegative rational row multipliers y. The checker independently defines each free variable's upper-bound multiplier as

u_j=max(0,q_j−Σ_r y_r A_rj).

Then yᵀA_j+u_j≥q_j and u_j≥0. Using A_F z_F≤b′ and 0≤z_j≤1 gives

Σ(j∈F)q_j z_j≤yᵀb′+Σ(j∈F)u_j.

Adding fixed profit Σ(j∈O)q_j gives the leaf profit bound U_leaf. Every addition, multiplication and comparison uses Fraction rational arithmetic. The reliability of the multiplier generator is irrelevant to this inequality, and negative multipliers are rejected.

Take U=max U_leaf over all non-infeasible leaves. Complete branch coverage then proves relaxation profit≤U and hence **original-MPS global lower bound≥−U**. The checker does not rely on the candidate generator, solver status, a complete flag or numerical gap.

## 5. Closure with an exact feasible solution

Archived/reconstructed solutions are also checked row by row in the original MPS: variable bounds, all rows and integrality have zero violation. Reading original coefficients and evaluating feasibility use the Decimal Inexact trap, so any operation requiring rounding fails rather than rounding a small residual to zero. Each of the five instances satisfies exact feasible objective=certified lower bound, establishing the original-MPS optimum.

| Instance suffix | Exact lower bound=exact feasible objective |
|---|---:|
| paira100 | −15.113116512593401992 |
| paira200 | −19.36996120464520581 |
| pairb200 | −19.36996120464520581 |
| paira400 | −36.276966742368865136 |
| pairb400 | −36.276966742368865136 |

Strict citations must use the table values or round downward. Some floating-point values printed elsewhere in the repository are slightly above these optima when interpreted literally as exact decimals; tolerance does not make those literal values rigorous lower bounds.

## 6. Replay and trusted scope

```powershell
python docs/dual-bound-audit-2026-09-14/verify.py
```

The entry point reads the original MPS files, five compressed JSON certificates and five feasible solutions, checking 7,699 tree nodes altogether. No commercial solver is required. Python -O/-OO is prohibited, and the program explicitly rejects execution with assertions disabled. Separate rejection tests cover damaged branches, negative multipliers and incorrect model parameters.

The trusted base consists of the mathematical argument above, Python integer/rational arithmetic and the public short checker; this is not a Lean/Coq formal proof. The candidate generator used floating-point LP, but neither it nor its solver belongs to the certificate checker's trusted base.
