# SNP06 dual evidence

The authoritative result is `final_summary.json`, created after the fixed search freeze. Numerical solver bounds and independently checked exact rational bounds have separate fields. Neither is described as an optimality proof unless the final summary explicitly says so.

The source is `input/snp-06-004-052/snp-06-004-052.mps.gz`, with decompressed SHA256 `643207b21f1343ae8845dbcf34e5de3249926b5b643d3d2542afbd0fbc67acfb`. Some derived MPS files have the generic writer NAME label `SNP10_EXT`; that label is cosmetic. Exact coefficient/domain/row comparisons and SHA256 links establish the actual SNP06 source identity.

Run the packaged checker with standard Python only:

```text
python -S scripts/snp06_dual_portable_replay.py
```

It checks the manifest before any replay output is written, then re-derives the source mapping used by the final bounds. The strongest exact route uses an objective split at two billion, an original-global Lagrangian projection, finite-box residual accounting, source-proved integer lattices, rational GMI cuts, and exhaustive integer branch coverage in independent components. Its final original bound is `min(T, constant + oracle lower bound)`. Compact-oracle incumbents are never treated as original feasible points or lower bounds.

The numerical result is a native global solver API result on a separately audited original-global model. The `phase_all1800` API was printed through an already running authorized SSH session that returned exit0. Its final fields and final console excerpt are retained locally. A later combined retrieve/upload command was rejected by automatic approval review, so the complete remote log remains at its recorded data-disk path; the local capture is not claimed to be a byte-identical download. No denied model was relayed through another agent or transport.

`strict_primal.sol` is an auxiliary complete original-model witness copied from the concurrent primal role and independently revalidated with exact Fraction arithmetic. It is not a dual-role improvement claim. Earlier checkpoints and native solutions are retained with their respective scopes.

`research_ledger.json` and `failure_and_permission_receipts.json` retain weaker and failed routes. Failed or partial MPS exports are diagnostic artifacts, not accepted models. The portable checker replays the complete dependency chain of the final selected bound; it does not rerun every discarded numerical experiment.

The private archive is immutable. The public archive removes only standalone numeric LicenseID metadata lines from logs and parameter files; all scientific source, model, and certificate bytes remain unchanged. `public_export_receipt.json` maps private-source hashes to public-export hashes. If archives are split, concatenate numbered parts as binary bytes and verify the whole ZIP hash before extraction.
