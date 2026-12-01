# 3. ramos3

**Adopted lower bound: 156; old COPT PDF lower bound: 146.482178; numerical difference: 9.517822.**

**Verdict: passed. Evidence type: local exact combinatorial proof plus exhaustive finite checks.**

Exclude a ternary radius-one covering code of size 155, proving objective≥156.

**Proof argument:**

1. Identify every original-MPS row as radius-one covering on F₃⁷. There are 2187 binary variables; the objective counts selected points, and each point requires itself or one of its 14 distance-one neighbors to be selected. A cover with at most 155 points can be enlarged to exactly 155, so it suffices to exclude the latter.

2. Partition by three coordinates into fibers of 27 points. Cover counting gives k₄+Σ(i≥5)(7i−27)k_i≤58, which yields fiber size≤12 and total weight W≤7. Establish the local charging inequality T(v)+H(v)≥0 on lines of F₃⁴.

3. Summing globally gives −28≥−4W≥−28, forcing equality in every intermediate inequality. Combined with saturated covering, every large fiber misses at least two internal points, giving k₄+10k₅+17k₆+24k₇≤58. The only remaining large-fiber size patterns are (5,7,7) or (6,6,7).

4. Equality forces the three large fibers to have pairwise distance 4; normalize them to 0000, 1111, and 2222. The distance-two-neighbor condition then constructs a three-point line with charge g≥1, whereas global equality requires g=0. This contradiction excludes a 155-point cover.

**Checks actually performed:** Checked the original 2187 rows and 32805 nonzero coefficients. Exhaustively enumerated 534100 states for center 0 and 517931 states for center 1, checking the equality cases and final cardinality classification. verify_ramos_complete.py exited with code 0. The checker establishes finite lemmas only; the global summation and final contradiction are a separately reviewed complete mathematical argument.

**Scope and qualifications:** The exact global lower bound 156 passes review. It is not inferred by extrapolating a local exclusion, and this does not claim that the optimum equals 156.

**Key sources:**

- [Complete combinatorial derivation](../proofs/ramos3-complete-proof.md)
- Complete verification entry point (source path: `docs/dual-bound-audit-2026-09-14/checks/verify_ramos_complete.py`)
- Finite-lemma enumeration (source path: `docs/dual-bound-audit-2026-09-14/checks/ramos_local_lemmas.py`)
