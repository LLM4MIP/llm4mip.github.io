# supportcase31

**Exact optimum: -3720097.298 = -1860048649/500.** The public strict baseline -3720096.597 improves by0.701; the final original primal and independently certified global lower bound coincide (gap0).

The proof reduces any improving solution to all38 assigned orders, checks title exclusivity and every relevant original coefficient/domain, and aggregates wafer supply without reusing a physical wafer. Rational Lagrangian prices exclude stock choices that cannot meet an improving cutoff. A41-item integer dynamic program and exhaustive16384-case enumeration prove the remaining cutoff impossible. A second implementation uses dictionary DP and Gray-code enumeration;400 small exhaustive cross-checks also pass. See the complete derivation (`proof.md`), exact check (`reports/exact_dp_check.json`), and independent review (`reports/independent_review.json`).

The full original solution is validated with exact rational arithmetic: all variable bounds, integer requirements and26195 rows have zero violation. Its hash and exact objective appear in the result record (`reports/result-20261005.json`). The original problem is a wafer/order allocation model with488882 variables; its official application background is unspecified.

Run `python verify.py` from this directory. The verifier checks every published file hash, validates the complete original feasible vector, extracts the dual archive safely into a temporary directory, and reruns both finite proof implementations. Only the Python standard library is required; no solver license or numerical optimality result is used by the proof replay. This is an executable rational proof, not a Lean formalization.

- Original model (`input/supportcase31.mps.gz`) and official provenance (`input/provenance.json`)
- Complete strict solution (`solution/best.sol.gz`)
- Primal research archive (`artifacts/research_primal.zip`) and frozen primal summary (`reports/primal_summary.json`)
- Dual research/proof archive (`artifacts/research_dual.zip`) and final dual summary (`reports/dual_summary.json`)

The primal archive was frozen after two solvers reached numerical closure and original feasible witnesses were verified; it correctly states that an exact lower certificate was still pending at that earlier time. The subsequently completed dual archive establishes the exact result. Private original archives remain unchanged; public copies have the metadata-only changes documented below. Search stopped early on verified global closure; actual durations and process-exit receipts are preserved rather than labelled as full two-hour searches.

COPT was the primary original-model baseline with RelGap=AbsGap=0 and FeasTol=IntTol=1e-9. Gurobi13 supplied additional structural experiments. Each role used at most8 physical cores including helpers. The COPT600-second setting overran to812.38 solver seconds and is disclosed in the logs. CPU totals in the summaries cover recorded completed solver runs rather than every helper process. This adaptive study is excluded from frozen MIPLIB-v36/COPT10h benchmark comparison counts.

Publication parameter metadata: public archive copies additionally remove only standalone numeric `LicenseID` lines from `.prm` files. Algorithm parameters and all mathematical artifacts are unchanged. See the transformation record (`reports/parameter_metadata_redaction.json`). `PUBLICATION_FILES.json` inside each affected archive describes its published bytes; prior manifests remain as provenance.
