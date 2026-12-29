# Colour-preserving switches and interpolation

[Version 1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/colour-switches-v1.0.0) · 2 self-contained Lean projects · 10 comparison targets

For pair colours of the form A(x + y) on abelian groups of exponent dividing two, these developments characterize switches by unions of cosets and bound how many points they move. Under the stated conditions on permutations fixing zero, they treat two-point linear interpolation and a three-point obstruction. See B14 for the independence hypotheses on the points and their images.

## Navigate the results

[THEOREMS.md](THEOREMS.md) quotes the challenge signatures. Open the referenced files for definitions, local variables and instances. The projects have separate Lake roots. Do not mix their modules in one Lean search path.

|Project|Fixed source|Targets|Palomar|Lean Pool|
|---|---|---:|---|---|
|[B13 · Minimum motion and coset switches on binary groups](components/B13/README.md)|[`13e2b7fdbf`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/13e2b7fdbfef9f06c5801627ee7016cc14a3825e/results/switch-motion)|7|—|[#1574](https://github.com/LeanPool/lean-pool/pull/1574)|
|[B14 · Pair interpolation and independent triples for switches on binary groups](components/B14/README.md)|[`0bf846eaf0`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/0bf846eaf0b831ebd86f49e3dc311b6c182b1764/results/switch-arity)|3|—|[#1574](https://github.com/LeanPool/lean-pool/pull/1574)|

Counts are for named comparison targets, which can overlap. The registry links identify specific Palomar versions. The Lean Pool links point to merged ports, where names, toolchains or the range of statements can differ. A dash means no corresponding entry is asserted here. See [CATALOG.json](CATALOG.json) for the per-target source locations, transitive axiom lists from the source checks and commit identifiers.

## Reproduce

1. Download the versioned ZIP at the link above and the adjacent SHA256SUMS. In a directory containing the two files, run `sha256sum -c SHA256SUMS`. This checksum is for the supplied ZIP, not GitHub's generated archives.
2. Extract the ZIP. In its top directory, verify the listed files and see the commands for one example with `python3 -IB check.py --commands B13`. This offline inventory check requires only Python 3.10 or later. The catalogue keys such as `B13` identify components.
3. Use a fresh copy and the indicated component directory. On Linux with Git, Bash, GNU tools, Python 3 and Elan installed, run the commands below. Lake fetches dependencies and caches. The first run requires network access and room for Mathlib. Run one component at a time.

```sh
cd components/B13
bash reproduce.sh
```

The projects pin Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Use the committed manifests. The Challenge files are comparison specifications and can contain placeholders. Check the solution modules for the proofs. The allowed standard axioms are `propext`, `Classical.choice` and `Quot.sound`. Reproduction scripts vary by project. Local replay does not substitute for an external comparison run. Consult each README for the exact scope and additional tools.

## Credit

Cite the [software distribution](CITATION.cff) with tag `colour-switches-v1.0.0` and the component's original commit. Preserve the [MIT notice](LICENSE) and specific notices in the source directories. See [credits and AI disclosure](CREDITS.md) for roles and the limits of these checks.
