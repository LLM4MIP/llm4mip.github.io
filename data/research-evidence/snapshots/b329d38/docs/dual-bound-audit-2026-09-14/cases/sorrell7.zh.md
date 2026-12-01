# 4. sorrell7

**Adopted lower bound: -210; old COPT PDF lower bound: -223.02692; numerical difference: 13.02692.**

**Verdict: passed. Evidence type: local exact combinatorial proof plus full-model checks.**

Convert an original solution to a set of binary strings and count by weight layers to obtain at most 210 strings.

**Proof argument:**

1. The original 2048 binary variables represent 11-bit strings, and the objective is minus the number selected. The 78848 rows repeat each of 39424 conflict edges twice: strings at distance 1, or at distance 2 with equal weight, cannot both be selected.

2. The weight-0/1 layers contain at most one string; replacing it with the all-zero string does not reduce cardinality. Likewise replace the weight-10/11 endpoint with the all-one string. These contribute 2 strings in total, leaving weights 2…9 to bound.

3. Append 1 and 0 respectively to adjacent weight layers, obtaining length-12, constant-weight sets with distance at least 4. The bound A(n,2)≤⌊n/2⌋ and the counting recurrence A(n,w)≤⌊nA(n−1,w−1)/w⌋ give A(12,3)≤20 and A(12,5)≤84.

4. Repeat the bounds for complements to get a₂+a₃≤20, a₄+a₅≤84, a₆+a₇≤84, and a₈+a₉≤20. Every layer is counted once, so |C|≤2+20+84+84+20=210, and the original objective is ≥−210.

**Checks actually performed:** Checked the full original conflict graph, negative objective, zero constant, and binary domains. Recomputed the integer-flooring chain and weight-layer coverage coefficients; verify_sorrell_complete.py exited with code 0. Reviewed step by step why replacement does not reduce cardinality, appended bits preserve distance, and the bounds can be summed globally. Partial lemma outputs from the checker are not treated as the entire proof.

**Scope and qualifications:** The exact global lower bound −210 passes review. No feasible 210-string set or closure of the original optimum is claimed.

**Key sources:**

- [Complete combinatorial derivation](../proofs/sorrell7-complete-proof.md)
- Original-graph and formula checker (source path: `docs/dual-bound-audit-2026-09-14/checks/verify_sorrell_complete.py`)
