# Binary codes of lengths 31 and 32

[Version 1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/short-binary-codes-v1.0.0) · 8 self-contained Lean projects · 155 comparison targets

The library covers four classes of extremal length-32 codes with nonzero weights in {12, 16, 20}, two classes of optimal length-31 codes at distance twelve, extensions, supports and fixed-weight ranks. For binary [32,10,12] codes with at least one position missed by every minimum support, 20 code classes give 19 support-system classes. Keep the missed positions in the ground set. B26 is a separate project in this distribution. Its two inequivalent examples have the same weight counts and the same number (10,085) of four-subsets meeting every weight-20 support. The count 10,050 in the support data measures a different property of weight-12 supports.

## Navigate the results

[THEOREMS.md](THEOREMS.md) quotes the challenge signatures. Open the referenced files for definitions, local variables and instances. The projects have separate Lake roots. Do not mix their modules in one Lean search path.

|Project|Fixed source|Targets|Palomar|Lean Pool|
|---|---|---:|---|---|
|[B18 · Four equivalence classes of extremal binary three-weight codes of length 32](components/B18/README.md)|[`b5b03fa2e3`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32)|20|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000088&version=1)|[#1529](https://github.com/LeanPool/lean-pool/pull/1529), [#1584](https://github.com/LeanPool/lean-pool/pull/1584), [#1728](https://github.com/LeanPool/lean-pool/pull/1728)|
|[B19 · Optimal binary linear codes of length 31, their extensions and duals](components/B19/README.md)|[`70b018a91c`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/70b018a91c5991613918af09e6b358010a866490/results/short31)|28|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000089&version=1)|[#1529](https://github.com/LeanPool/lean-pool/pull/1529), [#1584](https://github.com/LeanPool/lean-pool/pull/1584), [#1728](https://github.com/LeanPool/lean-pool/pull/1728)|
|[B20R2 · Extendible binary codes of length 32, their covering layers and their parents](components/B20R2/README.md)|[`091ed00cb3`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32)|30|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000153&version=1)|[#1728](https://github.com/LeanPool/lean-pool/pull/1728)|
|[B21 · Intersections, antipodes and graph symmetries of binary codes of length 32](components/B21/README.md)|[`71a6fc8047`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32)|23|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000090&version=1)|[#1728](https://github.com/LeanPool/lean-pool/pull/1728)|
|[B22 · A missing position in the minimum supports of binary codes of length 32](components/B22/README.md)|[`a698599030`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32)|15|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000091&version=1)|[#1728](https://github.com/LeanPool/lean-pool/pull/1728)|
|[B23 · Reconstructing binary codes of length 32 from their minimum supports](components/B23/README.md)|[`db890ac47b`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32)|23|—|[#1728](https://github.com/LeanPool/lean-pool/pull/1728)|
|[B24 · Ranks of weight-twelve spans in subcodes of binary codes of lengths 31 and 32](components/B24/README.md)|[`25b8b64c79`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32)|13|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000154&version=1)|[#1728](https://github.com/LeanPool/lean-pool/pull/1728)|
|[B26 · Four-point transversals of binary codes of length 32](components/B26/README.md)|[`dbfbb517be`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/dbfbb517be3f051eccdff2f452f9ed54a82f1bb0/results/edge32)|3|—|[#1738](https://github.com/LeanPool/lean-pool/pull/1738) (collision only)|

Counts are for named comparison targets, which can overlap. The registry links identify specific Palomar versions. The Lean Pool links point to merged ports, where names, toolchains or the range of statements can differ. A dash means no corresponding entry is asserted here. See [CATALOG.json](CATALOG.json) for the per-target source locations, transitive axiom lists from the source checks and commit identifiers.

## Reproduce

1. Download the versioned ZIP at the link above and the adjacent SHA256SUMS. In a directory containing the two files, run `sha256sum -c SHA256SUMS`. This checksum is for the supplied ZIP, not GitHub's generated archives.
2. Extract the ZIP. In its top directory, verify the listed files and see the commands for one example with `python3 -IB check.py --commands B18`. This offline inventory check requires only Python 3.10 or later. The catalogue keys such as `B18` identify components.
3. Use a fresh copy and the indicated component directory. On Linux with Git, Bash, GNU tools, Python 3 and Elan installed, run the commands below. Lake fetches dependencies and caches. The first run requires network access and room for Mathlib. Run one component at a time.

```sh
cd components/B18
bash reproduce.sh
```

The projects pin Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Use the committed manifests. The Challenge files are comparison specifications and can contain placeholders. Check the solution modules for the proofs. The allowed standard axioms are `propext`, `Classical.choice` and `Quot.sound`. Reproduction scripts vary by project. Local replay does not substitute for an external comparison run. Consult each README for the exact scope and additional tools.

## Credit

Cite the [software distribution](CITATION.cff) with tag `short-binary-codes-v1.0.0` and the component's original commit. Preserve the [MIT notice](LICENSE) and specific notices in the source directories. See [credits and AI disclosure](CREDITS.md) for roles and the limits of these checks.
