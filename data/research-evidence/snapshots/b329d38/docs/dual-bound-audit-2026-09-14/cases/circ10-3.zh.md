# 1. circ10-3

**Adopted lower bound: 242; old COPT PDF lower bound: 141; numerical difference: 101.**

**Verdict: passed. Evidence type: transfer of a published computational result.**

The original MPS corresponds to standard CIRC10; its published optimum 242 is then transferred.

**Proof argument:**

1. Interpret an integer-feasible original-MPS point as a double round-robin schedule with 10 teams and 18 rounds. Check the games in each round, home and away assignments, the no-repeater rule, at most 3 consecutive home or away games, and circular distances. Travel variables must record exactly the actual journeys, so the objective equals the standard CIRC10 travel total for every feasible point.

2. The published TIDA* result of Uthus, Riddle, and Guesgen states that CIRC10 was solved to optimality; their optimal-results file explicitly lists CIRC10=242. The checked model correspondence transfers the standard problem’s lower bound 242 to the original MPS.

3. Consequently, every originally feasible point costs ≥242. The archived 242 schedule supplies the matching upper bound, but the lower bound rests on the external optimality computation and cannot follow from that schedule alone.

**Checks actually performed:** The prior audit reconstructed all 42620 rows, 307320 matrix coefficients, 2700 binary domains, and 900 objective coefficients. The corresponding checker and execution records were reviewed. The authors’ ICAPS publication, results file, and 242 schedule were obtained, and their problem definition was checked.

**Scope and qualifications:** The literature transfer passes review. The complete external search was not independently replayed, and the full 14-page journal article was not obtained. Neither the local 242 feasibility log nor the weaker 220 bound serves as the external optimality proof.

**Key sources:**

- Row-by-row original-MPS correspondence (source path: `instances/circ10-3/reports/exact-formulation-audit.md`)
- Executed model-verification log (source path: `docs/dual-bound-audit-2026-09-14/evidence/prior-review/circ-formulation-current.log`)
- Literature and objective-242 source chain (source path: `docs/dual-bound-audit-2026-09-14/evidence/completion/circ_sources/CIRC10_242_SOURCE_CHAIN.zh.md`)
- [Authors’ published PDF](https://cdn.aaai.org/ojs/13576/13576-40-17094-1-2-20201228.pdf)
- Authors’ CIRC10 result (source path: `docs/dual-bound-audit-2026-09-14/evidence/completion/circ_sources/TTPOptimalSolutions_http.txt`)
