# `genus-g31-8`

## Result

**Global conclusion: the optimum is -23 (orientable genus 3).**

This is the unsymmetrized formulation of the same 31-vertex, 58-edge graph as
`genus-sym-g31-8`. It omits only the valid ordering of interchangeable face
labels and therefore has the same reported objective **-23**, corresponding to
orientable genus **3**.

The 23-face rotation is directly checkable. The matching lower bound rests on
a specialized exhaustive `multi_genus` computation. This proves global
optimality, although the program does not emit a standalone portable proof
trace.

## Provenance

- Compressed MPS SHA-256: `577846B901B80F150FA8765AE0589ECCD838F5AC3251AA25DBBF6E99FD32D613`
- Official compressed solution SHA-256: `C51AF35DDB32EAA09DB14BA44183EB14BAC7A4C282E48C619BC940605C23BBF4`
- [MIPLIB instance page](https://miplib.zib.de/instance_details_genus-g31-8.html)

The rotation, adjacency data, and exact-program transcripts are under
`artifacts/` and `logs/`. Shared source-recovery tooling
is in `common/reproduce_genus_artifacts.py`.
