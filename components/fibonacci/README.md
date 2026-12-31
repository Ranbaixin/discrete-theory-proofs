# Fibonacci shifts and the two linear dimensions

Run with Python 3.10 or later. The program uses the standard library and
the adjacent file `blocks.json`. It works offline.

```sh
python3 -IB fibonacci.py --self-test
```

Expected output

```text
985 legal words, 7206 illegal words, shifts 0 through 376
Input 11 gives 5 with six coordinates and 0 with nine.
H6 leading minors 2 2 2 -9 2 -1
H9 leading minors 2 4 10 3 1 -82 28 -8 1
8 damaged blocks rejected.
```

## Reading the numbers

The state count N(s) concerns the smallest partial output automaton
for the Fibonacci word shifted by s. Such an automaton reads a
**position**. The linear representations in this check read a **shift**
and return its state count. Six and nine refer to their dimensions.

Read the most significant digit first. A legal word has no consecutive
ones. Its value uses the weights 1, 2, 3, 5, 8, … from right to left.
Allow the empty word and leading zeros. For s = 0 and 1 the counts
are 2 and 3. Otherwise choose k with F(k+1) ≤ s < F(k+2), where
F(0) = 0 and F(1) = 1. Compute d = F(k+2) − 1 − s. Add to k the
least index in the greedy Fibonacci expansion of d, using k itself
for an empty expansion.

The program compares this arithmetic with two digit recurrences on
every legal word of length at most 12. On illegal shifts only the
nine-coordinate representation is required to give zero. Its value on
each illegal word of length at most 12 is checked separately.

For each sample matrix, row p and column q use the concatenation pq.
All 36 inputs of the smaller matrix are legal. The larger matrix uses
zero on illegal inputs. The program rebuilds the entries, checks the
integer right inverses and computes all leading principal minors by
exact elimination. The final minors −1 and 1 give full rank over the
rationals. The self-test changes one table entry, one inverse entry,
one prefix and one suffix separately in each block, after the file hash
check.

These are finite consistency checks. The proofs of the general state
count and the minimal dimensions are available in the
[Lean collection](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/fibonacci-shifts-v1.0.0).

## Sources and credit

* [F1](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/39effc94c79cf8218fb2514ee0cf3827a934e4cc/results/fibonacci-msd) supplies the count in `exact_msd` and `small_msd`.
* [F2](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/ede20e6a9c08dd05a027da039ea859802c85f6d4/results/fibonacci-nine) supplies `ZeroDigits.lean` and `Hankel.lean`.
* [F3](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/3ecc8af29d8cb07049d3b1058da9cb42ffe9fbab/results/fibonacci-ring) contains the same two files, the six-coordinate recurrence in `LegalDigits.lean`, the smaller block in `LegalRank.lean` and both integer inverses in `HankelInverse.lean`.

The sample data transcribe F3, reversing each Lean digit list to
reading order. OpenAI Codex prepared the Python implementation,
data extraction, checks and documentation. The original Lean files and
this companion use the MIT license.
