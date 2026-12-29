# Factor comparisons and periodic layers

[Version 1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/factor-comparisons-v1.0.0) · 14 self-contained Lean projects · 53 comparison targets

These projects study finite-state tests for equality and order of factors, periodic markers, and finite tables of matching windows. Other components treat sequences of equivalence relations, their eventual periods and certificates of minimality. The exact counts depend on how a machine treats padding, input length and the domain. See the individual challenge definitions for the model in each result.

## Navigate the results

[THEOREMS.md](THEOREMS.md) quotes the challenge signatures. Open the referenced files for definitions, local variables and instances. The projects have separate Lake roots. Do not mix their modules in one Lean search path.

|Project|Fixed source|Targets|Palomar|Lean Pool|
|---|---|---:|---|---|
|[T7R · A quadratic lower bound for factor equality in binary automatic sequences](components/T7R/README.md)|[`34052ea4e9`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/34052ea4e96e071fc086a94aa5dbf58d905f59ea/results/factor)|3|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000210&version=1)|—|
|[T7-U · A partition bound for factor equality in automatic sequences](components/T7-U/README.md)|[`d2c9dfe7c0`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/d2c9dfe7c0ddcf791a863e443396fc201974911c/results/factor-profile)|1|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000034&version=1)|[#1526](https://github.com/LeanPool/lean-pool/pull/1526), [#1547](https://github.com/LeanPool/lean-pool/pull/1547), [#1633](https://github.com/LeanPool/lean-pool/pull/1633)|
|[T8 · Lower bounds for comparing factors of automatic sequences](components/T8/README.md)|[`a1b3b43518`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/a1b3b43518e3854410e6395f62e6b143078d0b93/results/factor-lower)|2|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000162&version=1)|[#1526](https://github.com/LeanPool/lean-pool/pull/1526), [#1547](https://github.com/LeanPool/lean-pool/pull/1547), [#1633](https://github.com/LeanPool/lean-pool/pull/1633)|
|[T9 · Fixed-base factor comparison beyond the maximum order of a permutation](components/T9/README.md)|[`54d9b85026`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/54d9b85026a03c31fe3311bbf34faae5fda00fd1/results/factor-order)|3|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000163&version=1)|[#1526](https://github.com/LeanPool/lean-pool/pull/1526), [#1547](https://github.com/LeanPool/lean-pool/pull/1547), [#1633](https://github.com/LeanPool/lean-pool/pull/1633)|
|[T10R · Quartic state complexity of factor equality for periodic markers](components/T10R/README.md)|[`96a5cb6ff7`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/96a5cb6ff763f8a93332e5f1712c3e413e3fc9a1/results/power-marker)|4|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000150&version=1)|[#1633](https://github.com/LeanPool/lean-pool/pull/1633)|
|[T11 · Exact state counts for factor equality in a periodic sequence](components/T11/README.md)|[`e06be6d884`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/e06be6d88465821465c95f816ecce19289cd8513/results/marker-exact)|2|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000177&version=1)|[#1633](https://github.com/LeanPool/lean-pool/pull/1633)|
|[T13 · Transversal partitions force large factor-equality automata](components/T13/README.md)|[`834818f726`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/834818f726cb638a1648ba3bae0c3016ae3e0ad4/results/factor-palette)|4|—|[#1547](https://github.com/LeanPool/lean-pool/pull/1547), [#1633](https://github.com/LeanPool/lean-pool/pull/1633)|
|[T14R · Longest row overlaps and factor equality at prescribed widths](components/T14R/README.md)|[`dc10de79c4`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/dc10de79c4f2e589aca7cfc2709cca9898e381b9/results/factor-tables)|5|—|[#1568](https://github.com/LeanPool/lean-pool/pull/1568)|
|[T15 · Sharp position tests for a promised occurrence](components/T15/README.md)|[`31485ba5e6`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/31485ba5e62dae3602db21609ec5a418151ad12c/results/factor-masks)|5|—|[#1568](https://github.com/LeanPool/lean-pool/pull/1568)|
|[T17 · When boundary layers determine the cost of factor equality for periodic markers](components/T17/README.md)|[`a3d2bb7986`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/a3d2bb79866b1608be26adcc9d057c3e555aa4d4/results/marker-widths)|5|—|[#1633](https://github.com/LeanPool/lean-pool/pull/1633)|
|[T18R · A sharp onset bound for exact-length state equivalence](components/T18R/README.md)|[`176f0ee3dc`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/176f0ee3dc47337d934a1363215ab21042bfef7d/results/edge-periods)|5|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000149&version=1)|[#1554](https://github.com/LeanPool/lean-pool/pull/1554), [#1706](https://github.com/LeanPool/lean-pool/pull/1706)|
|[T19R3 · Repeated relations and permutation periods of uniform substitutions](components/T19R3/README.md)|[`9d36bdc1b8`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/9d36bdc1b813ad7b08b1f2df49d51a4378a655d6/results/layer-cycles)|3|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000204&version=1)|[#1706](https://github.com/LeanPool/lean-pool/pull/1706)|
|[T20 · Computing the exact orbit of coded block relations](components/T20/README.md)|[`f8373ce5d0`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/f8373ce5d03797aa3504b903ff6aa6bb87b5d551/results/layer-solver)|4|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000150&version=1)|[#1527](https://github.com/LeanPool/lean-pool/pull/1527), [#1554](https://github.com/LeanPool/lean-pool/pull/1554), [#1706](https://github.com/LeanPool/lean-pool/pull/1706)|
|[T22 · Period costs and permutation columns for coded uniform substitutions](components/T22/README.md)|[`752829cd9c`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/752829cd9c26cd2d26ca797dbad7e5b0ee9ed19b/results/layer-checkpoints)|7|—|[#1706](https://github.com/LeanPool/lean-pool/pull/1706)|

Counts are for named comparison targets, which can overlap. The registry links identify specific Palomar versions. The Lean Pool links point to merged ports, where names, toolchains or the range of statements can differ. A dash means no corresponding entry is asserted here. See [CATALOG.json](CATALOG.json) for the per-target source locations, transitive axiom lists from the source checks and commit identifiers.

## Reproduce

1. Download the versioned ZIP at the link above and the adjacent SHA256SUMS. In a directory containing the two files, run `sha256sum -c SHA256SUMS`. This checksum is for the supplied ZIP, not GitHub's generated archives.
2. Extract the ZIP. In its top directory, verify the listed files and see the commands for one example with `python3 -IB check.py --commands T7R`. This offline inventory check requires only Python 3.10 or later. The catalogue keys such as `T7R` identify components.
3. Use a fresh copy and the indicated component directory. On Linux with Git, Bash, GNU tools, Python 3 and Elan installed, run the commands below. Lake fetches dependencies and caches. The first run requires network access and room for Mathlib. Run one component at a time.

```sh
cd components/T7R
bash reproduce.sh
```

The projects pin Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Use the committed manifests. The Challenge files are comparison specifications and can contain placeholders. Check the solution modules for the proofs. The allowed standard axioms are `propext`, `Classical.choice` and `Quot.sound`. Reproduction scripts vary by project. Local replay does not substitute for an external comparison run. Consult each README for the exact scope and additional tools.

## Credit

Cite the [software distribution](CITATION.cff) with tag `factor-comparisons-v1.0.0` and the component's original commit. Preserve the [MIT notice](LICENSE) and specific notices in the source directories. See [credits and AI disclosure](CREDITS.md) for roles and the limits of these checks.
