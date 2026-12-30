# Testing a changed statement

A compiler error can mean that a hypothesis is too weak. It can also mean
that an import failed. This guide pairs each of thirteen deliberately
altered applications with one that Lean should accept. It covers the nine
specific components below. Use the original [statements and solutions](TARGETS.md)
for the full scope of each result.

## Run one pair

Start with the [trusted index and a checked content ZIP](CHECKS.md).
This example uses the [Fibonacci collection](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/fibonacci-shifts-v1.0.0).
In the index directory, set `archives` to the directory holding the original
content ZIP and run the following commands on x86-64 Linux with Python 3.11
or later. Keep `check.py`, `replay.py` and `controls.py` in the index directory.

```bash
set -eu
tools="$PWD"
python3 -IB check.py --archives "$archives" --only Z03
scratch=$(mktemp -d)
python3 -Im zipfile -e "$archives/fibonacci-shifts-v1.0.0.zip" "$scratch"
cd "$scratch/fibonacci-shifts-v1.0.0/components/F1"
python3 -IB "$tools/controls.py"
```

The preview prints the change **from the published negative input to the
positive control**. It checks the source fingerprint and requires no Lean
installation. In the F1 example the input permits every shift of at least
one. The theorem used in the proof requires a shift of at least two.

For the actual test, start with a trusted Lean installation and clean
dependencies. Use the pinned Lean 4.35.0 release and Lake manifest.
Lake can fetch dependencies and may need to build them from source.
Keep the same shell and F1 directory so that `tools` still points to the
index. Run each command once, without an outer `lake env`.

```bash
set -eu
lake build Solution
lake env python3 -IB "$tools/replay.py" --check
lake env python3 -IB "$tools/controls.py" --check
```

The [kernel replay](REPLAY.md) checks the solution modules and reports
transitive axioms. The last command invokes the Lean compiler twice
with `-j1 --stdin`. It sends the corrected input first, then the original
bytes. The released sources stay unchanged. Expect a successful positive check,
the diagnostic at `hs` on line 11, column 56, for the edit on line 7,
and a final match message. Require the
**exit status of the Python process** to be zero, even if the log looks
right. Lean must return 0 with no output for the positive input and 1 with
the exact expected diagnostic text on standard output for the negative
input. Both standard error streams must be empty.

## Other components

Repeat the procedure in a separate clean extraction. Use the collection
code in the first column for `--only` and the indicated build target
in place of `Solution`. The [download list](DOWNLOADS.sha256) and the
[release index](INDEX.md) identify the archives. The preview also prints
the target module and the negative input filename.

| Collection and component | Build target | Positive input | Published change |
|---|---|---|---|
| Z01/B9S | `TranslateSolution` | `420 + 64*m` ordered triples, allowing repeated indices | Constant 421 |
| Z01/C2-L | `Solution` | Two optimal support flags agree for `r ≤ 6` | Extend through 7 |
| Z03/F1 | `Solution` | Shift at least 2 | Allow 1 |
| Z03/F2 | `Hankel` | Least linear representation dimension 9 over ℕ under zero extension | Dimension 8 |
| Z04/T6 | `PointSolution` | `d ≤ n` for `d ≥ 2` with shift `s = 0` and `k = 0` | Require `d + 1` |
| Z05/T7-U | `Solution` | Base `k ≥ 2` | Allow 1 |
| Z05/T7R | `FactorEqualityLower` | For each `m ≥ 3`, some odd `p` with `3 ≤ p ≤ m` requires at least `(m-1)^2` states | Require `m^2` |
| Z08/B8R2 | `CentralSolution` | Dimension at most 10 for binary linear codes of length 32 with nonzero weights in {12, 16, 20} | Bound 9 |
| Z08/B16 | `Distance42` | [Five applications at length 42](CHECKS.md#inspecting-a-failed-lean-example) | Five changed conclusions |

B9S assumes a binary linear code of length 48 and dimension 8 with
nonzero weights in {20, 24, 28}. The label is the coordinate functional
on the code and `m` counts positions with the target label. The test
uses only the first part of `totals`. The positive control names the
unused local `let` binding `_p` to avoid a linter warning. The published
negative input retains `p`.

T6 uses `inclusive` on legal words starting in 1. At zero shift,
the tested application takes `k = 0` in the bound `d + (d-1)*k`.
T7R uses the existential choice in `worst_case_lower`. It counts the
explicit states of a partial machine for factor equality on the
sequence marking multiples of `p`.

B16 tests two constructions in different dimensions. The names
`FlatGap.four_attained` and `FlatGap.four_attained_six` share a prefix.
Five errors that repeat one construction and omit the other will fail the
check. The [reader](controls.py) compares the ordered line and column pairs
and the SHA256 of the complete output, including both actual and expected
types. This deliberately rejects even formatting changes. Inspect any
difference before interpreting it.

## Limits

After the positive check, a matching negative diagnostic shows that Lean
cannot use the given proof term at the altered signature as written. The altered proposition could still have a
different proof. These tests do not establish falsity, check all statements
in a collection, or perform an independent kernel replay. A source match
also cannot authenticate an installation or its compiled dependencies.
Keep the normal [reproduction steps](REPLAY.md) and project-specific checks.
