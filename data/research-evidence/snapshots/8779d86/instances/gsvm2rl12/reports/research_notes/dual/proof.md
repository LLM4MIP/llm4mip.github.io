# gsvm2rl12: model mappings and evidence levels

The unchanged original MPS has SHA-256 `65b57e777eca3865e0220139fbac6f054cf344c5e1e6eeb48b07d56c47b31bf4`. Its 500 integer variables have bounds zero and one. In source notation, the objective is `sum(s) + sum(C_i xi_i + Z_i z_i)`, with `s_j >= |u_j|`, `0 <= xi_i <= 2`, and margin rows `K_i u + y_i b + xi_i + 100 z_i >= 1`. The literal objective coefficients are preserved; the almost-equality `Z_i = 2 C_i` is never silently substituted.

## Feasibility and public records

The repaired public witness has exact objective `10951928179359842027598439647890295010619 / 500000000000000000000000000000000000000`, approximately 21.903856358719684. Repairing its decimal residuals is not a material primal improvement. The contradictory number 59.57025 in another public field is not a valid replacement for this checked incumbent. The primal task separately records all candidate searches and its final best witness.

## Rank reduction is an outer relaxation

Numerically the kernel has rank ten, but its literal decimal entries are not assumed to have exact rank ten. Ten original rows form B; rational coefficients A and exact residuals E satisfy K = AB + E. For each row an outward bound epsilon_i >= ||E_i||_infinity is computed. Define w = B u and q = sum(s). Replacing K_i u by A_i w + epsilon_i q weakens the margin because |E_i u| <= epsilon_i q. Every original feasible point therefore has an equal-cost image in the reduced model. A feasible point of that outer model is only a candidate for original repair and validation.

## Source-valid loss and disjunctive cuts

For each support, nonnegative rational lambda has sum one and cancels the intercept: sum(lambda_i y_i) = 0. The residual norm kappa = ||sum(lambda_i K_i)||_infinity is recomputed from original decimal literals, using integer arithmetic.

Let loss_i = C_i xi_i + Z_i z_i. If L <= min(Z_i) on the support and L max(lambda_i/C_i) <= 1, then `sum(loss_i) + L kappa q >= L` is valid. If any supported sample is excluded, its loss already pays L. Otherwise the original margins imply `sum(lambda_i xi_i) + kappa q >= 1`.

The stronger disjunctive form is `sum(z_i) + sum(lambda_i xi_i) + kappa q >= 1`. Any z_i equal to one satisfies it immediately. With all supported z_i zero it is the nonnegative combination of original margins just described. Upward rounding of lambda and kappa preserves validity because xi and q are nonnegative.

The exact global certificate is a nonnegative rational combination of these inequalities whose aggregate coefficients are no larger than the original objective coefficients. `gsvm12_dual_portable_replay.py --certificate-tag indicator4495 --out replay.json` independently re-derives every used cut from the original MPS and verifies that aggregation, without a solver or third-party Python packages. It also checks the complete original feasible witness. This certificate is independent of numerical rank assumptions and of the incumbent cutoff.

## Exact-certified Big-M reduction under a cutoff

A strictly feasible original witness costs less than U = 21.903857, so the global optimum can be studied within the original objective cutoff U. Norm and feature bounds follow from q <= U; finite intercept bounds follow from one positive and one negative original margin. All these boxes are independently checked.

For each row, a numerical LP supplies candidate multipliers, then exact arithmetic checks a lower bound on its reduced-model margin excluding M z. For constraint multipliers y with valid signs and residual r = c - A^T y, the finite-box certificate is `y^T rhs + sum(min(r_j lower_j, r_j upper_j))`. This is a valid lower bound whether or not the numerical LP solved optimally. A certified lower l permits M >= max(0,1-l); the serialized coefficient rounds outward. Of 500 queries, 498 yielded checked certificates and 291 tightened M; two timed-out queries retained M = 100. `obbt_tight.validation.json` binds the original witness, model, boxes, and certificate file hashes.

These M values apply to the reduced expression A_i w + y_i b + epsilon_i q. They must not be copied unchanged into the original K_i u expression. A bound D from the cutoff model transfers as min(U,D) to the original problem.

## Decomposition and numerical evidence

Five disjoint 100-sample blocks each pay one fifth of the norm and exactly their own sample losses. Every original feasible point maps to all five blocks at equal summed cost, so summing five global component bounds gives an original global bound. A component bound alone is not an original global bound. The conditional variants retain more global geometry and the certified cutoff; their sum transfers through min(U,sum).

A final Lagrangian probe prices the common intercept with exact prices 1/200, -1/800, -1/800, -1/800, -1/800. Their sum is zero, so the mapped total objective remains the original objective. An unpriced component bound cannot be mixed with a priced component bound without adding a valid lower bound for its price term. The fallback uses the independently certified finite intercept box.

Component MIP bounds and full-model solver bounds remain numerical evidence. Lifting a numerical component bound into a cost cut does not create an exact branch-tree proof; subtracting a small margin does not change that distinction. The final summary reports numerical and independent exact bounds separately. No global optimality claim is made unless the original strict incumbent and an accepted global bound meet.

## Execution and limitations

The actual primal and dual skills were read and followed. The ledger records original baselines, structure-derived model changes, short probes, pivots, failures, numerical runs, and exact checks. COPT is the primary backend with zero relative/absolute gap tolerances and 1e-9 feasibility/integrality tolerances. Gurobi is a complementary single-core local backend. Helpers share local CPU6 or remote CPUs89–95; these are at most eight allocated physical cores in total.

The Python campaign guard does not monitor native COPT CLI processes. Native trials instead use explicit solver time limits, an installed external timeout, bounded local SSH control, and process snapshots. Resource records distinguish physical-core eligibility from measured CPU use. Older phases have partial sampled accounting; later native trials additionally save `/usr/bin/time` output. Full search, model development, and validation share the task time budget. Mathematical certificates are prepared for independent checking but have not been formalized in Lean.
