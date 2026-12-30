# Discrete Theory · Lean proofs

This collection brings together verified Lean developments on finite codes, Boolean functions, automatic sequences and related discrete mathematics. Each Lean project has a fixed source commit, a comparison specification and its own build instructions.

[Find a theorem](TARGETS.md) · [Browse source pairs](BROWSE.md) · [Search offline](FIND.md) · [Compare statements](COMPARE.md) · [Replay a proof](REPLAY.md) · [Cite the software](CITING.md) · [Component index](INDEX.md) · [Methods, experiments and reading](GUIDE.md) · [Thirteen content releases](releases.json) · [ZIP hashes](DOWNLOADS.sha256)

**[B16 construction correction](GUIDE.md#b16-at-length-42).** For the length-42 examples, translate the projected columns before deleting the six zero positions. The guide includes a reproducible check of all seven examples using the original ZIP.

## Using the index offline

Run `python3 -IB check.py` here with Python 3.11 or later to verify the index and list the thirteen content ZIPs. They are separate downloads. To check a local collection, including the target names in each Lean comparison, see [Checking a download](CHECKS.md). When testing a deliberately wrong statement, [inspect the full Lean diagnostic](CHECKS.md#inspecting-a-failed-lean-example).

[Open a statement beside its proof](BROWSE.md) in a local HTML file. Choose one or more Lean collections. You can follow local imports, look up the original commit and find the citation key without installing Lean.

Run [paired statement tests](CONTROLS.md) for nine components. The [checker](controls.py) first restores the expected application, then runs the original negative input. It checks thirteen exact Lean diagnostics, including both length-42 constructions with similar names.

[Compare a challenge with its solution](COMPARE.md) using Lean, con-ron and NanoDa. The [table](statements.tsv) gives the two source positions and recorded axiom set for each of the 332 targets. Start with the short T4 example.

## Scope of this edition

The nine main proof releases contain 54 components and 312 comparison targets. The 36 public Palomar entries list 220 of those targets. Use the [registration guide](REGISTRY.md) to compare a ZIP with the public reports and a separate source checkout. For [301 targets](TARGETS.md#reading-the-lean-pool-column), it also links directly to Lean Pool statements and answers at specific merge commits. Links describe this edition. See the linked repositories for later changes.

For example, select [Fibonacci shifts](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/fibonacci-shifts-v1.0.0) for the distinction between legal shift words and zero extension. For the maximum dimension of a length-48 binary code with nonzero weights in {20, 24, 28}, select [binary codes of length 48](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/binary-codes-48-v1.0.0). Both releases include the exact statements and proof sources.

Search all 332 comparison targets in a local checkout with Python 3.11 or later. For example, `python3 -IB locate.py minimal_dimension` lists two Fibonacci results. See the [lookup guide](FIND.md) to select one and inspect its source in a verified ZIP.

## Browse the collections

Choose a title to open its release. The ZIP files include the original project roots, a machine-readable catalogue and an offline integrity checker. The counts refer to comparison targets, which may overlap.

|Collection|Source and reproduction|Projects|Targets|
|---|---|---:|---:|
|[Fibonacci shifts and linear representations](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/fibonacci-shifts-v1.0.0)|[Readme](https://github.com/Ranbaixin/discrete-theory-proofs/tree/18457710c3d816eea980468eaee05874131495d1)|6|23|
|[Binary codes of length 48 and their column geometry](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/binary-codes-48-v1.0.0)|[Readme](https://github.com/Ranbaixin/discrete-theory-proofs/tree/822fe6d5229d64ed12064119b7cece767b77251c)|8|16|
|[Binary codes of lengths 31 and 32](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/short-binary-codes-v1.0.0)|[Readme](https://github.com/Ranbaixin/discrete-theory-proofs/tree/3f6b1fef0c61dcb946f52b30f83f9bcf97644594)|8|155|
|[Cubic Boolean functions and bounds for binary codes](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/boolean-and-code-bounds-v1.0.0)|[Readme](https://github.com/Ranbaixin/discrete-theory-proofs/tree/e3b35f2316e7ea919aad54205e6bfb605fb8705d)|6|21|
|[State counts for d-bonacci and Tribonacci shifts](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/dbonacci-shifts-v1.0.0)|[Readme](https://github.com/Ranbaixin/discrete-theory-proofs/tree/a8ffea27ee48d30758e3bc326c5364d7a28a9afe)|8|27|
|[Factor comparisons and periodic layers](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/factor-comparisons-v1.0.0)|[Readme](https://github.com/Ranbaixin/discrete-theory-proofs/tree/0ff426471a3b53d3d51711ce8bd4a38f14ac179f)|14|53|
|[Colour-preserving switches and interpolation](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/colour-switches-v1.0.0)|[Readme](https://github.com/Ranbaixin/discrete-theory-proofs/tree/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b)|2|10|
|[Dyadic oscillation of a sum of prime powers](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/prime-power-sums-v1.0.0)|[Readme](https://github.com/Ranbaixin/discrete-theory-proofs/tree/2b21be26795fec76961d9c2a6695cd943f63af80)|1|5|
|[Farthest cosets of punctured simplex codes](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/simplex-cosets-v1.0.0)|[Readme](https://github.com/Ranbaixin/discrete-theory-proofs/tree/f75d763aa32b7e258293acdec8ade9ccba7551f0)|1|2|

See the [component index](INDEX.md) to find fixed revisions, Palomar entries and Lean Pool ports. The [machine-readable index](index.json) also gives release checksums and the full identifiers. Select the relevant collection and cite its tag together with the original component commit.

## Method libraries and finite calculations

|Companion|What to look for|Files|
|---|---|---|
|[Suffix tests, shift bounds and periodic subspaces v1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/shift-methods-v1.0.0)|Suffix tests on legal inputs, inverse bounds on shifts, residuals and periodic subspaces|[Guide](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/README.md) · [Statements](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/THEOREMS.md) · [ZIP](https://github.com/Ranbaixin/discrete-theory-proofs/releases/download/shift-methods-v1.0.0/shift-methods-v1.0.0.zip)|
|[Column-pair bounds and a five-row classification table v1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/code-methods-v1.0.0)|Pair sums, an integer relaxation and a table of twelve ordered tuples|[Guide](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/README.md) · [Statements](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/THEOREMS.md) · [ZIP](https://github.com/Ranbaixin/discrete-theory-proofs/releases/download/code-methods-v1.0.0/code-methods-v1.0.0.zip)|
|[Finite checks for binary codes of lengths 31, 32, 42 and 48 v1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/code-reproduction-v1.0.0)|Selected matrices, affine planes, seven short-code tables and packed data|[Guide](https://github.com/Ranbaixin/discrete-theory-proofs/blob/5a14e449a23869d6b8fa8d8a32fd396cc49d3541/README.md) · [Licenses](https://github.com/Ranbaixin/discrete-theory-proofs/blob/5a14e449a23869d6b8fa8d8a32fd396cc49d3541/LICENSES.md) · [ZIP](https://github.com/Ranbaixin/discrete-theory-proofs/releases/download/code-reproduction-v1.0.0/code-reproduction-v1.0.0.zip)|
|[Finite experiments and certificate generators for automatic sequences v1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/automata-reproduction-v1.0.0)|Fibonacci witnesses, factor comparisons, finite graphs and certificate generation|[Guide](https://github.com/Ranbaixin/discrete-theory-proofs/blob/d993c66d9dcf7de0562f568f0e8ee516819f5a71/README.md) · [Licenses](https://github.com/Ranbaixin/discrete-theory-proofs/blob/d993c66d9dcf7de0562f568f0e8ee516819f5a71/LICENSES.md) · [ZIP](https://github.com/Ranbaixin/discrete-theory-proofs/releases/download/automata-reproduction-v1.0.0/automata-reproduction-v1.0.0.zip)|

See the [companion guide](GUIDE.md) for the twelve original source trees and related publications. Each project describes its own input assumptions.

The [guide to two earlier proofs](GUIDE.md#coordinate-motion-and-rejection-counts-in-earlier-source-snapshots) covers permutations of code coordinates and the cost of explicit rejection in a Tribonacci shift machine. It gives the original revisions, commands to replay them and links to the Lean Pool proposals. A [separate note](GUIDE.md#checking-an-earlier-length-48-calculation) explains what the older length-48 certificate checks and where the Lean reduction still needs hypotheses. The ZIP contents and target counts are unchanged.

## Check a download

Our [replay guide](REPLAY.md) explains how to check imported proofs, including the ten components whose short replay instructions name only the root. Use [replay.py](replay.py) for an offline source check or for kernel replay and an axiom audit after building the selected component. The release attachments are unchanged.

For a proof or calculation, fetch the named ZIP and SHA256SUMS attached to its content release. Run `sha256sum -c SHA256SUMS` before extracting. Inside the extracted directory run `python3 -IB check.py` for an offline cross-check of the source inventory. Follow the included README for the separate build, replay or experimental steps. To check ZIPs saved in one directory, download [DOWNLOADS.sha256](DOWNLOADS.sha256) from this index and run `sha256sum --check --ignore-missing DOWNLOADS.sha256` there. Verify that your chosen filenames all appear in the output.

## Credit and scope

Ran Baixin manages the project and its releases. See the [contribution and AI disclosure](CREDITS.md) and [index license](LICENSE). For component terms, including data attributions and generated files, consult the release guides. The collection records source versions and formal checks. No claim of priority or journal peer review is made.

## Citing a result

Use the collection title, the version tag, the relevant component and the original commit from the component index. Each release has a CITATION.cff. The root citation describes this index. For results from earlier publications, consult and cite the sources credited in the corresponding project.
