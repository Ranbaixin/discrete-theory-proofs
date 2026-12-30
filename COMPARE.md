# Does this proof answer this question?

A solution can compile and still answer a different question. Compare the
selected declarations in the separately exported challenge and solution,
then read the axiom list of each solution theorem. This guide covers the 60
Lean components of the thirteen v1.0.0 content ZIPs. It uses the original
Lean 4.35.0 projects. Lean Pool ports have their own tools and dependencies.

## Start with one short comparison

In [T4](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/dbonacci-shifts-v1.0.0)
the bound is `2*m ≤ n` when `3 ≤ m` and the machine satisfies `CanonicalOK`
at shift `weight m - 1`. The challenge uses `Nat` and anonymous hypotheses.
The proof uses `ℕ` and names for those hypotheses. A text comparison
would flag differences even though the theorem types agree.

Download the **attached** `dbonacci-shifts-v1.0.0.zip`. Start in a clean
directory with the verified [index files](CHECKS.md) and that ZIP. Leave the ZIP in place. On
Linux with Bash and Python 3.11 or later, run the following in one shell.

```bash
set -euo pipefail
umask 077
index=$PWD
archive="$index/dbonacci-shifts-v1.0.0.zip"
python3 -IB check.py --archives "$index" --only Z04
work=$(mktemp -d)
work=$(cd "$work" && pwd -P)
python3 -Im zipfile -e "$archive" "$work"
cd "$work/dbonacci-shifts-v1.0.0/components/T4"
tool="$index/compare.py"
python3 -IB "$tool"
python3 -IB "$tool" --config > "$work/pair.json"
python3 -IB "$tool" --queries > "$work/queries.lean"
cat "$work/pair.json" "$work/queries.lean"
```

This stage works offline. It checks the component inventory and prepares
two files. Look for `Tribonacci.Canonical.lower` in `Challenge.lean` at
line 58 and `Canonical.lean` at line 214. Both exports must include that
theorem. Only the solution is imported for `#print axioms`.

## Run the comparator and check the log

Use a trusted installation of the pinned Lean toolchain and dependencies,
Git, `which`, `env` and working Bubblewrap (`bwrap`). Use an isolated
machine or account without private data. Installing tools, resolving
dependencies and getting the Mathlib cache may use the network. Allow space
for build products. A fresh component may share a trusted dependency cache.
The example assumes the pinned dependencies and their build artifacts are
available. For a fresh setup see the [build instructions](REPLAY.md).

Check `lean --version` for `4.35.0` and commit
`eb6cafb7290e8bd5f2937522d8d804f58f02bafc`. Inspect the command paths. Keep
the sandbox enabled and the original `lake-manifest.json` unchanged.
The following commands put the trusted toolchain first for this shell.

```bash
lean --version
prefix=$(lean --print-prefix)
export PATH="$prefix/bin:$PATH"
which lake leanchecker leanexport con-ron nanoda_bin bwrap git env
status=0
lake comparator --config="$work/pair.json" > "$work/comparison.log" 2>&1 || status=$?
printf '%s\n' "$status" > "$work/status"
cat "$work/comparison.log"
test "$status" -eq 0
for kernel in con-ron nanoda 'Lean default'; do
    grep -Fxq "$kernel kernel accepts the solution" "$work/comparison.log"
done
grep -Fxq 'Your solution is okay!' "$work/comparison.log"
lake env lean --stdin < "$work/queries.lean" > "$work/axioms.txt"
cat "$work/axioms.txt"
python3 -IB "$tool" --audit "$work/axioms.txt"
python3 -IB "$tool"
```

T4 should report all three axioms, `propext`, `Classical.choice` and
`Quot.sound`. The last preview rechecks the source tree. Keep the outputs
in `"$work"` along with the tool versions. The comparison log should show
both builds and exports before the three acceptance messages. A nonzero
exit also occurs for missing tools, dependency problems or resource
limits. Read the first error before drawing a mathematical conclusion.

