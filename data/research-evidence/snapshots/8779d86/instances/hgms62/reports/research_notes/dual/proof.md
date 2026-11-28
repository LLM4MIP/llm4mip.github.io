# hgms62: source-bound evidence and remaining gap

Original decompressed MPS SHA256: `0201cd27f6f2e44cb1427f2f9458fdafb9dbd0d3b842067e780f115ec28b9dd2`.
This is a minimization model. The literal production objective coefficient is
`-0.0154839`, not a silently substituted exact reciprocal of 62.

The authoritative accepted values, model hashes, strict witness and grades are
in `final_summary.json`. Neither a small gap nor a feasible public solution is
an optimality proof. Original global optimality is not claimed.

## Original structure and perspective implication

547 binary variables encode 252 maintenance starts and 295 one-hot available
generator counts. The 62 water scenarios share this calendar and have separate
continuous recourse. All variable domains, objective coefficients and row
templates were read from the native model and audited against literal MPS
coefficients. The native sparse matrix omits two explicit zero entries.

For each plant/time/scenario and generator-count state z, introduce copies of
flow U and storage S. Enforce L*z <= copy <= H*z and sum(copy)=original variable.
The physical finite boxes follow from original singleton rows and, where
needed, a negative-flow production plane combined with original storage boxes.
Every original integer point lifts by assigning its U and S to its one active
state and zero to the others. A production plane -Q+aU+bS >= rhs becomes
-Q+aUcopy+bScopy-rhs*z >= 0. All original rows are initially retained. Thus every
original feasible integer point has a feasible extension with identical cost.
`hgms62_dual_perspective_check.py` reconstructs this implication and compares
every exported row/domain/coefficient, not only dimension counts.

## Exact facet pruning

For each production family, exact rational polygon clipping on the outward
physical U/S rectangle identifies planes that can be active on the lower
envelope. Deleting the other planes preserves the production hypograph on that
box. Physical bounds are retained explicitly. The independent checker repeats
the clipping and compares the complete derived model. This is the formulation
used by the strongest completed numerical global MIP bound.

A further pruning stage deletes certain original production planes only after
proving them implied even for fractional states: substitute sum(copy)=U/S,
use the retained perspective plane of the selected state and the other state
boxes, and use one-hot sum(z)=1. The checker explicitly verifies the box rows,
sum rows and one-hot rows supplying the implication. This smaller formulation
was not always numerically easier to solve.

## Complete upstream calendars

The first three plants have 8, 9 and 12,382 distinct feasible Z profiles.
`hgms62_primal_verify_calendars.py` independently enumerates all relevant
original task-start combinations, checks literal source rows and binary
domains, proves the Z links uniquely determine each profile, and checks the
stored representative Y assignment. No incomplete dictionary is called complete.

For each complete plant dictionary, lambda >= 0, sum(lambda)=1 and
Z=sum(profile*lambda) strengthen the relaxation. Original Y variables and all
parent constraints remain in `hull012`. An original integer point lifts by
choosing its matching profile. The representative Y is not fixed in this model.
The fourth plant's much larger sampled dictionary is a primal restriction and
is never used to justify an unconditional dual bound.

The optional logarithmic calendar projection removes only audited private
calendar rows and private zero-cost Y variables. Binary code bits force a
single profile, and the stored original-feasible representative Y supplies an
inverse lift. The complete source mapping checker verifies every removed and
retained dependency. Where used, exact decimal unit scaling substitutes
original hydraulic variable=1000*new variable and divides hydraulic rows by
1000; an independent reverse-token audit checks all coefficients and bounds.
Scaled numerical feasibility is not treated as original exact feasibility.

## Independently checkable lower bound

For a minimization LP with finite proven boxes, any row multiplier vector with
the correct inequality signs gives the bound

    objective_constant + pi*b + sum_j min(r_j*L_j, r_j*H_j),
    where r = c - A^T*pi.

The checker reads every MPS coefficient as a Fraction, projects multiplier
signs, derives missing finite boxes from explicit valid source inequalities,
and evaluates this expression exactly. Nonzero residuals are corrected with
the proven boxes rather than ignored. Solver termination status therefore
does not itself determine whether a saved multiplier vector is useful. The
best accepted exact certificate is replayed from the untouched original model
through every required transformation.

Conditional leaf certificates fix complete calendar selectors. A leaf bound
is never an unconditional global bound. Every case includes its inherited
parent bound; take maximum within each leaf and minimum over all exhaustive
leaves. The initial eight-case simplex pilot and sibling-price transport did
not improve the parent certificate. Transport pairs normalized scenario row
templates and uses an exactly balanced nonnegative 62-by-30 transportation
matrix; it is only a multiplier proposal. Its target-model Fraction checks,
not the sibling objective or transport optimum, supply validity.

The later eight-case barrier trial on the scaled formulation did certify that
plant0 profiles 0, 1, 3 and 7 each have objective lower bounds above the current
strict incumbent. `filtered_scaled` sets only these four profile-lambda upper
bounds to zero. Its exact literal checker compares all remaining domains and
all rows to the parent. This is threshold exclusion, not unconditional model
equivalence: any original point below the recorded threshold must lift into
the filtered model. Consequently the original global lower bound is the
minimum of that threshold and the filtered solver's global lower bound. The
excluded conditional certificates are independently replayed whenever this
route supplies the accepted numerical result.

## Numerical evidence and unsuccessful experiments

Remote original COPT 8.0.4 runs retain actual parameter files, solver logs,
documented global-bound output, process resource usage and task deadlines.
Local COPT initialization failed before model loading (invalid login user).
Approval review rejected a new hgms62 derived-model upload. That operation was
not retried through another channel. Derived-model research used explicitly
recorded local Gurobi 13 runs within the reallocated five local plus three
remote physical-core ceiling, including helpers.

Retained unsuccessful routes include multicut Benders, state-conditioned mass
balance RLT, a complete plant0 calendar perspective lift, full/logarithmic
calendar models with numerical crossover problems, an independent HiGHS LP
pilot, cold calendar branches and transported sibling row multipliers.
Interrupted and time-limited runs retain their status; a weak bound or missing
dual vector is never converted into case infeasibility. Restoring mathematically
redundant production planes and exact unit scaling helped some numerical
root solves without establishing original optimality.

The strict primal witness is validated on all original rows and domains with
zero rational residual. Its construction belongs to the parallel primal task;
the current improvement is numerical polishing of an unchanged integer
calendar. No claim of a materially better maintenance schedule is made.

## Replay

After reassembling and SHA256-verifying any numbered archive parts, extract
the archive and run:

    python -I scripts/hgms62_dual_portable_replay.py --out replay.json

The accepted exact bound and original witness replay use only Python's standard
library. Reproducing numerical solver runs additionally requires the recorded
solver/version/license and parameter files. No Lean formalization is claimed.
