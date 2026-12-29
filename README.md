# Column-pair bounds and a five-row classification table

For eight-dimensional binary codes of length 48 with nonzero weights in {20, 24, 28}, two results bound counts of pairs of positions with specified sums of column functionals. A third statement computes the extrema of a separate integer relaxation. For length 32 a finite argument checks the converse and distinctness for a table of twelve ordered tuples.

## What the two computations count

At [length 48](components/S12/README.md), an unordered pair refers to two distinct coordinate positions. Multiplicities matter. Write s(a) for the number of pairs whose column functionals sum to a, and p for s(0). For nonzero a the bounds are p − 8 ≤ s(a) ≤ 16 − p. For distinct nonzero a and b the four counts at 0, a, b and a + b sum to at most 25. Neither projectivity nor a symmetry assumption is required.

The relaxation in `punctureTable` tests four dual coefficients together with the listed moment and integrality conditions. For up to three zero columns its maximum is 12. With four it is 9, and with five the test is infeasible. These are constraints on the integer model. They do not give code constructions. The [length-48 proof collection](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/binary-codes-48-v1.0.0) contains the sharper bound for actual codes.

At [length 32](components/S15/README.md), the first row must be one of fourteen representatives. Only the remaining four rows are in increasing order. Row tests, pairwise XOR tests and a prescribed total XOR give a list of twelve distinct ordered tuples. For the separate classification up to coordinate permutations, see the [short-code proof collection](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/short-binary-codes-v1.0.0).

## Source revisions

- [S12](components/S12/README.md) · [`65cef70985da4de3a410b1ee483a101c30137399`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/65cef70985da4de3a410b1ee483a101c30137399)
- [S15](components/S15/README.md) · [`1413dd346d0a31f045bc0fcfebb2364e8a7bd49c`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/1413dd346d0a31f045bc0fcfebb2364e8a7bd49c)

## Replaying the proofs

Use a separate working directory for each Lake project. Several projects reuse module names. In a fresh copy run `python3 -IB check.py` from the top level, then follow the README in the chosen directory. Inside that directory, use Lean 4.35.0 and the pinned Mathlib dependencies. The check script prints the build command for each project. See [the declarations](THEOREMS.md) for source locations and recorded axiom sets.

|Project and instructions|Solution|Targets|Replayed modules|Negative checks|
|---|---|---:|---:|---:|
|[components/S12](components/S12/README.md)|`Solution`|3|8|10|
|[components/S15](components/S15/README.md)|`Clique32Exact`|2|4|6|

The table summarizes the existing checks on these proof sources. They include kernel replay, axiom inspection and comparison with Lean, con-ron in verified mode and NanoDa. Counts of targets include arithmetic and intermediate results. The challenge files contain intentional holes. The solution imports exclude them.

For an independent comparison, read the target names and module pair in each `comparator.json`. A normal Lake build or an inventory check does not run the three checkers. The component READMEs describe which steps their commands cover. For the other steps the checkers must be installed and invoked separately. For a comparison setup that requires external commands, specify `con-ron --verified --jobs=1` and `nanoda_bin`. Inspect the configuration first. Some projects supply those commands through a separate verification driver.

For S12 the published README and its checksum differ from an earlier test copy. The proofs, dependencies, comparator configuration and tests match. For S15 the six negative checks comprise two changed types and four comparator mutations.

## Citation and credits

Use the release tag in [CITATION.cff](CITATION.cff) and cite the individual sources relevant to your work. [CONTENTS.json](CONTENTS.json) identifies the original commits. [CREDITS.md](CREDITS.md) records provenance and AI assistance.

The software in this collection is distributed under the terms in [LICENSE](LICENSE).
