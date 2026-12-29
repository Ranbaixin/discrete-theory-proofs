# Cubic Boolean functions and bounds for binary codes

[Version 1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/boolean-and-code-bounds-v1.0.0) · 6 self-contained Lean projects · 21 comparison targets

B1 classifies cubic Boolean functions of weight 164 in nine variables into four affine equivalence classes. B6R studies six-dimensional sections. B16 and B17 give frequency constraints and rigidity results for binary linear codes of length 42 with minimum distance at least 20. B8R2 and B12 treat separate dimension problems. Check the hypotheses in each challenge before combining results.

## Navigate the results

[THEOREMS.md](THEOREMS.md) quotes the challenge signatures. Open the referenced files for definitions, local variables and instances. The projects have separate Lake roots. Do not mix their modules in one Lean search path.

|Project|Fixed source|Targets|Palomar|Lean Pool|
|---|---|---:|---|---|
|[B1 · Four affine classes of cubic signs with 164 positive values in nine variables](components/B1/README.md)|[`20f65804df`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/20f65804df4f29a3df11abf5afcaf6beea2726ee/results/exact48)|1|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000025&version=1)|[#1588](https://github.com/LeanPool/lean-pool/pull/1588)|
|[B6R · Six-dimensional sections of cubic signs of sum -184](components/B6R/README.md)|[`eb1a92e5d3`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/eb1a92e5d3e83e8ee8245fb05d8d3264d148740d/results/twist48)|4|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000214&version=1)|[#1588](https://github.com/LeanPool/lean-pool/pull/1588)|
|[B16 · Weight 28 in binary codes of length 42 and minimum distance at least 20](components/B16/README.md)|[`9751004c46`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/9751004c469015f77bfb67bb945adad39dc65884/results/distance42)|5|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000157&version=1)|[#1532](https://github.com/LeanPool/lean-pool/pull/1532)|
|[B17 · The joint spectrum of a heavy word and the positive weight-28 frequency in length 42](components/B17/README.md)|[`251a294fe8`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/251a294fe87b3eaf2bb4e3abfbe304702c2e404d/results/heavy42)|3|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000188&version=1)|[#1532](https://github.com/LeanPool/lean-pool/pull/1532)|
|[B8R2 · Dimension and divisibility obstructions for binary central weight sets](components/B8R2/README.md)|[`b3d9404e59`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/b3d9404e59256f296b92d05609049e7417ad46c5/results/central-moments)|6|—|[#1584](https://github.com/LeanPool/lean-pool/pull/1584), [#1728](https://github.com/LeanPool/lean-pool/pull/1728)|
|[B12 · Sharp dimensions of binary codes of length t(t-1) with three allowed weights](components/B12/README.md)|[`5b32b9dbdf`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/5b32b9dbdf925235100af43c76c2f71bd57337f9/results/pair-spectrum)|2|—|[#1584](https://github.com/LeanPool/lean-pool/pull/1584), [#1728](https://github.com/LeanPool/lean-pool/pull/1728)|

Counts are for named comparison targets, which can overlap. The registry links identify specific Palomar versions. The Lean Pool links point to merged ports, where names, toolchains or the range of statements can differ. A dash means no corresponding entry is asserted here. See [CATALOG.json](CATALOG.json) for the per-target source locations, transitive axiom lists from the source checks and commit identifiers.

## Reproduce

1. Download the versioned ZIP at the link above and the adjacent SHA256SUMS. In a directory containing the two files, run `sha256sum -c SHA256SUMS`. This checksum is for the supplied ZIP, not GitHub's generated archives.
2. Extract the ZIP. In its top directory, verify the listed files and see the commands for one example with `python3 -IB check.py --commands B1`. This offline inventory check requires only Python 3.10 or later. The catalogue keys such as `B1` identify components.
3. Use a fresh copy and the indicated component directory. On Linux with Git, Bash, GNU tools, Python 3 and Elan installed, run the commands below. Lake fetches dependencies and caches. The first run requires network access and room for Mathlib. Run one component at a time.

```sh
cd components/B1
bash reproduce.sh
```

The projects pin Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Use the committed manifests. The Challenge files are comparison specifications and can contain placeholders. Check the solution modules for the proofs. The allowed standard axioms are `propext`, `Classical.choice` and `Quot.sound`. Reproduction scripts vary by project. Local replay does not substitute for an external comparison run. Consult each README for the exact scope and additional tools.

## Credit

Cite the [software distribution](CITATION.cff) with tag `boolean-and-code-bounds-v1.0.0` and the component's original commit. Preserve the [MIT notice](LICENSE) and specific notices in the source directories. See [credits and AI disclosure](CREDITS.md) for roles and the limits of these checks.
