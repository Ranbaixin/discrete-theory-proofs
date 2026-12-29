# State counts for d-bonacci and Tribonacci shifts

[Version 1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/dbonacci-shifts-v1.0.0) · 8 self-contained Lean projects · 27 comparison targets

The minimum counts of live states at shifts one and two of the d-bonacci word are 2d − 1 and 3d − 2 for d ≥ 2. The library includes general lower bounds and separates canonical positive inputs from all valid inputs. The Tribonacci certificates cover shifts 0 through 32 and the additional shifts 33, 34, 43, 45, 80 and 82. This finite list does not establish a formula for every shift.

## Navigate the results

[THEOREMS.md](THEOREMS.md) quotes the challenge signatures. Open the referenced files for definitions, local variables and instances. The projects have separate Lake roots. Do not mix their modules in one Lean search path.

|Project|Fixed source|Targets|Palomar|Lean Pool|
|---|---|---:|---|---|
|[TRI33 · Tribonacci shifts 0 through 32](components/TRI33/README.md)|[`5bd53a7a02`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/5bd53a7a0236dd1152188a89e456fd9d1bf91b8f)|3|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000104&version=1)|[#1634](https://github.com/LeanPool/lean-pool/pull/1634)|
|[T3R · Six exact live-state counts for shifted Tribonacci words](components/T3R/README.md)|[`5282d57149`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/5282d57149639e2db2e5039d5873de0f95c7e12f/results/six-shifts)|6|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000205&version=1)|[#1634](https://github.com/LeanPool/lean-pool/pull/1634)|
|[T2 · State lower bounds for positive shifts of d-bonacci words](components/T2/README.md)|[`1d1e342657`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/1d1e342657ac8c63e853f5c5dca45243c05b5412/results/multinacci)|3|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000066&version=1)|[#1524](https://github.com/LeanPool/lean-pool/pull/1524), [#1564](https://github.com/LeanPool/lean-pool/pull/1564), [#1701](https://github.com/LeanPool/lean-pool/pull/1701)|
|[T4 · A Tribonacci state lower bound using only canonical inputs](components/T4/README.md)|[`135682b6be`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/135682b6be15213a688de9c9942d98e2bc820b4e/results/canonical)|1|—|—|
|[T5R · The last distinguishing suffix length for equal phases of shifted d-bonacci words](components/T5R/README.md)|[`a2ecd828ce`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/a2ecd828cee1056b0a303c5a78b7cdd9d0d0f26b/results/late)|2|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000206&version=1)|[#1564](https://github.com/LeanPool/lean-pool/pull/1564), [#1701](https://github.com/LeanPool/lean-pool/pull/1701)|
|[T6 · Positive canonical inputs preserve the state complexity of shifted d-bonacci words](components/T6/README.md)|[`655e938582`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/655e9385823f5ac940350f0828510bb4e4028d7c/results/positive-canonical)|4|[entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000045&version=1)|[#1524](https://github.com/LeanPool/lean-pool/pull/1524), [#1564](https://github.com/LeanPool/lean-pool/pull/1564), [#1701](https://github.com/LeanPool/lean-pool/pull/1701)|
|[T16 · Classifying all single-suffix phase tests for shifted d-bonacci words](components/T16/README.md)|[`9ea6455fc1`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/9ea6455fc12758402cbd674c97f15051b246ad48/results/phase-probes)|4|—|[#1524](https://github.com/LeanPool/lean-pool/pull/1524), [#1564](https://github.com/LeanPool/lean-pool/pull/1564), [#1701](https://github.com/LeanPool/lean-pool/pull/1701)|
|[T21 · Two exact shifts and a place-value bound for d-bonacci words](components/T21/README.md)|[`2fccc19a45`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/2fccc19a4596fc4ec72d0cefc23daa53bcc01ca3/results/shift-checkpoints)|4|—|[#1701](https://github.com/LeanPool/lean-pool/pull/1701)|

Counts are for named comparison targets, which can overlap. The registry links identify specific Palomar versions. The Lean Pool links point to merged ports, where names, toolchains or the range of statements can differ. A dash means no corresponding entry is asserted here. See [CATALOG.json](CATALOG.json) for the per-target source locations, transitive axiom lists from the source checks and commit identifiers.

## Reproduce

1. Download the versioned ZIP at the link above and the adjacent SHA256SUMS. In a directory containing the two files, run `sha256sum -c SHA256SUMS`. This checksum is for the supplied ZIP, not GitHub's generated archives.
2. Extract the ZIP. In its top directory, verify the listed files and see the commands for one example with `python3 -IB check.py --commands T2`. This offline inventory check requires only Python 3.10 or later. The catalogue keys such as `T2` identify components.
3. Use a fresh copy and the indicated component directory. On Linux with Git, Bash, GNU tools, Python 3 and Elan installed, run the commands below. Lake fetches dependencies and caches. The first run requires network access and room for Mathlib. Run one component at a time.

```sh
cd components/T2
bash reproduce.sh
```

The projects pin Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Use the committed manifests. The Challenge files are comparison specifications and can contain placeholders. Check the solution modules for the proofs. The allowed standard axioms are `propext`, `Classical.choice` and `Quot.sound`. Reproduction scripts vary by project. Local replay does not substitute for an external comparison run. Consult each README for the exact scope and additional tools.

## Credit

Cite the [software distribution](CITATION.cff) with tag `dbonacci-shifts-v1.0.0` and the component's original commit. Preserve the [MIT notice](LICENSE) and specific notices in the source directories. See [credits and AI disclosure](CREDITS.md) for roles and the limits of these checks.
