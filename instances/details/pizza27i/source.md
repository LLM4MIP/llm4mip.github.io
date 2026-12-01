# pizza27i: certified original optimum 701882

The exact original-model optimum is **701882**. This equals the strictly feasible public baseline: the new primal improvement is **0**. The contribution is an exact optimality certificate and an independently constructed alternative optimum.

The primal task, including final validation and packaging, took **26.86 minutes**. It stopped early because the complete feasible witness matched a reliable exact global lower bound. The original COPT 600-second baseline reached only the numerical lower bound **684594.85**; it did **not** prove optimality. Its result is retained separately from the exact certificate. This case is not eligible for the comparison cohort.

The actual MPS has **213574 integer variables**, **164351 ordinary rows**, and **97742 indicator constraints**. The official **311316-variable** count includes one implicit slack per indicator. Every original variable and indicator is checked; inactive indicator rows are parsed but enforced only when their exact activation condition holds.

Two exact integer implication engines audit the current MPS and establish a heterogeneous-voucher sorted-prefix lower bound. The complete original witness attains the same value. A separate greedy construction changes 34 principal assignments and reaches the same optimum; all 213574 original variables can be reconstructed from its 180 principal labels using integer propagation without a solver. No Lean formalization is claimed.

## Verify without a solver

Use Python 3.9 or newer, with no third-party packages or solver license:

```text
python verify.py
```

To save a receipt outside this evidence package:

```text
python verify.py --out ../../receipts/pizza27i_verification.json
```

The verifier first checks the size and SHA-256 of every file listed in `package_files.json`, rejects unlisted files, then validates the complete compressed solution against the original MPS with exact rational arithmetic and zero tolerance. It safely extracts the frozen dual archive into a temporary directory, rejects path traversal and symlinks, invokes its solver-free replay, and requires the exact optimum 701882. `--tmp-dir PATH` selects the parent directory for temporary files. The manifest excludes only itself.

## Contents

- `input/`: untouched compressed MPS and official download provenance.
- `solution/best.sol.gz`: complete original vector, compressed deterministically with an empty gzip filename and timestamp zero.
- `reports/result-20261005.json`: machine-readable result and cohort classification.
- `reports/primal_summary.json`, `reports/dual_summary.json`, and role-specific receipts, validations, and closures.
- `reports/proof.md`: mathematical argument, source obligations, and test scope.
- `artifacts/research_primal.zip`: public primal package with only the documented license-metadata removal, SHA-256 `7d908aa5fe88edbe0b1a926a5ea46f700ad3ca6f5e3875baedccbc7b0845dd73`.
- `artifacts/research_dual.zip`: unchanged frozen dual package, SHA-256 `e8374dac5ed2c49ea78148b63cf204426b10e5ac7a2e61b7ac717f460f8ca096`.
- `scripts/fresh_streaming_check.py`: frozen version-3 original-model checker.

Original decompressed model SHA-256: `ce38eec5dc17432b26bc025353a6b5027863a72ecd5f572e122e0c3859122bef`.

Complete uncompressed solution SHA-256: `33104c219c26ca59ecda3e96bf3e530f2ee968bbd030bf34536582047866ec52`.

Source: [MIPLIB pizza27i instance page](https://miplib.zib.de/instance_details_pizza27i.html). The earlier pizza78i study supplied a proof mechanism only; current prices, voucher capacities, original-model implications, and the optimum were independently rechecked.

Publication parameter metadata: public archive copies additionally remove only standalone numeric `LicenseID` lines from `.prm` files. Algorithm parameters and all mathematical artifacts are unchanged. See the transformation record (`reports/parameter_metadata_redaction.json`). `PUBLICATION_FILES.json` inside each affected archive describes its published bytes; prior manifests remain as provenance.
