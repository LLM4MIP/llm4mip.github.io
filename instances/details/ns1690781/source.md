# ns1690781

Fresh campaign, October 4-5, 2026. Minimization remains open.

| Quantity | Result |
|---|---:|
| Strict repaired public baseline | -928.0778705539682 |
| Best verified primal | -928.1888286539681 |
| Primal improvement | 0.1109581 |
| Numerical global dual | -932.7213054566289 |
| Relative gap | 0.4883140868% |
| Independently replayed exact dual | -935.3800281901563 |

The original decimal MPS has SHA256 `d11c31844cad9fa278433d7d1fd0efa1e986a066071e33760c33388476becd03`. The best serialized solution has SHA256 `82a02021dfafb80cce109eac228f243d8b6b774319cd499e29d748de55892b0e`. Exact rational checking of its decimal entries passes the requested 1e-9 tolerance: maximum row residual 4.3e-16, bound residual about 1.368071e-20, and integrality residual zero. This primal is not an exact-zero certificate. The lower public headline fails the requested tolerance and is not used as the experimental baseline.

Research identified 68 projects over 40 periods. Exact direct gates, a proved canonicalization, and negative-objective period coverage yield a complete partition into 1,404 opening boxes. Integer arithmetic certificates exclude 1,402 boxes. The remaining two complete MIP branches give the stronger numerical bound. Local neighborhood and fixed-schedule bounds never serve as global bounds. See the derivation (`dual/proof.md`).

Run `python scripts/replay.py` with Python, NumPy and SciPy; no commercial solver is required. The replay checks package hashes, the original primal, all 1,404 exact certificates, and the complete coefficient/domain/objective mapping for both numerical branch models. Saved branch-and-bound results remain numerical solver evidence. Do not use Python `-O`, which disables assertions. Outputs go to `verification_output/`.

The public research archives contain sanitized text records and explicit omission manifests. Opaque intermediate arrays are omitted there; the exact certificate arrays needed by the portable replay are included separately and hash checked. Source archives remain unchanged. Historical failures are preserved and are not adopted as bounds.

Research used the campaign's 8-core-per-stream allocation, with primal priority. A root auxiliary audit briefly used a core outside this instance's 16-core allocation; the resource note (`reports/resource_exception.json`) records this exception. The controller also had an interruption between this batch and the next; no additional unrecorded research or backdated reports are claimed. A locally generated candidate whose upload was denied stayed local. All related T16 trial directories were excluded from the publication archive; the export-scope record (`reports/export_scope_exclusions.json`) identifies the omitted files. This does not change the selected incumbent or the independent global-bound certificate.

Official source: [MIPLIB instance page](https://miplib.zib.de/instance_details_ns1690781.html).
