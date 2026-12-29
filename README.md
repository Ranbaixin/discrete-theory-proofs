# Dyadic oscillation of a sum of prime powers

[Version 1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/prime-power-sums-v1.0.0) · 1 self-contained Lean project · 5 comparison targets

For each prime p at most x, divide its largest power at most x by p, then sum to obtain W(x). The five targets concern the normalized sequence W(2ⁿ)/2ⁿ and the distribution of small and large values. In particular, the mean of the first N samples starting at zero is at most 31/16 for every positive N. See the exact quantifiers for blocks of large values.

## Navigate the results

[THEOREMS.md](THEOREMS.md) quotes the challenge signatures. Open the referenced files for definitions, local variables and instances. The projects have separate Lake roots. Do not mix their modules in one Lean search path.

|Project|Fixed source|Targets|Palomar|Lean Pool|
|---|---|---:|---|---|
|[N1 · Dyadic oscillation of a sum of maximal prime powers](components/N1/README.md)|[`56c35d8a8b`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/56c35d8a8bb03e458a2beb24ba290d71daf318e6/results/prime-oscillation)|5|—|—|

Counts are for named comparison targets, which can overlap. The registry links identify specific Palomar versions. The Lean Pool links point to merged ports, where names, toolchains or the range of statements can differ. A dash means no corresponding entry is asserted here. See [CATALOG.json](CATALOG.json) for the per-target source locations, transitive axiom lists from the source checks and commit identifiers.

## Reproduce

1. Download the versioned ZIP at the link above and the adjacent SHA256SUMS. In a directory containing the two files, run `sha256sum -c SHA256SUMS`. This checksum is for the supplied ZIP, not GitHub's generated archives.
2. Extract the ZIP. In its top directory, verify the listed files and see the commands for one example with `python3 -IB check.py --commands N1`. This offline inventory check requires only Python 3.10 or later. The catalogue keys such as `N1` identify components.
3. Use a fresh copy and the indicated component directory. On Linux with Git, Bash, GNU tools, Python 3 and Elan installed, run the commands below. Lake fetches dependencies and caches. The first run requires network access and room for Mathlib. Run one component at a time.

```sh
cd components/N1
bash reproduce.sh
```

The projects pin Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Use the committed manifests. The Challenge files are comparison specifications and can contain placeholders. Check the solution modules for the proofs. The allowed standard axioms are `propext`, `Classical.choice` and `Quot.sound`. Reproduction scripts vary by project. Local replay does not substitute for an external comparison run. Consult each README for the exact scope and additional tools.

## Credit

Cite the [software distribution](CITATION.cff) with tag `prime-power-sums-v1.0.0` and the component's original commit. Preserve the [MIT notice](LICENSE) and specific notices in the source directories. See [credits and AI disclosure](CREDITS.md) for roles and the limits of these checks.
