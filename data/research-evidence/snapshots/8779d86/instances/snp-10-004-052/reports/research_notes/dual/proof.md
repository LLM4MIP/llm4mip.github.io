# SNP10 original-global bound evidence

The model is a minimization problem. The original decompressed MPS SHA256 is `1f26af8a955ec18afa7d7c74cb4601d01a1fd1249d00862e26eedc0cd689160d`. Every accepted model and certificate is linked by a content hash. Numerical solver bounds and independently checked rational bounds are reported separately. Original optimality remains open.

## Source structure and valid strengthening

The source has 815 integer counts and 815 binary activation variables; the large continuous network couples the recourse. A count has minimum lot two only where both the lower linking row and its matching finite upper activation gate are audited. Soft capacity convex-envelope facets are checked against their literal source rows and bounded integer cases. Inventory residual/prefix cuts follow from exact sums of flow balances and nonnegative flow bounds. Prefix phase cuts are checked on every vertex of the associated integer-count cells. Every nonconstant implied affine lattice is independently reconstructed by source-row induction, not inferred from an incumbent.

## Exhaustive objective threshold and domain contraction

For `T=5906642760`, original points split into objective greater than T and at most T. Nonnegative objective terms and exact row propagation provide finite boxes in the second case. Sign-corrected LP multipliers and exact reduced-cost residuals yield further bounds; integer bounds are rounded inward and continuous export bounds outward. All original points below T survive. Four recorded literal bound-propagation passes and original-source lattice auxiliaries are replayed. Removing the dense objective-threshold row afterward is a relaxation. A solver bound D on this conditional model yields the original bound `min(T,D)`, never D without the cap.

## Compact Lagrangian relaxation

Dropped constraints are priced with sign-corrected rational multipliers. Expanding their Lagrangian leaves an exact constant, a selected-variable objective, and an interval minimum for each omitted variable. All retained rows preserve the projection of every original point below T. Enlarged selection includes additional network neighbors; this changes the relaxation without restricting the original point set. A compact global lower bound d yields `min(T,constant+d)`; an oracle feasible objective is not itself a lower bound.

## Rational cuts and branch certificates

Each GMI cut uses a recorded rational combination of equality rows (inequality slacks are continuous nonnegative variables), an integer basic variable with exact unit coefficient, and exact lower/upper translations. Integer GMI coefficients are used only for integral translations. Decimal export is corrected against finite exact boxes in the direction preserving validity. Source-implied lattice auxiliaries permit valid lifts of original points. Disconnected components are formed only after exact fixed-variable substitution and checking every retained row belongs wholly to one component. Each binary branch covers integer values by `x<=floor(v)` and `x>=floor(v)+1`. Leaves carry exact weak-dual residual certificates or exact Farkas box contradictions. Unprocessed leaves keep valid inherited bounds. Component bounds can then be summed, with the Lagrangian constant and threshold cap applied once.

## Reproduction and negative results

Run `python -I scripts/snp10_dual_portable_replay.py --out replay.json` in the extracted package. It uses only the Python standard library and starts from the original MPS, checks all selected derivations, and verifies the complete primal vector with rational zero tolerance. It validates the numerical model mapping but does not turn a floating solver bound into an exact certificate. Logs retain failed rational-denominator compression, interrupted dense-row propagation, rejected or ineffective warm starts, and weaker parameter trials. Original solver logs, actual parameters, resource receipts, strict witness, and all accepted certificates are preserved.
