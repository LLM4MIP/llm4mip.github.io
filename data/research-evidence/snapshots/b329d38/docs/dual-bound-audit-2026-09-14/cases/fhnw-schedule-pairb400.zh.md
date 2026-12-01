# 11. fhnw-schedule-pairb400

**Adopted lower bound: -36.276966742368865136; old COPT PDF lower bound: -98.8384308; numerical difference: 62.561464057631134864.**

**Verdict: passed. Evidence type: local exact branching dual certificates plus an exact original-MPS feasible point.**

Use a safe release-suffix relaxation, complete 0/1 branching, and weak duality at the leaves; close with an original-model feasible witness.

**Proof argument:**

1. Reconstruct this instance’s PairB three-row AND constraints and the two separation rows activated by selection directly from the original MPS. Using the literal rational coefficients, take each job’s minimum positive pairwise separation as duration p_i. Check release r_i, latest start ℓ_i, and the original explicit zero fixings. The shortened intervals [s_i,s_i+p_i) of any originally selected jobs are pairwise disjoint.

2. Define D=max(ℓ_i+p_i) and consider only jobs not explicitly fixed to 0. For every release value t, Σ[r_i≥t]p_i z_i≤D−t is necessary for every original feasible point. Latest start is not mistaken for completion deadline; dropping other conditions gives a safe relaxation.

3. Rewrite negative costs as rewards q=−c. At each split, the certificate includes both z_j=0 and 1. The checker propagates fixings along the tree and rejects a missing branch, a cycle, or a duplicate node. A leaf with negative residual capacity is strictly infeasible. Otherwise check nonnegative rational multipliers y and upper-bound multipliers u_j=max(0,q_j−A_jᵀy).

4. Each leaf’s reward is ≤ fixed reward+yᵀb′+Σu_j. Negating the maximum leaf reward U over the tree gives original objective≥-36.276966742368865136. A feasible witness attaining that value is checked against every original-MPS row, establishing exact LB=UB as well as the lower bound.

**Checks actually performed:** The complete certificate for this instance was replayed and exited with code 0: 3145 tree nodes. The original feasible witness was checked against 399096 constraints, with zero row, bound, and integrality violations. Arithmetic uses Fraction/high-precision Decimal with implicit rounding prohibited. The five instances contain 7699 nodes in total; common logic was reviewed once, while each instance’s parameters, domains, and original rows were checked separately.

**Scope and qualifications:** Use the certified value. The last digits of the old headline were too high; its literal decimal cannot be restored as a rigorous lower bound. The final proof does not depend on the withdrawn old energy cuts or floating-point D_safe. The exact tree certificate is a subsequent completion, not a purported replay of the old search trajectory.

**Key sources:**

- [Common mathematical argument and instance-specific certified values](../proofs/fhnw-complete-proof.md)
- Original-MPS mapping and tree checker (source path: `docs/dual-bound-audit-2026-09-14/checks/verify_exact_suffix_certificate.py`)
- Complete certificate for this instance (source path: `docs/dual-bound-audit-2026-09-14/checks/exact_suffix/pairb400.json.gz`)
- Replay and primal records for this instance (source path: `docs/dual-bound-audit-2026-09-14/evidence/package/reviewer-reruns/portable_exact_replay.json`)
