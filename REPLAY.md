# Replaying a Lean proof from the releases

The eleven Lean source ZIPs contain 60 independently built components. Use this
guide to check the proof behind a [specific statement](TARGETS.md). The two
[calculation collections](GUIDE.md) have their own instructions.

For deliberately invalid inputs, [inspect the full diagnostic](CHECKS.md#inspecting-a-failed-lean-example).
Some older scripts use partial text matches. The examples for F1 and B16
show how to distinguish the intended mismatch from an unrelated failure.

After replay, [check a corrected input and its negative counterpart](CONTROLS.md) for the nine supported components. The small example below is for replay only.

For the separate challenge and solution exports, use [the comparison guide](COMPARE.md). It also checks the precise axiom set recorded for each theorem.

## Try a small example

Use Linux, Python 3.11 or later, Git and an installation of Lean managed by
Elan. Save [replay.py](replay.py) outside the extraction directory, using the
raw file from this edition. Use a trusted copy. The script has no Python
dependencies outside the standard library.

Download the named ZIP and its SHA256SUMS from the
[shift methods release](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/shift-methods-v1.0.0).
Check the ZIP hash against the same filename in a trusted copy of
[DOWNLOADS.sha256](DOWNLOADS.sha256). The checksum for this example is
`e5884f3586abab4cbb2681706b225e6fd06c2eca9bde440e18046ab8211e1a26`.
In a new directory containing just the two downloads and replay.py, run

```bash
set -eu
reader="$PWD/replay.py"
sha256sum --check SHA256SUMS
python3 -Im zipfile -e shift-methods-v1.0.0.zip .
cd shift-methods-v1.0.0
python3 -IB check.py
cd components/S2/residuals
python3 -IB "$reader"
```

This first pass reads files offline. It should find the statement
`PartialObservation.one_sink` and the two modules `DeadResidual` and `Solution`.
For a partial response function, a prefix gives a residual by fixing the
prefix and varying the suffix. A residual is live if it is defined on the
empty suffix. Suppose the reachable residuals and the live ones are finite.
If some prefix gives an undefined response and every undefined response stays
undefined on extension, there is exactly one more reachable residual than
there are live residuals.

Stay in that component directory for the next commands. Lake may download Lean,
the dependencies and Mathlib build artifacts. Use the exact versions in the ZIP.

```bash
lake exe cache get
lake build Solution
lake env python3 -IB "$reader" --check
```

The checker will name each of the two modules and print the theorem's
transitive axioms. A missing module, nonzero checker exit, missing target or
unexpected axiom fails the check. If the cache is unavailable, a source build
can take much longer. Never put a build tree from a different component in
`LEAN_PATH`.

## Choose another component

1. Find its [release](README.md), download the attached ZIP and checksum,
   and compare the digest with [the index](DOWNLOADS.sha256) before extracting.
   Use a new directory and the ZIP whose name matches the
   release tag. Run the included `check.py` in its top directory.
2. Change into the corresponding directory below `components/`. Run
   `python3 -IB "$reader"` for the solution name, local modules and theorem
   names. The script checks a pinned SHA256 inventory of every component file
   except the Lake working directory. Keep logs and additional files outside
   the component.
3. In that directory, fetch the pinned dependencies and build the solution
   printed by the first pass. Run `lake env python3 -IB "$reader" --check`.
   Use a clean local build. The script expects its existing object files and
   does not establish where they came from. Keep the separate projects apart
   even if both use the same name, such as `Solution` or `Instances`.

All 60 components use Lean 4.35.0 and
[Mathlib at 56a0058](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679).
The selected entry comes from `comparator.json`. A package name can differ
from the solution. For example, B17 builds `HeavySpectrum` despite the older
package name `Distance42` in its dependency manifest. Always specify the
solution explicitly. The published Lean Pool adaptations use separate trees
and toolchains.

## What is replayed

[Lean 4.35.0's checker](https://github.com/leanprover/lean4/blob/eb6cafb7290e8bd5f2937522d8d804f58f02bafc/src/LeanChecker.lean#L17-L43)
ordinarily replays the declarations of the selected module against its
imported environment. It can match submodules by name. Building a root imports
its dependencies, but checking only that root can miss the files where the
theorems were proved.

The following ten components have short replay instructions in their ZIPs.
For these, the reader uses `--fresh` to replay the solution with its imports
from an empty environment. This can require substantial memory and time.
[Lean's replay routine](https://github.com/leanprover/lean4/blob/eb6cafb7290e8bd5f2937522d8d804f58f02bafc/src/Lean/Replay.lean#L176-L187)
skips unsafe and partial constants. The comparison targets are theorems.
All ten had a separate fresh replay during verification. Here is the exact
extra command for P1 after building `CompleteSolution`, with no helper needed.

```bash
lake env leanchecker --fresh --verbose CompleteSolution
```

|Component|Solution for a fresh check|Local modules|Compared declarations|Defined in|
|---|---|---:|---:|---|
|P1|CompleteSolution|112|3|Arbitrary|
|P2m|SharpSolution|115|1|SelfSharp|
|B2|ExactSolution|12|1|ExactSolution|
|B3|PlaneSolution|13|1|PlaneSolution|
|B1|ExactSolution|86|1|ExactFour|
|TRI33|Solution|36|3|Solution|
|T2|MultiSolution|5|3|MultiGrowth|
|T3R|Solution|9|6|Instances.Shift33, Instances.Shift34, Instances.Shift43, Instances.Shift45, Instances.Shift80, Instances.Shift82|
|T4|Canonical|3|1|Canonical|
|T5R|CutoffSolution|5|2|Late and Precise|

For the other 50 components the reader runs the ordinary checker once per
local module reachable from the solution. This mode relies on already
installed external imports. In either mode the reader queries `#print axioms`
for every compared theorem and accepts only subsets of `propext`,
`Classical.choice` and `Quot.sound`.

A comparison challenge may deliberately omit proofs. The reader never
imports the challenge root for these checks. B1's separate `ExactIndices`
is outside its solution and challenge import trees. The reader is specific
to the pinned files and syntax of these releases. Use the original
[statements and proofs](TARGETS.md), comparison specifications, negative
tests and component instructions for the other checks. Successful replay
alone does not establish mathematical interpretation, priority or peer review.
