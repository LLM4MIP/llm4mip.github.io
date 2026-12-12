# sorrell7: complete exact proof of global lower bound −210

Conclusion: every original-MPS feasible solution has objective≥**−210**. Only set counting of binary strings is needed below: no solver, floating-point arithmetic or assumed external optimum. This establishes a lower bound, not that the optimum equals −210.

## 1. Exhaustively confirm the original model

The independent script directly reads the original MPS: all 2,048 variables x_1…x_2048 are binary, the objective is minus the selected count, and there is no constant. All 78,848 rows are binary conflict inequalities −x_i−x_j≥−1, each conflict edge appearing exactly twice; the independently generated 39,424 edges match the original model exactly.

Subtract 1 from each variable index and interpret it as an 11-bit binary string. Conflicts occur exactly at Hamming distance 1, or at Hamming distance 2 with equal weight. Every feasible solution therefore corresponds to a set C where one directed difference between any distinct strings has size≥2. In support-set notation, max(|A\B|,|B\A|)≥2. The objective is −|C|.

## 2. Both endpoints may be retained simultaneously

Strings of weight 0 or 1 conflict pairwise, so at most one belongs to C. Replace these strings with the all-zero string: |C| does not decrease, and no conflict arises with strings of weight≥2. Likewise, replacing strings of weight 10 or 11 with the all-one string does not reduce size or introduce conflict. Both replacements can be performed simultaneously because the all-zero and all-one strings do not conflict.

Thus, if all replaced sets have size at most 210, all original sets also have size at most 210. Let a_j count weight-j strings after replacement; a₀=a₁₁=1 and a₁=a₁₀=0.

## 3. Append one bit to adjacent weight layers

Append 1 to weight w−1 strings of C and 0 to weight-w strings. The resulting length-12, constant-weight-w set has size a_(w−1)+a_w.

Every pair in this set has Hamming distance at least 4. Pairs of the same original weight already cannot have distance 2. Pairs whose original weights differ by 1 would violate the original conflict constraints at original distance 1, so their original distance is at least 3; their appended bits differ, giving distance at least 4. No strings are duplicated.

Let A(n,w) be the largest size of a length-n, weight-w set with pairwise Hamming distance at least 4. Then

**a₂+a₃≤A(12,3), a₄+a₅≤A(12,5).**

## 4. Derive the two required constant-weight bounds from first principles

Weight-2 supports must be pairwise disjoint, since overlap would give distance 2. Hence A(n,2)≤⌊n/2⌋.

For any constant-weight-w set, fix a coordinate, retain supports containing it, and delete it. This gives a length n−1, weight w−1 set with distance at least 4. Every original support is counted by exactly w coordinates, so

**A(n,w)≤⌊n A(n−1,w−1)/w⌋.**

Applying integer rounding repeatedly gives

| Derivation | Rigorous upper bound |
|---|---:|
| A(11,2)≤⌊11/2⌋ | 5 |
| A(12,3)≤⌊12×5/3⌋ | 20 |
| A(9,2)≤⌊9/2⌋ | 4 |
| A(10,3)≤⌊10×4/3⌋ | 13 |
| A(11,4)≤⌊11×13/4⌋ | 35 |
| A(12,5)≤⌊12×35/5⌋ | 84 |

These are counting upper bounds; no construction attaining them is required.

## 5. Sum four inequalities

Bitwise complementation preserves conflicts and maps weight j to 11−j. The two inequalities from Section 3 therefore also hold for the complementary layers, giving

**a₂+a₃≤20; a₄+a₅≤84; a₆+a₇≤84; a₈+a₉≤20.**

Each intermediate weight occurs exactly once, so

**|C|=2+Σ(j=2…9)a_j≤2+20+84+84+20=210.**

Replacement never decreases set size, so this also bounds every original feasible set before replacement. The original objective is negative set size, giving **original-MPS global lower bound −210**.

## Executable verification

```powershell
python docs/dual-bound-audit-2026-09-14/verify.py
```

The script exhaustively checks the original graph, objective and variable domains, recomputes all integer bounds, and confirms that the four inequalities give coefficient exactly 1 on every intermediate layer. This document contains the mathematical argument; the execution record is checks/sorrell-completed.json. Earlier finite optimization probes only helped discover the four inequalities and are not trusted premises of the final proof.
