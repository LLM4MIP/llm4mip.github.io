The paths below are relative to the extracted `sutlej-dual-proof-v1.zip`, not to this published directory.

# Sutlej: source-to-path lower bound and closure

The original model is a minimization problem. The standard-tolerance public witness has objective -1048730.9379120774, but contains integer deviations up to about 6.745e-6. A separately retained integer-fixed recourse witness has exact raw-MPS objective -5243654/5 = -1048730.8 and zero row, bound, and integrality residuals under Fraction arithmetic. These are distinct witnesses, not summation variants.

## Original model to a necessary path problem

The source checker rereads the untouched compressed MPS as decimal Fractions. It matches complete rows, rather than checking only selected terms. Ten networks each have one selected start and conservation at 100 customer nodes. All 5050 arcs follow one strict topological order. Thus an integer network is one path to the terminal (or the empty terminal start); disconnected cycles and branching cannot occur. The global customer cover rows prohibit duplicate customer visits. The ten capacity rows, after the checked alias substitutions, count starts plus incoming arcs and limit every path to eight customers.

Two original resource rows per network imply that the sum of selected nonnegative integer arc resources is at most 10000 plus the duration of its first customer. All ten networks have identical resource coefficients. The first/visited aliases and all three inequalities for each of 98010 binary products determine their AND values. Negative arc costs depend only on the destination. Therefore the retained cost of a path is the sum of the destination reward and the first/customer product cost for each customer after the first. All omitted objective contributions have nonnegative coefficients and nonnegative variables. This is a lower-bounding projection, not an assertion that every path collection lifts to the original model.

## Complete resource-constrained pricing

For each of 100 possible first customers, dynamic programming uses (number of visited customers, last customer, accumulated integer resource). At a fixed number/last customer, a label with no larger resource and no larger cost dominates another label. Future transitions depend only on these states. The directed acyclic graph prevents revisits automatically. Every feasible original path is included; a path can terminate only after accounting for its final arc resource. No beam truncation is used.

The producer uses C++ Pareto labels. The independent checker uses Python dictionaries indexed by exact integer resource, integer objective ticks, and a separate sort/dominance pass. Each retained original path cost is rounded downward to a millionth using decimal arithmetic; the raw source checker independently verifies that direction against the original Fraction coefficient sums.

For customer multipliers pi <= 0 and arbitrary branch-equality multipliers lambda, a valid bound is

    sum(pi) + sum(lambda * branch_rhs)
      + 10 * min(0, minimum_reduced_cost_over_all_paths).

The first customer's multiplier is included separately from subsequent transitions. The bound remains valid when the restricted master is not optimal or its route pool is incomplete: all possible paths are priced by the DP.

## Complete branch partition

Branches fix the indicator that first customer f serves customer j to zero or one. This quantity is binary for every original integer solution. Both children are retained. The independent checker first checks the whole tree's exact inherited branch lists, distinct children, absence of missing nodes, duplicate regions, and orphan nodes. It then recomputes the pricing certificate of every required node. It does not use an integer leaf's restricted-master objective as a lower bound.

All original nonzero objective coefficients belong to binary/integer columns and are multiples of 1/5, checked from raw objective tokens. Thus each checked lower bound may be rounded upward to this objective lattice. The resulting full-tree bound is compared with the independently validated strict original witness. The public standard-tolerance objective is retained separately; no negative numerical gap is reported.

## Reproduction and scope

The final portable replay verifies file hashes, the raw source projection, independent root pricing, the full branch tree, and both original witnesses. Optimization logs are retained for provenance. The proof replay itself uses Python's standard library and no solver. Numerical baseline and intermediate solver results remain distinguishable from the independent checks.

The final campaign summary must distinguish search, verification, archive preparation, and waiting for the authorized minimum window. It must not describe the full two-hour role window as two hours of solver search.

