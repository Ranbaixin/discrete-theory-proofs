# Farthest cosets of punctured simplex codes

[Version 1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/simplex-cosets-v1.0.0) · 1 self-contained Lean project · 2 comparison targets

For a binary code of dimension r ≥ 15 with distinct nonzero coordinate functionals and length 2ʳ − k, where 1 ≤ k ≤ r, the covering radius is 2ʳ⁻¹ − k. The two targets determine the radius and count farthest cosets in fixed coordinates. At k = r the count can depend on the configuration of missing nonzero functionals. Consult the statement for the individual cases.

## Navigate the results

[THEOREMS.md](THEOREMS.md) quotes the challenge signatures. Open the referenced files for definitions, local variables and instances. The projects have separate Lake roots. Do not mix their modules in one Lean search path.

|Project|Fixed source|Targets|Palomar|Lean Pool|
|---|---|---:|---|---|
|[B25 · Farthest cosets of punctured binary simplex codes](components/B25/README.md)|[`545de9f6c3`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/545de9f6c39a363af142080f3f0cd23e7b8b3e45/results/simplex-cosets)|2|—|—|

Counts are for named comparison targets, which can overlap. The registry links identify specific Palomar versions. The Lean Pool links point to merged ports, where names, toolchains or the range of statements can differ. A dash means no corresponding entry is asserted here. See [CATALOG.json](CATALOG.json) for the per-target source locations, transitive axiom lists from the source checks and commit identifiers.

## Reproduce

1. Download the versioned ZIP at the link above and the adjacent SHA256SUMS. In a directory containing the two files, run `sha256sum -c SHA256SUMS`. This checksum is for the supplied ZIP, not GitHub's generated archives.
2. Extract the ZIP. In its top directory, verify the listed files and see the commands for one example with `python3 -IB check.py --commands B25`. This offline inventory check requires only Python 3.10 or later. The catalogue keys such as `B25` identify components.
3. Use a fresh copy and the indicated component directory. On Linux with Git, Bash, GNU tools, Python 3 and Elan installed, run the commands below. Lake fetches dependencies and caches. The first run requires network access and room for Mathlib. Run one component at a time.

```sh
cd components/B25
sha256sum --strict -c SHA256SUMS
lake exe cache get
lake env python3 -I reproduce.py
```

The projects pin Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Use the committed manifests. The Challenge files are comparison specifications and can contain placeholders. Check the solution modules for the proofs. The allowed standard axioms are `propext`, `Classical.choice` and `Quot.sound`. Reproduction scripts vary by project. Local replay does not substitute for an external comparison run. Consult each README for the exact scope and additional tools.

## Credit

Cite the [software distribution](CITATION.cff) with tag `simplex-cosets-v1.0.0` and the component's original commit. Preserve the [MIT notice](LICENSE) and specific notices in the source directories. See [credits and AI disclosure](CREDITS.md) for roles and the limits of these checks.
