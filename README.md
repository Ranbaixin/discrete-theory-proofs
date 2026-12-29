# Discrete Theory · Lean proofs

This collection brings together verified Lean developments on finite codes, Boolean functions, automatic sequences and related discrete mathematics. Each project has a fixed source commit, a comparison specification and its own build instructions.

## Scope of this edition

The nine releases contain 54 components and 312 comparison targets. The index links 36 public Palomar entries and identifies direct Lean Pool counterparts for 299 targets. Links describe this edition. See the linked repositories for later changes.

For example, select [Fibonacci shifts](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/fibonacci-shifts-v1.0.0) for the distinction between legal shift words and zero extension. For the maximum dimension of a length-48 binary code with nonzero weights in {20, 24, 28}, select [binary codes of length 48](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/binary-codes-48-v1.0.0). Both releases include the exact statements and proof sources.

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

## Check a download

Fetch the named ZIP and SHA256SUMS attached to the same release. Run `sha256sum -c SHA256SUMS` before extracting. Inside the extracted directory run `python3 -IB check.py` for an offline cross-check of the source inventory. See the included README for the separate Lean build and replay steps.

## Credit and scope

Ran Baixin manages the project and its releases. See the [contribution and AI disclosure](CREDITS.md) and [MIT license](LICENSE). The collection records source versions and formal checks. No claim of priority or journal peer review is made.

## Citing a result

Use the collection title, the version tag, the relevant component and the original commit from the component index. Each release has a CITATION.cff. The root citation describes this index. For results from earlier publications, consult and cite the sources credited in the corresponding project.
