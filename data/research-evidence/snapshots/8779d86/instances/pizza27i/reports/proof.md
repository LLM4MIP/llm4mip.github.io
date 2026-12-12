# pizza27i: exact original-model optimum 701882

The proof applies to decompressed MPS SHA256 `ce38eec5dc17432b26bc025353a6b5027863a72ecd5f572e122e0c3859122bef`. It was rederived from the current source. The archived pizza78i study supplied a proof mechanism, not a target value or a transferable certificate.

## Original-model implications

The raw file has 213574 integer variables, 164351 unconditional linear rows and 97742 indicator rows. The MIPLIB statistics include an additional implicit slack for each indicator, explaining the larger 311316-variable and359835-row representation. The native crosswalk checks every original variable domain/objective coefficient, all unconditional matrix entries, and each indicator control, activation value, row sense, RHS and coefficient against Gurobi13.0.3. A conditional row is used only under its actual activation condition.

There are180 principal integer labels in[-4,4]. A complete nine-way binary one-hot equation and a signed-label equation represent each label. Label0 denotes an ordinary purchase, label-k a purchase assigned to voucher k, and label+k a free item assigned to that voucher.

The objective is the sum of180 positive integer prices times binary paid flags. Source rows imply that an unpaid flag forces its principal label positive. Additional paid flags may only increase the objective; the reverse implication is not needed for the lower bound.

The four vouchers have required purchase counts (3,2,3,2) and free-item capacities (5,7,5,7). A positive assigned item forces its voucher active. Unconditional count upper bounds and conditional lower-bound reifications force an active voucher to have exactly its required purchases and at most its free-item capacity. Extreme labels use distinct source reifications: both contradictory membership assignments are checked for all nine possible principal values, for each of180 items.

For every one of16109 unequal-price pairs and every one of the four vouchers, the assignment 'cheaper item purchased, more expensive item free on the same voucher' is ruled out by exact integer interval propagation on that pair's original auxiliary component. There are64436 such checks. The two engines use different residual/rounding implementations; they share the same source obligations and combinatorial theorem. This is a cross-check, not a claim of independent formal verification of the whole software stack.

## Heterogeneous sorted-prefix lower bound

Sort the180 prices nonincreasingly. Within each equal-price block put paid items before unpaid items; the price sequence is unaffected. Let the kth unpaid item have rank r. Let S be the vouchers used by the first k unpaid items. Their total free capacity is at least k. Every purchase assigned to any voucher in S is at least as expensive as that voucher's unpaid item, and therefore belongs to this prefix (ties are paid first). Those purchases are distinct and paid: a negative label cannot be unpaid. Consequently

    r >= k + sum(buy_i for i in S) >= k + B(k),
    B(k) = min{sum(buy_i for i in S): sum(free_i for i in S) >= k}.

All16 subsets S are enumerated exactly. There are at most24 unpaid items. Therefore total savings are at most the sum of prices at ranks k+B(k), for k=1,...,24. Using all24 terms remains an upper bound when fewer items are free because all prices are positive. This deduction holds for every feasible original vector, not merely for a neighborhood or a fixed voucher order.

For this instance the minimizing subsets are nested: use the two (2,7) vouchers, followed by the two (3,5) vouchers. The free ranks are3..9,12..18,22..26,30..34. A greedy assignment with this order is a matching constructive witness; its auxiliaries are reconstructed and independently checked against the entire original MPS.

| k | Minimum purchases B(k) | Free rank lower bound | Price at that rank |
|---:|---:|---:|---:|
|1|2|3|9925|
|2|2|4|9879|
|3|2|5|9876|
|4|2|6|9753|
|5|2|7|9669|
|6|2|8|9627|
|7|2|9|9603|
|8|4|12|9398|
|9|4|13|9360|
|10|4|14|9309|
|11|4|15|9252|
|12|4|16|9216|
|13|4|17|9184|
|14|4|18|9163|
|15|7|22|8839|
|16|7|23|8836|
|17|7|24|8766|
|18|7|25|8710|
|19|7|26|8498|
|20|10|30|8223|
|21|10|31|8091|
|22|10|32|8072|
|23|10|33|8033|
|24|10|34|8019|

Total price919183 minus maximum saving217301 gives the exact global lower bound701882. A fully specified original-model integer vector has exactly that objective and zero rational row, bound and integrality violations. Thus the original global optimum is701882. The public optimum value was not improved; the new contribution is its proof and an independently constructed alternative optimum.

## Checks and reproduction

`python verify.py` verifies this result and safely extracts `artifacts/research_dual.zip`, whose `scripts/pizza27_dual_replay.py` recomputes both source implication audits and checks the complete primal vector using Python standard-library exact arithmetic. It requires no solver license. The original MPS, full vector, both auditors and source hashes are in the portable package.

The indicator checker has six native fixed-point crosschecks, nine malformed/unsupported-input tests and31 pre-existing regression cases. Each interval engine is also compared with exhaustive enumeration on400 small integer conditional systems. Actual compressed-MPS mutation tests accept the new source hash intentionally: changing a required purchase coefficient or flipping a paid-indicator gate is rejected by the semantic proof, while increasing the highest paid price by1 changes the computed bound to701883. These tests are stronger than merely rejecting a source-hash mismatch.

The original COPT600-second baseline ended at numericalD684594.85 with rawP701882. It did not itself prove optimality. The exact proof is recorded separately, and no restricted or fixed-point solver bound is used as a global certificate. Actual parameters and logs are retained.

## Future Lean obligations

No Lean theorem has been compiled. A formalization should establish soundness of integer interval propagation, including conditional activation and directed division; check one-hot/count/paid-flag/pair certificates against source literals; formalize the heterogeneous-prefix and tie-order argument; replay exact sorted-price sums; and check the complete original feasible witness. The present certificate is an independently replayable mathematical/computational proof with explicit trust in the Python interpreter and audited parsing.

Sources: https://miplib.zib.de/instance_details_pizza27i.html ; https://docs.gurobi.com/projects/optimizer/en/current/reference/fileformats/modelformats.html#indicator-constraint-section
