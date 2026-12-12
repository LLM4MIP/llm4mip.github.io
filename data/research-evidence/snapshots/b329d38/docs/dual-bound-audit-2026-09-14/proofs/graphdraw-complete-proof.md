# Complete exact lower-bound proofs for two graphdraw instances

This independent argument proves **graphdraw-mainerd ≥31,882** and **graphdraw-opmanager ≥58,950**, also establishing the previous claims of 31,769 and 58,625.5. These are new global lower-bound proofs, not verification of the authenticity of missing logs or claims of optimality.

## 1. Necessary geometric conditions from the original MPS

The independent checker rereads each original MPS and checks the objective, zero constant, coordinate domains, four-way binary separation variables and separation rows for every rectangle pair, absolute-distance rows for relation edges, and distance-sum lower-bound rows. mainerd has 31 rectangles and 465 pairs; opmanager has 48 rectangles and 1,128 pairs.

Let s_(a,i)>0 be rectangle i's size along axis a, and x_(a,i) its original coordinate. Define doubled center q_(a,i)=2x_(a,i)+s_(a,i). The original four-way separation rows ensure that every pair satisfies at least one of the following four inequalities:

q_(r,j)−q_(r,i)≥s_(r,i)+s_(r,j); the reverse direction; and both directions along axis c.

For each relation edge e={i,j} with objective cost, define d_(a,e)=2 dist_(a,e). The checker verifies that the two original absolute-value rows have RHS values equal to plus and minus half the size difference, implying

**d_(a,e)≥|q_(a,i)−q_(a,j)|.**

The original DistSumLB row additionally gives d_(r,e)+d_(c,e)≥b_e, where b_e is twice the original RHS. The objective is exactly

**F=K Σ_e[d_(r,e)+d_(c,e)]+Σ center_dist.**

mainerd has K=63 and opmanager has K=83. Their original CenterDistSumLB rows bound the final term below by 67 and 103 respectively. Other constraints may be omitted because a relaxation to necessary conditions still covers the original feasible set.

## 2. Small rectangle groups give additive global inequalities

Form a group from one central rectangle and several relation neighbors. Retain all within-group pairwise non-overlap constraints, but charge only distances on relation edges from the center to its neighbors. All rectangle positions in the group remain variable; none are fixed to an existing solution, and no restriction limits how many rectangles may move.

Translate the group center q to 0 without changing distances. The other q values remain in a conservative finite box, and d has finite upper bounds. From the original coordinate and dist bounds, the checker proves individually that every translated projection of an original feasible solution lies in this box; coordinate domains are not narrowed heuristically. The mainerd q box is [−200,200] and its d box [0,400]; opmanager uses [−1000,1000] and [0,2000].

Any valid lower bound on the group's minimum distance sum therefore also applies to the original problem. Groups may share rectangles, but **must not charge the same cost-bearing relation edge twice**. The checker explicitly verifies pairwise disjoint charged-edge sets; ungrouped edges retain the original b_e.

## 3. Complete branching and rational bounds for each group

Each certificate starts at a root with no separation directions preselected. When a rectangle pair needs separation, four children are generated, adding the four directions from Section 1. Every original feasible projection belongs to at least one child; overlap is allowed, omission is not. The checker verifies all four children, rejects cycles, reused or unvisited nodes, and independently reconstructs each branch constraint.

After fixing some separation directions, the remaining model is a bounded linear relaxation min cᵀz, Az≤b, l≤z≤u. A leaf stores only rational multipliers y≤0. Let r=c−Aᵀy; for any feasible z in that leaf,

**cᵀz=yᵀAz+rᵀz≥yᵀb+Σ_j min(r_j l_j,r_j u_j).**

The checker evaluates the right-hand side term by term with Fraction. This is a rigorous lower bound without floating-point tolerance. Taking the minimum of all leaf bounds for a group, together with complete branch coverage, gives a globally necessary inequality for that group.

All leaves in the eight final certificates use this dual argument, without relying on a solver infeasibility status. Candidate search and multiplier discovery used floating-point optimization, but the checker imports no optimization library and trusts neither candidate targets nor OPTIMAL flags. The final bounds are exact integers.

## 4. Combining the mainerd groups

| Group center | Sum of original edge bounds (doubled distance) | Certified group bound | Gain | Tree nodes |
|---|---:|---:|---:|---:|
| location_attributes_values | 47 | 51 | 4 | 189 |
| occurrence_attributes | 41 | 45 | 4 | 77 |
| sample_attributes | 58 | 67 | 9 | 969 |
| termlists_terms | 38 | 40 | 2 | 197 |
| users | 47 | 50 | 3 | 197 |

The five groups cover 16 distinct relation edges; the other 17 edges retain their original bounds. The doubled-distance lower bounds over all original relation edges sum to 483, so

**F≥63×(483+4+4+9+2+3)+67=31,882≥31,769.**

The five certificates have 1,629 nodes in total and all pass verification.

## 5. Combining the opmanager groups

| Group center | Sum of original edge bounds (doubled distance) | Certified group bound | Gain | Tree nodes |
|---|---:|---:|---:|---:|
| devicepackagetograph | 34 | 44 | 10 | 53 |
| elementavailabilityhourly2012_02_08_17 | 53 | 71 | 18 | 637 |
| protocoldetails | 49 | 72 | 23 | 1,529 |

The three groups cover 11 distinct relation edges; the other 43 edges retain their original bounds. The doubled-distance lower bounds over all original relation edges sum to 658, so

**F≥83×(658+10+18+23)+103=58,950≥58,625.5.**

The three certificates have 2,219 nodes in total and all pass verification. This proof does not require the previously missing global log for 58,625.5.

## 6. Replay

```powershell
python docs/dual-bound-audit-2026-09-14/verify.py
python docs/dual-bound-audit-2026-09-14/verify.py
```

The checker uses only the Python standard library. Certificates are in checks/graph_star_proofs and checks/graph_op_star_proofs; execution results are checks/graphdraw-mainerd-completed.json and checks/graphdraw-opmanager-completed.json. Rejection tests cover a certificate missing a separation direction and multipliers with incorrect signs.

The complete trusted process consists of this argument, the original MPS, eight finite certificates and the independent checker. The group-model bounds apply globally because they are projection inequalities valid for every original solution and are combined without double charging; restricted-neighborhood optima are not promoted to original-model lower bounds.