## What these checks cover

- [compare.py](compare.py) reads a pinned copy of [replay.py](replay.py) and
  [statements.tsv](statements.tsv). It matches the component against the
  exact v1.0.0 inventory, excluding the Lake working directory. Use a fresh, trusted Lake directory. The script invokes
  no build tool. `--config` preserves the modules, target list, permitted
  axioms and any definition list. It requests `con-ron --verified --jobs=1`
  and `nanoda_bin`. Keep both labels exactly as generated. In this Lean
  version the lowercase `noda` substring selects the NanoDa input format.
  The jobs flag applies only to con-ron.
- In 57 projects covering 319 targets the original comparison JSON omits
  external kernels. The generated file is a local checking aid. Keep the
  published configuration bytes for registry or archive identification.
  The other three (`B26`, `S2/residuals` and
  `S2/shift-bounds`) already specify both commands. In B26 the registry
  file `palomar.json` covers the same declarations as `comparator.json`
  and omits the external commands. Leave both files intact.
- [Lake at this revision](https://github.com/leanprover/lean4/blob/eb6cafb7290e8bd5f2937522d8d804f58f02bafc/src/lake/Lake/CLI/Check.lean#L516-L537)
  compares selected declarations across the two exports and checks
  allowed axioms on the solution side. It runs the two requested
  checkers and its default kernel on the solution export. Expect
  `sorry` warnings for the open goals of a freshly built challenge.
  Never use the challenge as a proved dependency. Keep the
  [separate replay](REPLAY.md) for checks on compiled modules.
- `--audit` compares each saved answer with its recorded axiom set.
  It rejects missing, unexpected or repeated names and even a change to
  a smaller set. Set order may vary. Supply only your own short, plain-text output.
  The evidence for how that text was produced comes from running the commands in a
  trusted environment. None of these checks establishes that the challenge
  faithfully states the intended mathematics. Read the definitions on
  [both sides](BROWSE.md).

## Reading the table and choosing another component

[statements.tsv](statements.tsv) has one row for each of 332 comparison
targets. The first three fields match [locations.tsv](locations.tsv).
The next two give the module roots to compare. The two file positions are
relative to the component, with one-based line numbers. One challenge and
139 proofs are in imported files. For example, find `ceilOffset` in
`OffsetGoal.lean` and `Offset.lean` under `S2/shift-bounds`.

The final column transcribes the solution's axiom record from `CATALOG.json`
or `CONTENTS.json` in the corresponding ZIP. The recorded counts are
323 with all three, eight with `Quot.sound` and `propext`, and one with
the empty set, marked `none` (`ThreeWeight.General.Clique32.twelve_distinct`
in S15). These are per-theorem records. Different proofs of the same
proposition can use different axioms.

To change projects, start from the first block with the corresponding ZIP,
group and component path. For example, choose `Z08`, the
[Boolean functions collection](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/boolean-and-code-bounds-v1.0.0)
and `components/B1`. Always use a new extraction and write every generated
file outside the component. For M01 and M02, run their top-level
`python3 -IB check.py` before building. S15 also includes `reproduce.py`.
Omit `--out` for its `static` mode. For `core` or `full`, give `--out`
a new absolute path outside the component. For `check`, reuse that path
to verify the saved output.

**A missing dependency on the challenge side.** For B1, building
`ExactSolution` alone can leave `Mathlib.LinearAlgebra.Matrix.Notation`
unavailable to `ExactChallenge.lean`. Fourteen Mathlib modules in the challenge
closure lie outside the solution closure. With the pinned dependencies
present, run the following from `components/B1` to check this case.

```bash
lake build +ExactChallenge:deps
lake env lean ExactChallenge.lean
```

The first command prepares the imports. The second reads the challenge.
Use `lake build ExactChallenge` if the compiled root itself is needed.
Continue with the full comparison for evidence about the solution.
