# Finite checks for binary codes of lengths 31, 32, 42 and 48

These programs check explicit codes, finite tables and packed data used by Lean verifiers. They separate calculations on examples from universal statements about codes.

## What each program checks

- [S4](components/S4/README.md) checks eight matrices, thirty triples and selected quotient and lift calculations. It needs the exact [version 3 TeX source](https://aixiv.online/src/2612.10246v3) as data. It does not classify all lifts.
- [S7](components/S7/README.md) checks full-sign stabilizers for four examples and enumerates 690,880 affine planes for each of six examples. Counts of moves can include equivalent codes.
- [S10](components/S10/README.md) reproduces seven tables for short codes. Copy S10 to its own workspace. From that copy, run `bash run.sh ../check-output` with a new output path outside the component. Three calculators are also in the [short-code collection](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/short-binary-codes-v1.0.0). The scripts are retained here so that one workflow can check all seven outputs.
- [S16](components/S16/README.md) rebuilds numerical inputs to a proof. Copy S16 into a fresh working directory as `cert`, next to the pinned `proof` checkout described there. The calculations compare integers, without changing the Lean sources.

## Source revisions

- [S4](components/S4/README.md) · [`a6faa040bafe3449c2c3379f06f38a6ca2739449`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/a6faa040bafe3449c2c3379f06f38a6ca2739449)
- [S7](components/S7/README.md) · [`cfb0b359e07552d7af42d467e0f3e36a3bbf41d3`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/cfb0b359e07552d7af42d467e0f3e36a3bbf41d3)
- [S10](components/S10/README.md) · [`fa92670dc3da26343989ac849e58abba7549b277`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/fa92670dc3da26343989ac849e58abba7549b277)
- [S16](components/S16/README.md) · [`f68a6f39022d97ebd3c6829b0f690bc0deb13301`](https://github.com/Ranbaixin/three-weight-code-involutions/tree/f68a6f39022d97ebd3c6829b0f690bc0deb13301)

## Reproduction

From the top directory of a clean copy run `python3 -IB check.py` with Python 3.10 or later. This offline check verifies the inventory. To reproduce any calculation, use a fresh copy of the individual directory and follow its README. Check the stated input versions and checksums first. The programs have different data requirements. Their results refer to specific inputs and counting conventions.

## Citation and credits

Use the release tag in [CITATION.cff](CITATION.cff) and cite the individual sources relevant to your work. [CONTENTS.json](CONTENTS.json) identifies the original commits. [CREDITS.md](CREDITS.md) records provenance and AI assistance.

The software in this collection is distributed under the terms in [LICENSES.md](LICENSES.md).
