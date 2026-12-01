# ramos3: complete checkable proof of the original-MPS global lower bound 156

Conclusion: every original-MPS feasible solution has objective at least **156**. This argument uses no local-search result or commercial solver and does not directly assume the published bound of 156.

Source attribution: Haas's [original paper](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v14i1r27/pdf/) gives this combinatorial bound. This audit rechecks its covering-count and equality-exclusion ideas, replacing its local classification argument with the local charging inequality and complete integer enumeration below. Code verifies finite arithmetic; the full mathematical derivation from that arithmetic to the global conclusion appears below. This is a mathematical proof with executable checks, not a claim of proof-assistant formalization.

## 1. From the original MPS to covering sets

Interpret the seven-digit ternary representation of integer j as a point in F₃⁷; x(j+1) indicates whether that point is selected. The independent checker confirms every item: all 2,187 variables are binary, all objective coefficients are 1, and there is no constant; row j+1 requires the sum of selections for that point and its fourteen Hamming-distance 1 neighbors to be at least 1. All 2,187 rows and 32,805 nonzeros are checked without additional assumptions.

It suffices to prove that no radius-one covering set C has size at most 155. A set of size below 155 can be extended arbitrarily to exactly 155 points while preserving coverage. Assume henceforth |C|=155 for contradiction.

## 2. Select three coordinates to bound the number of large fibers

Assign each point outside C a covering codeword and partition these assignments into seven disjoint groups according to the differing coordinate. The groups contain 2,187−155=2,032=7×290+2 assignments. The three largest groups sum to at least 872: if their sum were at most 871, the third largest would be at most 290, each remaining group at most 290, and the total at most 2,031, a contradiction.

Move these three coordinates to the end. Points sharing the first four coordinates form a fiber of size 27. Index fibers by v∈F₃⁴, let a(v) count their codewords, and let k_i count fibers with a(v)=i. A fiber's own codewords cover at most min(6i,27−i) non-codewords inside it. The three largest groups are contained in these internally covered non-codewords, so

872 ≤ 6×155 − k₄ − Σ(i≥5)(7i−27)k_i，

equivalently,

**k₄ + Σ(i≥5)(7i−27)k_i ≤ 58。 (1)**

Consequently every a(v)≤12. Define w(i)=0 for i≤4, w(5)=1, w(6)=2 and w(i)=3 for i≥7, and W=Σ_v w(a(v)). Since 22w(i)≤3(7i−27) for i≥5, we obtain **W≤7**.

## 3. Local charging inequality and its complete enumeration scope

F₃⁴ has 108 coordinate lines, four through each point. Write g(L)=Σ(v∈L)a(v)−6. A fiber's 27 points can be covered only from itself and its eight neighboring fibers; each internal codeword covers seven points and each neighboring-fiber codeword covers one. Thus

7a(v)+Σ(u:d(u,v)=1)a(u)≥27，

equivalently, **S(v):=Σ(L containing v)g(L)≥3−3a(v)**.

Let B={v:a(v)≤1}, and let K_j be the lines containing exactly j points of B. For v∈B define

T(v)=S(v)+Σ(L containing v and L∈K₁)g(L),

H(v)=Σ(u:d(u,v)=1)w(a(u))。

Complete finite enumeration gives **T(v)+H(v)≥0**. This is not sampling: the center takes 0 or 1; the other two values on each line range over every unordered pair from 0…12; all unordered combinations of four lines are then examined. Each line retains three integers (g, contribution to T, contribution to H); states merge only when all three agree. Swapping positions within a line and permuting coordinates preserve every checked expression, so nothing is omitted. The only filter is the preceding condition S≥3−3a.

The center-0 check covers 534,100 admissible states, and the center-1 check 517,931. Center 0 has **no equality case**.

## 4. Global summation forces equality at every step

Counting by the number of B points on each line gives the identity

Σ_L g(L)=½Σ(v∈B)T(v)+Σ(L∈K₀)g(L)−½Σ(L∈K₃)g(L)。

On K₀ all three values are at least 2, so g≥0; on K₃ all three are at most 1, so g≤−3. Also Σ(v∈B)H(v)≤8W, since each large fiber has at most eight B neighbors. Hence

