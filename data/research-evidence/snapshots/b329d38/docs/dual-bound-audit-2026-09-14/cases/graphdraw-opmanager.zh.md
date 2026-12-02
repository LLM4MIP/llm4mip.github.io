# 15. graphdraw-opmanager

**Adopted lower bound: 58950; old COPT PDF lower bound: 56741.4457; numerical difference: 2208.5543.**

**Verdict: passed. Evidence type: local exact geometric projection and four-direction branching dual certificates.**

Derive small-group rectangle-distance bounds valid for every original layout, then add them without double charging.

**Proof argument:**

1. Use the original-MPS four-way separation and absolute-distance rows to define doubled center coordinates q=2x+s and doubled distances d. Every rectangle pair must separate in one of the positive/negative directions along the two axes, with d_a≥|q_ai−q_aj|. Check the original objective scaling and center-distance lower bounds directly from the original rows.

2. Each group contains a center rectangle and related neighbors. Retain all pairwise separations inside the group, charging only center-to-neighbor cost edges. Every rectangle position remains free. Translate the center to 0 and use the original coordinate/distance bounds to prove the projection lies in the finite box used. Each group bound therefore applies to every original layout, not a local neighborhood with other rectangles fixed.

3. The certificate branches completely over the four separation directions for each rectangle pair. Each leaf is a bounded LP: check rational multipliers y≤0, set r=c−Aᵀy, and compute cᵀz≥yᵀb+Σmin(r_j l_j,r_j u_j) exactly. Take the minimum over all leaves within a group. Cost edges are disjoint between groups; use the original distance lower bounds for the remaining edges.

4. For this instance, 3 groups improve the doubled-distance bound by 10+18+23. Combining them gives F≥83×(658+10+18+23)+103=58950. This is a global original-problem bound and also covers the old claim 58625.5.

**Checks actually performed:** Checked original-MPS geometry, coordinate domains, objective scaling, every relevant relationship edge, and absence of duplicate charging. All 3 certificates, totaling 2219 nodes, were replayed and exited with code 0. Every final leaf uses a rational dual, not a solver infeasibility status. Additional rejection tests deliberately remove a direction or use the wrong multiplier sign.

**Scope and qualifications:** Adopt the new exact bound 58950. This is an additional proof, not a replay of the original 58625.5 search. Earlier local results that move only a limited number of rectangles do not enter the global chain. Optimality is not claimed.

**Key sources:**

- [Complete geometric derivation and combination table](../proofs/graphdraw-complete-proof.md)
- Geometry, branching, and dual checker (source path: `docs/dual-bound-audit-2026-09-14/checks/verify_graph_star_proofs.py`)
- Executed portable replay for this instance (source path: `docs/dual-bound-audit-2026-09-14/evidence/package/reviewer-reruns/portable_exact_replay.json`)
