# Current solution files: neos-3754224-navua

> These instructions refer to the original research archive. The [public evidence notes](EVIDENCE.md) list the available scripts. Reproduction may also require separate inputs, solver installations and historical artifacts.

The archive stores the tolerance-feasible vector described in the [source record](source.md) as four binary chunks. The manifest at `reports/solution_parts.json` lists them in this order.

1. `solution/tolerance_best.sol.gz.chunk001`
2. `solution/tolerance_best.sol.gz.chunk002`
3. `solution/tolerance_best.sol.gz.chunk003`
4. `solution/tolerance_best.sol.gz.chunk004`

The restored gzip contains **32,288,519 bytes**, with SHA-256 `bd3ff0746cd277775bb48d4d61a31899128ccc43c75820bd47dd29e2416b6a06`. The tolerance validation record (`reports/tolerance_validation.json`) describes this point. It is separate from the exact-zero `best.sol.gz` witness.

From this instance directory (`MIPLIB2017/instances/neos-3754224-navua`), use the existing packaging check:

```bash
python verify.py --artifacts-only
```

The verifier concatenates the chunks in manifest order into temporary files and checks their complete compressed sizes and hashes. It removes those temporary files on exit. To keep a restored gzip, concatenate the four chunks in the listed order using binary mode and check the size and SHA-256 above. Running `python verify.py` also performs the original-model witness checks and exact-dual replay.

The historical README and `package_files.json` remain unchanged because the README is itself covered by the published package hashes. This supplement corrects file navigation only.
