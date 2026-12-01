# `neos-4555749-wards`: complete-projection closure

The original minimization MPS has 89,147 columns, 51,776 rows and 89,130 integer variables. Its compressed SHA-256 is `852bed3024ba7e7dba728dd73b88e955da3a71975d77afba3fa799d5617a3f9a`. The original feasible witness has objective 3759. A six-thread, roughly 900-second original-model Gurobi pilot gave a global lower bound of 3463.

An independently audited projection merges equal binary variables and eliminates privately defined continuous variables. The resulting model has 45,645 binary variables and 8,274 rows. The source-to-projection audit checks the coefficients, domains and objective, including how a projected assignment is restored to the original model.

## Bound construction

1. Price all 15 private blocks, retain the common variables, use correctly signed multipliers and finite-box lower bounds, and account for coefficient rounding. This gives an original-global lower bound of 3726. Optimality of a finite pattern pool is **not** used as a global bound.
2. The objective is integer. A solution better than the validated 3759 witness must have objective at most 3758. As private block prices are nonnegative integers, their combined price can be at most 32 in that strict-improvement region.
3. Independently check the 15 private blocks' matrices, domains and price objectives. Complete level-by-level optimization of a representative block yields relevant prices `0, 4, 7, 11, 15, 29, 31`; the price-32 case is infeasible. A one-hot encoding represents the complete admissible price set.
4. Checked integer multipliers give the exact column identity

   ```text
   original objective = 3726 + sum(private block prices)
                      + 134*s645 + 64*s646 + 61*s647
                      +  60*s648 + 71*s649 + 264*s650
   ```

   The six `s` variables are nonnegative integer covering-row slacks. Every positive slack costs at least 60, which exceeds the 32-unit budget in the strict-improvement region. Thus all six corresponding covering demands must be equalities in any solution with objective at most 3758.

The original private model is then projected onto six cover counts and an integer price. Exactly 16 classes remain. A complete private-model CP-SAT exclusion test, followed by an independently encoded exclusion test, reports infeasible after excluding those classes. These checks establish class completeness; merely observing 16 classes in a restricted pool would not.

A 15-block integer count relaxation permits any combination of these classes subject to the six total-demand equalities. Gurobi and an independent CP-SAT encoding both report a minimum combined price of 33. The objective identity implies the original-global lower bound `3726 + 33 = 3759`. It meets the original feasible witness, so this study accepts numerical optimality.

## What can be formalized later

To turn the structural part into Lean, parse the original MPS coefficients as rationals and prove: (i) every original feasible point projects to the audited block model; (ii) the displayed objective identity; (iii) all 16 classes cover every admissible private block in the strict-improvement region; and (iv) the finite count model has integer minimum at least 33. The stored solver `INFEASIBLE` or `OPTIMAL` statuses alone are not Lean terms. An exact finite certificate for the two CP/Gurobi claims would have to be generated or the finite searches reimplemented and proved in Lean.

The full frozen dual archive contains the projection ledgers, solver runs, replay scripts and a file-hash manifest. The case README identifies the accepted result and supporting price-tree log. The original Chinese investigation remains in WARDS_NOTES.zh.md.
