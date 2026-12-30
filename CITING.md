# Citing the software

[CSL JSON](software.csl.json) · [BibTeX](software.bib) · [Find a theorem](TARGETS.md)

Download **one** of the two files and import it into a reference manager.
Each contains the same thirteen records for proofs, methods and computations. Use the title and release tag
to choose a distribution. For a proof, also give the component directory, original
commit and full Lean name. Follow the source link in the theorem list for the
original revision. Cite the mathematical publications credited by that component
separately.

To cite the index tools themselves, use the separate [CITATION.cff](CITATION.cff)
for this repository together with the exact commit or tool release tag.
The credit covers curation and release management. See the
[AI and rights statement](CREDITS.md).

For example, to identify the exact count at a Fibonacci shift of at least two, cite
*Fibonacci shifts and linear representations*, version 1.0.0, component
`components/F1`, source revision
[`39effc94c79cf8218fb2514ee0cf3827a934e4cc`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/39effc94c79cf8218fb2514ee0cf3827a934e4cc/results/fibonacci-msd),
theorem [`FibShift.exact_msd`](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F1/Solution.lean#L16).
The BibTeX key is `dt-fibonacci-shifts-v1.0.0`. A finite experiment should be
identified by release, component, program and inputs.

The name Ran Baixin credits curation and maintenance of the distribution.
See [roles and AI use](CREDITS.md) and the individual source notices. The dates
below come from the public GitHub releases in UTC. They do not date the first
proof or establish priority. The root CITATION.cff describes the index itself.
For mixed licenses, see the [companion guide](GUIDE.md).

|Software|Release tag|Published (UTC)|Source|
|---|---|---|---|
|[Fibonacci shifts and linear representations](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/README.md)|[`fibonacci-shifts-v1.0.0`](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/fibonacci-shifts-v1.0.0)|2026-12-29|[commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/18457710c3d816eea980468eaee05874131495d1)|
|[Binary codes of length 48 and their column geometry](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/README.md)|[`binary-codes-48-v1.0.0`](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/binary-codes-48-v1.0.0)|2026-12-29|[commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/822fe6d5229d64ed12064119b7cece767b77251c)|
|[Binary codes of lengths 31 and 32](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/README.md)|[`short-binary-codes-v1.0.0`](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/short-binary-codes-v1.0.0)|2026-12-29|[commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/3f6b1fef0c61dcb946f52b30f83f9bcf97644594)|
|[Cubic Boolean functions and bounds for binary codes](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/README.md)|[`boolean-and-code-bounds-v1.0.0`](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/boolean-and-code-bounds-v1.0.0)|2026-12-29|[commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/e3b35f2316e7ea919aad54205e6bfb605fb8705d)|
|[State counts for d-bonacci and Tribonacci shifts](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/README.md)|[`dbonacci-shifts-v1.0.0`](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/dbonacci-shifts-v1.0.0)|2026-12-29|[commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/a8ffea27ee48d30758e3bc326c5364d7a28a9afe)|
|[Factor comparisons and periodic layers](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/README.md)|[`factor-comparisons-v1.0.0`](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/factor-comparisons-v1.0.0)|2026-12-29|[commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/0ff426471a3b53d3d51711ce8bd4a38f14ac179f)|
|[Colour-preserving switches and interpolation](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/README.md)|[`colour-switches-v1.0.0`](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/colour-switches-v1.0.0)|2026-12-29|[commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b)|
|[Dyadic oscillation of a sum of prime powers](https://github.com/Ranbaixin/discrete-theory-proofs/blob/2b21be26795fec76961d9c2a6695cd943f63af80/README.md)|[`prime-power-sums-v1.0.0`](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/prime-power-sums-v1.0.0)|2026-12-29|[commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/2b21be26795fec76961d9c2a6695cd943f63af80)|
|[Farthest cosets of punctured simplex codes](https://github.com/Ranbaixin/discrete-theory-proofs/blob/f75d763aa32b7e258293acdec8ade9ccba7551f0/README.md)|[`simplex-cosets-v1.0.0`](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/simplex-cosets-v1.0.0)|2026-12-29|[commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/f75d763aa32b7e258293acdec8ade9ccba7551f0)|
|[Suffix tests, shift bounds and periodic subspaces](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/README.md)|[`shift-methods-v1.0.0`](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/shift-methods-v1.0.0)|2026-12-29|[commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/6b8d11cba52e9a83849bdd54793ea51329e0618d)|
|[Column-pair bounds and a five-row classification table](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/README.md)|[`code-methods-v1.0.0`](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/code-methods-v1.0.0)|2026-12-29|[commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/c505b5f315522b38205e4b6f85925a1fb4f08ee2)|
|[Finite checks for binary codes of lengths 31, 32, 42 and 48](https://github.com/Ranbaixin/discrete-theory-proofs/blob/5a14e449a23869d6b8fa8d8a32fd396cc49d3541/README.md)|[`code-reproduction-v1.0.0`](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/code-reproduction-v1.0.0)|2026-12-29|[commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/5a14e449a23869d6b8fa8d8a32fd396cc49d3541)|
|[Finite experiments and certificate generators for automatic sequences](https://github.com/Ranbaixin/discrete-theory-proofs/blob/d993c66d9dcf7de0562f568f0e8ee516819f5a71/README.md)|[`automata-reproduction-v1.0.0`](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/automata-reproduction-v1.0.0)|2026-12-29|[commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/d993c66d9dcf7de0562f568f0e8ee516819f5a71)|
