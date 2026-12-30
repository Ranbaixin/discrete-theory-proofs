# Checking a download

Use Python 3.11 or later. Start with a trusted copy of this index. The
index ZIP and each of the thirteen content ZIPs have their own checksum
attachment named `SHA256SUMS`. Save each checksum beside its ZIP in a
separate directory. For the tools, verify the attachment before unpacking.

```sh
set -eu
sha256sum -c SHA256SUMS
python3 -Im zipfile -e proof-index-v1.11.0.zip .
cd proof-index-v1.11.0
python3 -IB check.py
```

This checks the files listed in the index inventory, including the six
other Python tools, and prints a download list. It does not inspect any
content ZIP yet. A checksum from the same source cannot authenticate the
publisher. The published Git revision provides a second way to check
the files. Use the release attachment for these commands because GitHub's
automatic source archives can have different names and ZIP bytes.

## One collection or all thirteen

Put the original content ZIPs, still compressed and with their published
filenames, in one directory. From the index directory, set the path below
to that directory. Example for Z03 (Fibonacci shifts) and Z01 (length 48)
together, then for a complete collection.

```sh
archives=/path/to/content
python3 -IB check.py --archives "$archives" --only Z03 Z01
python3 -IB check.py --archives "$archives"
```

The first command requires both named ZIPs. The second requires all
thirteen. A missing, renamed or damaged selection fails the check. Extra
files in the directory are ignored. Only use the final count after a zero
exit status. With all thirteen present the expected count is

```
Checked 13/13 archives, 3138 files, 60 Lean projects, 332 comparison targets.
```

[check.py](check.py) compares each selected ZIP with its fixed digest,
then reads the internal manifest and recomputes the checksum of every
listed member. These files are read in memory. The checker neither extracts
them nor runs any program inside them. For each Lean project it compares
the set of declaration names in the designated configuration with the
project's catalogue and the [index rows](locations.tsv). B26 uses
`palomar.json`. The two calculation archives U01 and U02 add files only.
A comparison target may occur in more than one project.

To read the statements, use [locate.py](FIND.md). For compilation, kernel
replay and axiom checks, follow [REPLAY.md](REPLAY.md). For a separate
comparison of exported statements and exact per-theorem axiom lists,
follow [COMPARE.md](COMPARE.md). To check the
separate public registration records, follow [REGISTRY.md](REGISTRY.md).

## Inspecting a failed Lean example

Some components include deliberately altered statements. A successful
negative test must fail for the intended reason. Some older
`reproduce.sh` scripts match only fragments of Lean's message. Neither a
nonzero compiler exit nor the script's final success message establishes
that each intended mismatch occurred. The index checker and replay tool
do not run these examples. For F1, B16 and seven other components,
[run the paired controls](CONTROLS.md) to check the complete messages.

After building the solution from a verified ZIP, work in the corresponding
component directory. Here is the F1 check on Linux. Keep the full output
outside the component.

```sh
set -eu
log=$(mktemp)
status=0
lake env lean --stdin < negative.in >"$log" 2>&1 || status=$?
cat "$log"
test "$status" -eq 1
```

Check the messages even if the last command succeeds. For F1 expect a
single application type mismatch on line 11 at `hs` in `exact_msd s hs`.
Its type is `1 ≤ s`, while the theorem requires `2 ≤ s`. This test checks
the attempted use of a theorem. It does not determine the minimum number
of states for shift 1. See the separate theorem `FibShift.small_msd`.

For B16 use `Negative.txt` in place of `negative.in`. Compare all five
type mismatches with the five distinct terms in that file. Check the full
identifier, position and both types for each. The table highlights the
changed clauses. The line numbers refer to the unmodified file.

|Line|Term|Clause supplied by the theorem|Clause requested in the example|
|---:|---|---|---|
|10|`FlatGap.high_weight_four`|`count i 28 ≤ 4`|`count i 28 ≤ 3`|
|15|`FlatGap.four_attained` on five variables|`count i 28 = 4`|`count i 28 = 5`|
|20|`FlatGap.four_attained_six` on six variables|`count i 28 = 4`|`count i 28 = 5`|
|28|`FlatGap.rigidity`|`count i 20 = 49`|`count i 20 = 50`|
|33|`FlatGap.distance_spectrum`|`t ≤ 5 ∨ t = 7`|`t ≤ 5 ∨ t = 6`|

A substring search for `FlatGap.four_attained` also matches the next
identifier. Two copies of the six-variable diagnostic would leave the
five-variable test unaccounted for. Reject missing, duplicate or
unexpected diagnostics, including import or elaboration failures unrelated
to the requested types. These tests complement the positive checks.
