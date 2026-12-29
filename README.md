# Suffix tests, shift bounds and periodic subspaces

These four Lean projects separate three counting conventions. They treat legal suffixes for positive canonical inputs, bounds on shifts from a fixed state budget when all inputs are specified, and the extra undefined residual under right-extension closure. A separate linear algebra argument treats periodic subspaces.

## How to choose a project

For a partial machine on positive canonical inputs, the first digit is one. The [guarded tests](components/S1/guarded-layers/README.md) compare suffixes that remain legal across phases. Padding a suffix in a proof does not require the machine to work on padded positions. Stronger numerical estimates appear in the [d-bonacci collection](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/dbonacci-shifts-v1.0.0).

For [all-input shift bounds](components/S2/shift-bounds/README.md), the initial state counts, padded words are tested and illegal inputs must have undefined output. The argument inverts a lower bound on the number of explicit states to constrain a shift. The thresholds in the arithmetic calculation do not imply that a machine attains the bound.

For [residuals](components/S2/residuals/README.md), count functions on suffixes. If some input has undefined output and every extension of any such input has undefined output, there is exactly one residual that is undefined on the empty suffix. With finite residual sets, the total count exceeds the live count by one. This argument does not force an extra explicit state in a partial machine.

The [periodic subspace lemma](components/S1/cycle-flag/README.md) has its own hypotheses. The repetition of powers holds on the whole rational vector space. The result does not assume that the filtration terms are nested or assert a new theorem about substitutions.

## Source revisions

- [S1](components/S1/README.md) · [`4178ef9eae0beb69f9e52476352e61e7fea92537`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/4178ef9eae0beb69f9e52476352e61e7fea92537)
- [S2](components/S2/README.md) · [`2e0c6a9a977f60bf8f5b7eaef31becd370f662d7`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7)

## Replaying the proofs

Use a separate working directory for each Lake project. Several projects reuse module names. In a fresh copy run `python3 -IB check.py` from the top level, then follow the README in the chosen directory. Inside that directory, use Lean 4.35.0 and the pinned Mathlib dependencies. The check script prints the build command for each project. See [the declarations](THEOREMS.md) for source locations and recorded axiom sets.

|Project and instructions|Solution|Targets|Replayed modules|Negative checks|
|---|---|---:|---:|---:|
|[components/S1/guarded-layers](components/S1/guarded-layers/README.md)|`PointSolution`|4|8|1|
|[components/S1/cycle-flag](components/S1/cycle-flag/README.md)|`CycleFlag`|1|2|1|
|[components/S2/residuals](components/S2/residuals/README.md)|`Solution`|1|2|5|
|[components/S2/shift-bounds](components/S2/shift-bounds/README.md)|`Solution`|9|14|16|

The table summarizes the existing checks on these proof sources. They include kernel replay, axiom inspection and comparison with Lean, con-ron in verified mode and NanoDa. Counts of targets include arithmetic and intermediate results. The challenge files contain intentional holes. The solution imports exclude them.

For an independent comparison, read the target names and module pair in each `comparator.json`. A normal Lake build or an inventory check does not run the three checkers. The component READMEs describe which steps their commands cover. For the other steps the checkers must be installed and invoked separately. For a comparison setup that requires external commands, specify `con-ron --verified --jobs=1` and `nanoda_bin`. Inspect the configuration first. Some projects supply those commands through a separate verification driver.

S1 retains comparison logs and export checksums. The raw exports were not retained. The S2 replay counts include the solution wrappers, checked separately from the export comparison.

## Citation and credits

Use the release tag in [CITATION.cff](CITATION.cff) and cite the individual sources relevant to your work. [CONTENTS.json](CONTENTS.json) identifies the original commits. [CREDITS.md](CREDITS.md) records provenance and AI assistance.

The software in this collection is distributed under the terms in [LICENSE](LICENSE).
