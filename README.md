# Finite experiments and certificate generators for automatic sequences

These programs reconstruct suffix witnesses, compare factors under different input conventions, check finite Tribonacci graphs and generate two fixed sets of Lean certificates.

## What each program checks

- [S5](components/S5/README.md) checks legal-suffix witnesses for 513 Fibonacci shifts and a finite calculation with addition capped at five. For the general theorems see the [Fibonacci collection](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/fibonacci-shifts-v1.0.0).
- [S6](components/S6/README.md) treats two factor comparison experiments. Reachable pairs in a construction and the states of a minimal automaton measure different quantities. The aligned complete automata include the empty right language.
- [S8](components/S8/README.md) checks selected finite graphs, neighbouring shifts and arithmetic using the exact [version 3 TeX source](https://aixiv.online/src/2612.10257v3) as data. Such checks alone give no asymptotic or minimal recurrence result.
- [S11](components/S11/README.md) regenerates 39 certificate files or 41 with shifts 44 and 81. It does not generate later extensions or run Lean.

## Source revisions

- [S5](components/S5/README.md) · [`4c38100251c410d155a53e7af5a67d3931de867f`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/4c38100251c410d155a53e7af5a67d3931de867f)
- [S6](components/S6/README.md) · [`d5ca3c77aea67979d74338c3c1a10bc096ed5651`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/d5ca3c77aea67979d74338c3c1a10bc096ed5651)
- [S8](components/S8/README.md) · [`57e4f5f6e2f53fd9bc48b934ee2f1d8b4aa8727b`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/57e4f5f6e2f53fd9bc48b934ee2f1d8b4aa8727b)
- [S11](components/S11/README.md) · [`1c81874731edf902a26eaaace619e2756c6a7608`](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/1c81874731edf902a26eaaace619e2756c6a7608)

## Reproduction

From the top directory of a clean copy run `python3 -IB check.py` with Python 3.10 or later. This offline check verifies the inventory. To reproduce any calculation, use a fresh copy of the individual directory and follow its README. Check the stated input versions and checksums first. The programs have different data requirements. Their results refer to specific inputs and counting conventions.

## Citation and credits

Use the release tag in [CITATION.cff](CITATION.cff) and cite the individual sources relevant to your work. [CONTENTS.json](CONTENTS.json) identifies the original commits. [CREDITS.md](CREDITS.md) records provenance and AI assistance.

The software in this collection is distributed under the terms in [LICENSES.md](LICENSES.md).
