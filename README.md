# Binary codes of length 48 and their column geometry

[Version 1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/binary-codes-48-v1.0.0) · 8 self-contained Lean projects · 16 comparison targets

P1 proves that the maximum dimension is eight when nonzero weights belong to {20, 24, 28}. It allows zero and repeated columns, imposes no symmetry, and supplies an example with all three weights. P2m changes the hypotheses to a doubly even binary code containing the all-one word with minimum distance at least 20. The maximum is then nine. The remaining projects study multiplicities, affine flats, flags and triple counts. Terms such as mass count coordinate positions with multiplicity.

## Navigate the results

[THEOREMS.md](THEOREMS.md) quotes the challenge signatures. Open the referenced files for definitions, local variables and instances. The projects have separate Lake roots. Do not mix their modules in one Lean search path.

|Project|Fixed source|Targets|Palomar|Lean Pool|
|---|---|---:|---|---|
|[P1 · A sharp dimension bound for binary codes of length 48 with weights 20, 24 and 28](components/P1/README.md)|[`07725e8906`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/07725e890628d3189b0e930a7cffec02674656d8)|3|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000080&version=1)|[#1531](https://github.com/LeanPool/lean-pool/pull/1531), [#1588](https://github.com/LeanPool/lean-pool/pull/1588)|
|[P2m · A sharp bound for doubly even self-complementary binary codes of length 48](components/P2m/README.md)|[`1564bbd968`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/1564bbd9686c0a7440ae3596ec4eedbd840dfe96/results/selfsharp48)|1|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000026&version=1)|[#1588](https://github.com/LeanPool/lean-pool/pull/1588)|
|[B2 · Sharp column collision and central weight bounds at length 48](components/B2/README.md)|[`3934af2105`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/3934af210549baf2634fa865643a2f10c584e88f/results/p4)|1|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000131&version=1)|[#1528](https://github.com/LeanPool/lean-pool/pull/1528), [#1571](https://github.com/LeanPool/lean-pool/pull/1571)|
|[B3 · Six coordinate positions on an affine plane in the dual of a binary code](components/B3/README.md)|[`bebc54f8fb`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/bebc54f8fbc8b26e5ab3e537dbdce712a244a63e/results/plane-six)|1|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000028&version=1)|[#1528](https://github.com/LeanPool/lean-pool/pull/1528), [#1571](https://github.com/LeanPool/lean-pool/pull/1571)|
|[B11R · Four coordinate positions on an affine line in a binary code of length 48](components/B11R/README.md)|[`6bf7ca0d26`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/6bf7ca0d2693bb620a53fc97b361f1eb0d81df24/results/sharp-line)|2|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000151&version=1)|[#1571](https://github.com/LeanPool/lean-pool/pull/1571)|
|[C2-L · Compatible optimal flags of two binary codes at length 48](components/C2-L/README.md)|[`5a26bf18f6`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/5a26bf18f66075e6efeeed538b67d2afe33152e6/results/flag-hierarchy)|1|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000149&version=1)|[#1571](https://github.com/LeanPool/lean-pool/pull/1571)|
|[B9S · Translated column triples in binary codes of length 48 and dimension eight](components/B9S/README.md)|[`a9e42d8936`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/a9e42d8936228455bd95b872dfe47c54418d71a0/results/triple-count)|1|—|[#1571](https://github.com/LeanPool/lean-pool/pull/1571)|
|[B15 · The extension spectrum of six-position planes in binary codes of length 48](components/B15/README.md)|[`bf874f1c30`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/bf874f1c308772527960d20506abfce3b35f74b4/results/flat-extensions)|6|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000092&version=1)|[#1532](https://github.com/LeanPool/lean-pool/pull/1532)|

Counts are for named comparison targets, which can overlap. The registry links identify specific Palomar versions. The Lean Pool links point to merged ports, where names, toolchains or the range of statements can differ. A dash means no corresponding entry is asserted here. See [CATALOG.json](CATALOG.json) for the per-target source locations, transitive axiom lists from the source checks and commit identifiers.

## Reproduce

1. Download the versioned ZIP at the link above and the adjacent SHA256SUMS. In a directory containing the two files, run `sha256sum -c SHA256SUMS`. This checksum is for the supplied ZIP, not GitHub's generated archives.
2. Extract the ZIP. In its top directory, verify the listed files and see the commands for one example with `python3 -IB check.py --commands P1`. This offline inventory check requires only Python 3.10 or later. The catalogue keys such as `P1` identify components.
3. Use a fresh copy and the indicated component directory. On Linux with Git, Bash, GNU tools, Python 3 and Elan installed, run the commands below. Lake fetches dependencies and caches. The first run requires network access and room for Mathlib. Run one component at a time.

```sh
cd components/P1
bash reproduce.sh
```

The projects pin Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Use the committed manifests. The Challenge files are comparison specifications and can contain placeholders. Check the solution modules for the proofs. The allowed standard axioms are `propext`, `Classical.choice` and `Quot.sound`. Reproduction scripts vary by project. Local replay does not substitute for an external comparison run. Consult each README for the exact scope and additional tools.

## Credit

Cite the [software distribution](CITATION.cff) with tag `binary-codes-48-v1.0.0` and the component's original commit. Preserve the [MIT notice](LICENSE) and specific notices in the source directories. See [credits and AI disclosure](CREDITS.md) for roles and the limits of these checks.
