# Supportcase41 dual evidence

This batch studies the original MPS with decompressed SHA256 `9e8fbc3ffe0a29433e1ac3b0e26c4019af0861a2b5c57a5809386f1956a78cf2`. The final machine-readable result is `final_summary.json`. Numerical solver bounds and independently exact bounds are separate grades. The objective is continuous; no integer-objective rounding is used.

The principal strengthening disaggregates the four work channels and shared resource inequalities over every admissible activity mask in each time period. Every original feasible integer point has an explicit equal-objective lift. Exact row propagation supplies finite boxes; the independent Fraction certificate corrects every reduced-cost residual against those boxes. A complete complementary branching tree improves the exact lower bound by taking the minimum certified bound over all leaves. Unsolved leaves inherit their parent certificate.

Other audited routes include gate perspectives, event spacing, homogeneous work-rate bounds, physical start/finish orders, slotwise event moments, and conditional reduced-cost contractions. Conditional models preserve only the objective-threshold region and require `min(threshold, conditional bound)` when returning to the original global problem. Their restricted bounds are never combined as unconditional maxima. Negative results and manual interruptions remain in the research ledger and their individual receipts.

The selected numerical evidence may be an independently audited peer-owned full-model run. Its frozen base model, exact integer-sum extension recipe, source, and raw API record are retained under `peer_endpoint`. Its CPU usage is excluded from this dual role. The strict original-model point is an immutable auxiliary baseline provided by the primal role; it is not a claimed dual-search improvement.

To replay from an extracted archive using only the Python standard library:

```text
python -S scripts/support41_dual_portable_replay.py --out publication_proof.json
```

The wrapper verifies the file manifest, reruns the complete original-to-derived source proof chain, rechecks the chosen exact certificate and exhaustive branch coverage, verifies the full original feasible vector, and binds the numerical API to its original-global mapping. It reports `passed`, `exact_global_lower_bound_fraction`, and `numerical_global_lower_bound`. Set `SUPPORT41_REPLAY_CPU` to an allowed CPU when needed; children inherit that affinity. No solver, license, network, or prior workspace is required for replay.

Private and public ZIPs are immutable separate exports. The public copy removes only standalone LicenseID metadata lines. Its source-to-export hash receipt distinguishes private source hashes from sanitized bytes; scientific models, certificates, and source code remain unchanged. Denied derived-model or warm-start transfers were not retried through alternate channels. Later structural experiments used the local single-core Gurobi portfolio.