**−28=4×155−6×108=Σ_L g(L)≥−½Σ(v∈B)H(v)≥−4W≥−28。**

Every inequality is therefore tight: W=7; g=0 on K₀; T+H=0 at every B point; all eight neighbors of each a≥5 fiber belong to B. Since center 0 admits no equality, all B points have value 1.

Combine W=7 with (1) and enumerate every possible multiplicity for values 5…12: no fiber has a≥8. The multiplicity bounds come directly from (1), without an artificial cutoff. Enumerating actual line values 0…7 rather than merged features then verifies these equality consequences:

- Neighbors of a large fiber have value 1 and S=0: their 27-point coverage count is exactly saturated.
- For a large fiber of value 7, each neighbor's other three lines have pattern (1,2,2); every point at distance 2 from that large fiber therefore has value 2.
- For a large fiber of value 5 or 6, each neighbor meets a point of value≥3 on its other three lines.
- If there are no fibers of value 4 or 5, a value-6 large fiber forces its neighbors' other lines to have patterns (1,2,2), (1,2,2), (1,2,3); points at distance 2 then have value 2 or 3.

The checker exhaustively verifies all nine tight states with a large neighbor; these consequences are not assumed.

## 5. A large fiber misses at least two internal points

Take a large fiber ρ and any line through it. The other two fibers σ₁, σ₂ have unique codewords with last three coordinates κ₁, κ₂. The coverage count for σ₁ is exactly 27 and must cover all 27 points, so no contributions to that count overlap.

The codeword of σ₂ projects into σ₁ at last-three-coordinate value κ₂. If d(κ₁,κ₂)≤1, that projection overlaps the seven-point ball of σ₁'s own codeword, a contradiction. Thus κ₁≠κ₂.

If a codeword in ρ has last three coordinates κ with d(κ,κ₁)≤1, its projection into σ₁ also overlaps the internal seven-point ball, again a contradiction. Internal codewords of ρ therefore cannot cover the point with last coordinates κ₁, nor, by the same reasoning, κ₂. A large fiber internally covers at most 25 points.

Repeat the count in Section 2 with the internal non-codeword coverage bound 25−i for each large fiber, obtaining

**k₄+10k₅+17k₆+24k₇≤58。 (2)**

Together with k₅+2k₆+3k₇=7, the only nonnegative integer solutions are

**(k₄,k₅,k₆,k₇)=(0,1,0,2) or (0,0,2,1).**

The checker also exhaustively enumerates this step. There are exactly three large fibers, of values (5,7,7) or (6,6,7).

## 6. Exclude the final two cases

Among any two large fibers, at least one has value≥6. Their distance cannot be 1 because all neighbors of large fibers have value 1. It cannot be 2 because, for a large fiber of value≥6, points at distance 2 have only values 2 or 3. If their distance were 3, a point at distance 2 from the former and 1 from the latter would be forced to have both value≥2 and value equal to 1, a contradiction. All three large fibers therefore have pairwise distance 4.

Rename the three symbols independently in each coordinate to write the fibers as 0000,1111,2222, and order by value so the last has value 7, the first≤6 and the middle≥6. Take σ=2000. Section 4 gives a τ whose distance from 0000 is 2 and from σ is 1, with a(τ)≥3. Its other nonzero coordinate cannot be 2: otherwise its distance from 2222 would be 2 and its required value 2. It is therefore 1. Permuting the final three prefix coordinates gives τ=2100.

On line {2100,2110,2120}, the last two points are respectively at distance from 1111 and 2222 equal to 2, and both values are at least 2; the first value is at least 3. This line therefore belongs to K₀ with g≥1, contradicting the Section 4 condition g=0 on K₀.

No covering set of size 155 exists, so **the original-MPS global objective≥156**. This does not prove that the optimum equals 156.

## Replay

```powershell
python docs/dual-bound-audit-2026-09-14/verify.py
```

The entry point rereads the original MPS and performs all integer local checks, multiplicity enumeration and the final geometric classification, writing checks/ramos-completed.json. There is no commercial solver or floating-point tolerance. The checkable final derivation consists jointly of this document and two standard-library scripts.
