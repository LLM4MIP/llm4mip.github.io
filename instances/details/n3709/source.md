# n3709

Fresh research from the official MIPLIB model and five public solutions. The verified primal objective is **1,205,801** (official ID 5), with exact zero original-model violations. This campaign has not improved that incumbent. The model is a 50-source, 100-customer fixed-charge transportation problem.

The final independently checked global lower bound is **1,146,484**, obtained by rounding the exact rational bound 11464830500/10000 upward using the existence of an integer-cost optimum. The relative gap is **4.919302605%**. Global optimality remains open. No restricted-neighborhood bound is used as a global bound.

From this directory run:

```sh
python verify.py --compiler g++
```

Python, NumPy and a C++11 compiler are required for the complete replay. The compiler target architecture must match Python (for example, both 64-bit). `CXX` can select the compiler. `python verify.py --primal-only` uses only the Python standard library. No commercial solver is invoked. The replay checks the raw model hash, the complete serialized solution using original decimal literals and rational arithmetic, and the independent full-quantity source/sink pricing certificate. It does not repeat the experimental solver searches.

`input/provenance.json` records official source URLs and hashes. `reports/official_audit.json` records validation of the original public files. Integer-rounded auxiliary variants were separately checked and retained in the private research archive. The original ID 5 baseline needs no repair. Feasibility tolerance 1e-9 is separate from exact-zero validation.

Research included exact two-row/two-column dynamic programming, balanced-component neighborhoods, transportation-tree tabu, working chains, full source-row pattern masters, support and Hamming neighborhoods, flow-band residual models and solver comparisons. These are restricted primal searches; their local bounds do not certify global optimality. Failure and interruption records remain in the private research archive. Large historical research archives are not required by the portable replay.
