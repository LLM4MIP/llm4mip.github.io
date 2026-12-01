# `genus-sym-g31-8`

## Result

**Global conclusion: the optimum is -23 (orientable genus 3).**

The model encodes a 31-vertex, 58-edge graph with interchangeable face labels
and valid ordering constraints. A specialized serial `multi_genus` computation
reports orientable genus **3**, while a separate exhaustive decision run rules
out genus at most 2. A directly checkable rotation system has 23 faces, giving
MPS objective **-23**.

This is an **exact computational optimality proof**: the rotation is a portable
upper-bound witness and the specialized exhaustive decision run supplies the
matching lower bound. The program emits no standalone replayable proof trace,
so that evidence limitation is recorded separately from the optimality status.

## Provenance

- Compressed MPS SHA-256: `2D5B09C516C8600EDA8E805DECEF9B092CD0875C7D42875FFB51AA490BC96555`
- Official compressed solution SHA-256: `7DE38A334B705C65C871B75971BE2512510EEB457D22A12CFCB5C669A46ED2F6`
- [MIPLIB instance page](https://miplib.zib.de/instance_details_genus-sym-g31-8.html)

Reproduction inputs and transcripts are in `artifacts/` and
`logs/`. Shared source-recovery tooling is in
`common/reproduce_genus_artifacts.py`.
