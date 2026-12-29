# Fibonacci shifts and linear representations

[Version 1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/fibonacci-shifts-v1.0.0) · 6 self-contained Lean projects · 23 comparison targets

A partial output automaton reads a position in most-significant-digit-first Zeckendorf notation. The shift is a separate parameter. F1 counts the states for every shift, with two and three states at shifts zero and one. F2 and F3 minimize the linear dimension of the resulting counting function. Over the nonnegative integers the dimension is six when illegal shift words are unconstrained and nine when their value must be zero. F4 and F5 count and sum the minima, including a final incomplete length block. See F6 for the precise assumptions on a general semiring.

## Navigate the results

[THEOREMS.md](THEOREMS.md) quotes the challenge signatures. Open the referenced files for definitions, local variables and instances. The projects have separate Lake roots. Do not mix their modules in one Lean search path.

|Project|Fixed source|Targets|Palomar|Lean Pool|
|---|---|---:|---|---|
|[F1 · Common suffixes and the exact state complexity of Fibonacci shifts](components/F1/README.md)|[`39effc94c7`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/39effc94c79cf8218fb2514ee0cf3827a934e4cc/results/fibonacci-msd)|5|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000029&version=1)|[#1525](https://github.com/LeanPool/lean-pool/pull/1525), [#1573](https://github.com/LeanPool/lean-pool/pull/1573)|
|[F2 · The zero-extended state complexity of Fibonacci shifts has least linear dimension nine](components/F2/README.md)|[`ede20e6a9c`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/ede20e6a9c08dd05a027da039ea859802c85f6d4/results/fibonacci-nine)|1|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000027&version=1)|[#1573](https://github.com/LeanPool/lean-pool/pull/1573)|
|[F3 · Linear dimensions six and nine for the state complexity of Fibonacci shifts](components/F3/README.md)|[`3ecc8af29d`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/3ecc8af29d8cb07049d3b1058da9cb42ffe9fbab/results/fibonacci-ring)|3|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000159&version=1)|[#1573](https://github.com/LeanPool/lean-pool/pull/1573)|
|[F4 · The distribution of state counts for shifts of the Fibonacci word](components/F4/README.md)|[`4519c5a357`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/4519c5a357499249b727accfb11424924063e07b/results/fib-distribution)|6|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000160&version=1)|[#1573](https://github.com/LeanPool/lean-pool/pull/1573)|
|[F5 · Exact counts and sums for Fibonacci shifts up to any cutoff](components/F5/README.md)|[`91e939f738`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/91e939f73808391b7521237fceb88a0fe1583f18/results/fibonacci-prefix)|3|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000161&version=1)|[#1573](https://github.com/LeanPool/lean-pool/pull/1573)|
|[F6 · Linear dimensions of Fibonacci shift counts over commutative semirings](components/F6/README.md)|[`333ed3351e`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/333ed3351e4d861eb4aee74f33034c6c95802286/results/fib-threshold)|5|—|[#1573](https://github.com/LeanPool/lean-pool/pull/1573)|

Counts are for named comparison targets, which can overlap. The registry links identify specific Palomar versions. The Lean Pool links point to merged ports, where names, toolchains or the range of statements can differ. A dash means no corresponding entry is asserted here. See [CATALOG.json](CATALOG.json) for the per-target source locations, transitive axiom lists from the source checks and commit identifiers.

## Reproduce

1. Download the versioned ZIP at the link above and the adjacent SHA256SUMS. In a directory containing the two files, run `sha256sum -c SHA256SUMS`. This checksum is for the supplied ZIP, not GitHub's generated archives.
2. Extract the ZIP. In its top directory, verify the listed files and see the commands for one example with `python3 -IB check.py --commands F1`. This offline inventory check requires only Python 3.10 or later. The catalogue keys such as `F1` identify components.
3. Use a fresh copy and the indicated component directory. On Linux with Git, Bash, GNU tools, Python 3 and Elan installed, run the commands below. Lake fetches dependencies and caches. The first run requires network access and room for Mathlib. Run one component at a time.

```sh
cd components/F1
bash reproduce.sh
```

The projects pin Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Use the committed manifests. The Challenge files are comparison specifications and can contain placeholders. Check the solution modules for the proofs. The allowed standard axioms are `propext`, `Classical.choice` and `Quot.sound`. Reproduction scripts vary by project. Local replay does not substitute for an external comparison run. Consult each README for the exact scope and additional tools.

## Credit

Cite the [software distribution](CITATION.cff) with tag `fibonacci-shifts-v1.0.0` and the component's original commit. Preserve the [MIT notice](LICENSE) and specific notices in the source directories. See [credits and AI disclosure](CREDITS.md) for roles and the limits of these checks.
