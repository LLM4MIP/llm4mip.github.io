# Original-source polygon projection and certified bounds

The original decompressed MPS SHA256 is `5513e8219fdb4af32386ecb0d0c5d297154204545c9fb3970506cdde7c07ec5f`. Every decimal coefficient is interpreted literally as a rational number. No nearby trigonometric coefficient is substituted.

The first 38,047 constraint rows form a 22,248-variable core. All remaining 127,980 continuous variables have zero objective, free domains and partition into 2,370 independent blocks of 54 variables and 82 rows. `projection_map.json` records the complete partition. The source checker verifies all original incidences, domains, rows and boundary definitions.

Each block contains two 11-step chains. A step has the exact form

    x_next = c*x + s*y,
    y_next >= c*y - s2*x,
    y_next >= -(c*y - s2*x).

The three coefficient sequences c, s, s2 differ slightly from ideal trigonometric values and are audited against the original rows. A terminal upper bound on x_next is retained in each derived inequality. The terminal angle inequality is dropped only to obtain a relaxation.

Starting with the terminal expression A=1, B=0, substitute one step backward using a chosen sign sigma:

    A_new = A*c - B*sigma*s2,
    B_new = A*s + B*sigma*c.

The checker requires B >= 0 before every inequality substitution and A_new,B_new >= 0 at the initial boundary. Thus every resulting terminal lower bound is a nonnegative combination of original inequalities and unrestricted combinations of equalities. Choosing signs using a numerical point affects which valid inequality is selected, not its global validity.

At the first boundary, x0 >= a and y0 >= +/-b. The first terminal radius r therefore satisfies r >= A1*a+B1*sigma_b*b. At the second boundary, x0 >= |r| >= r and y0 >= +/-u, while the second terminal is at most v. Eliminating r with A2 >= 0 gives

    v >= A2*A1*a + A2*B1*sigma_b*b + B2*sigma_u*u.

The a,b,u,v expressions are checked against literal original equality rows. Keeping any subset of these inequalities, all core rows, all core domains and the unchanged objective gives a valid global minimization relaxation. There is no claim that a master incumbent lifts to an original feasible point.

Exact interval propagation on the selected projection derives finite bounds for every core variable. Each update identifies one source/previously checked row, the required existing bounds and exact integer rounding when applicable. Continuous bounds round outward. The replay checks every update and matches the complete exported model.

Given sign-valid rational row prices pi, let r_j = c_j - sum_i pi_i*A_ij. The certified minimization lower bound is

    sum_i pi_i*b_i + objective_offset
      + sum_j min(r_j*lower_j, r_j*upper_j).

All operations use fractions. This residual correction remains valid when the numerical LP stops suboptimally. Its floating objective, infeasibility report or residual display is not used as a mathematical certificate. Numerical solver bounds on original or mapped models are reported separately.

Public MIPLIB points are feasible only within reported tolerances. This research does not infer exact infeasibility from their failures or optimality from a small numerical gap. The independent primal task validates candidate original vectors.

## Exact affine and objective transformations

The affine reduction merges only literal two-term unit equality rows. A union records each coordinate as `x = sign * representative + offset`, with sign equal to plus or minus one. It intersects all transformed source domains, substitutes every constraint and the objective using rational arithmetic, and drops only identically satisfied zero rows. Integer coordinates merge only with integer coordinates and an integral offset. Consequently each parent feasible point maps to a derived point of identical cost. Same-root cycle equalities remain in the model for checking; they are never silently discarded. The replay reconstructs the transformation and compares the complete exported MPS.

Objective normalization subtracts exact rational multiples of retained equality rows from the objective coefficients and adds the same multiples of their right-hand sides to the objective constant. Thus the objective is unchanged on every parent feasible point. This operation can improve numerical conditioning without strengthening the mathematical feasible set. Prices from a normalized objective may be transferred to the parent by adding those equality multipliers; the full residual certificate is recomputed after transfer.

## Exhaustive binary splits

A selected retained variable is checked to be integer with literal bounds zero and one. Two child models differ from the audited parent only by fixing that variable to zero or one. Complete exact model comparison proves that these are the two exhaustive cases. Each child's rational price certificate bounds that case only. The global bound is the minimum of the two leaf bounds, with the independently proved parent lower bound available in either leaf. A single fixed-variable leaf is never reported as an original global certificate. The portable replay checks both models and both price certificates before combining them.

## Audited necessary conic relaxation and failed numerical route

For a fold step, the literal coefficient matrix has squared column norms `c*c+s2*s2` and `c*c+s*s` and cross term `c*(s-s2)`. The inequality `2*abs(x*y) <= x*x+y*y` gives the exact lower squared-norm factor `kappa = min(c*c+s2*s2,c*c+s*s)-abs(c*(s-s2))`, which is positive for every source step. Combining all steps and the terminal angular bound gives `K = product(kappa)/(1+t*t)`. Combining the two chains yields the necessary condition `v*v >= K*K*(a*a+b*b)+K*u*u`, with nonnegative v and the original nonnegative a. The QCP export rounds both nonnegative diagonal coefficients downward, giving an outer relaxation; all linking equalities and finite boxes are replayed from the original source.

Although this conic model is a valid necessary relaxation, the numerical QCP and MIQCP trials produced suboptimal roots and weak bounds. Their objective values do not establish exact certificates, and the unproductive runs were stopped with identity-checked process receipts. The accepted independent bounds instead use the linear models and rational residual checks above.

## Restoring terminal-angle information

The first polygon relaxation deliberately dropped each terminal-angle row. The later `terminal` models use it: combine `x_last <= radius` and `y_last <= tau*x_last` with a nonnegative rational multiplier lambda to obtain `(1-lambda*tau)*x_last + lambda*y_last <= radius`. Starting the backward fold recurrence from these two coefficients produces another valid support inequality whenever each required inequality multiplier is nonnegative. Both chains are combined as before, then the exact affine map is substituted.

For an observed sign pattern, all backward coefficients depend linearly on lambda. The maximal admissible endpoint follows by intersecting their rational nonnegativity intervals. One representation rounds this endpoint downward to a decimal; a later representation retains the exact rational endpoint and multiplies the complete row by a positive common-denominator factor and a power of ten. This is exact row scaling, not coefficient rounding. Every selected inequality and its full exported row are recomputed by the checker. Numerical point selection only chooses which valid cuts to add.

## Residual binary groups and aggregate disjunctions

As an additional certificate route, small original binary-row groups are enumerated exactly within their proved domains. Disjoint groups replace the separate box minima of precisely their own variables; no coordinate is counted twice. This gives a valid but very small correction and did not exceed the selected stronger proof. A separate two-case disjunction on an integer sum uses `sum <= k` or `sum >= k+1`, audits both complete leaf models, and combines their exact bounds by minimum. The tested aggregate split also remained weaker. Both unsuccessful strengthening routes are retained with their scope and records.
