# From a Palomar entry to the proof in a ZIP

Use [registry.py](registry.py) to check that a release contains the proof sources from a registered project. It works offline with Python 3.11 or newer. Start with a trusted copy of this catalogue, including [index.json](index.json) and [registrations.tsv](registrations.tsv).

## Example with Fibonacci shifts

For component F1, first request a list of files.

```sh
python3 -IB registry.py F1
```

This prints the five target names and the source revision. It also gives the exact download addresses. At this stage `checked` is false. The script never contacts a server. Save the following files without editing them.

| What to save | Local name |
| --- | --- |
| [Public entry, version 1](https://data.palomar-registry.org/entries/PALOMAR-2026-12-23-000029-v1.json) | `F1/entry.json` |
| [Mechanical report](https://data.palomar-registry.org/evidence/PALOMAR-2026-12-23-000029-v1/e744336c02f8e0c47b73627a5987b66976094f108988ff72bcde3bba11ee168c/mechanical-report.json) | `F1/mechanical-report.json` |
| [Automated review](https://data.palomar-registry.org/evidence/PALOMAR-2026-12-23-000029-v1/e744336c02f8e0c47b73627a5987b66976094f108988ff72bcde3bba11ee168c/review.json) | `F1/review.json` |
| [Project release asset](https://github.com/Ranbaixin/discrete-theory-proofs/releases/download/fibonacci-shifts-v1.0.0/fibonacci-shifts-v1.0.0.zip) | `fibonacci-shifts-v1.0.0.zip` |

Use the named asset under **Releases**. GitHub also offers an automatic source download with a different digest. The JSON digests depend on the original whitespace and line endings. Save the responses as files and avoid copying from a pretty printer.

```sh
python3 -IB registry.py F1 --records F1 --zip fibonacci-shifts-v1.0.0.zip
```

For F1 the output has `checked` set to true and reports 16 Lean files, 9 dependency pins and one automated review warning. Read the [entry](https://palomar-registry.org/entry?id=PALOMAR-2026-12-23-000029&version=1) for the warning about the earlier finite verification. To locate the proof of the general formula, search for `FibShift.exact_msd` with [the offline locator](FIND.md).

### Compare a separate source snapshot

Optionally add `--source PATH` to the check. Supply the **repository root** of a separate checkout at the registered commit. For F1 this is [the original repository at 39effc94](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/39effc94c79cf8218fb2514ee0cf3827a934e4cc), with a top-level license and a `results/fibonacci-msd` directory. Keep the checkout's original bytes. The tool compares the listed inputs, including both the project's copy of the license and the license at the repository root. Keep both copies for projects in subdirectories. It does not examine Git history, check which branch is current or scan unrelated files.

## What a match establishes

The [table](registrations.tsv) fixes 36 public entries at version 1, covering 220 comparison targets in this edition. Use the exact component ID from the first column. A component missing from this snapshot may have other evidence. Follow [the registry's versioned data paths](https://palomar-registry.org/llms.txt) to investigate later changes.

1. The catalogue pins the public entry bytes. The entry supplies the SHA256 values of both reports. The reader checks their source, workflow, review warnings, comparison names and permitted axiom set. The permitted set is a policy. Actual dependencies can be a subset. It checks the protected comparator separately from the original comparator because the checker assigns a new name to the challenge module.
2. The mechanical report supplies the hashes of the challenge, solution entry file, original comparator, formalization metadata, Lake configuration, manifest and license. For a subproject the license hash refers to the repository root. The reader matches it to the copy in the component.
3. The catalogue pins the release ZIP and a separate digest of all Lean files in the original project. For each relative path ending in `.lean`, in path order, concatenate the lowercase SHA256 of the file, two spaces, the path and a line feed. Hash the resulting UTF-8 bytes with SHA256. Paths use forward slashes and start inside the Lean project. This covers 1,571 file occurrences across the 36 components, including standalone challenges and shared files counted in each component.

Of the 220 targets, 84 have their proof in a file imported by the solution entry point. The registry reports the entry point hash. The catalogue's separate inventory checks the bytes of all the Lean files. Read the complete source when checking hypotheses because section parameters can affect a theorem. The P1 and TRI33 distributions omit repository workflow files. TRI33 also omits a `.gitignore` file. P1 has release-specific documentation and packaging. These differences leave the Lean sources intact.

## Reading the evidence

All 36 mechanical reports in this snapshot record acceptance by con-ron and NanoDa. The script reads those results from the public records. Seven entries have one automated review warning each about documenting related formalizations (B1, B2, B3, F1, F2, T2 and T6). T7R carries a local validation note from an earlier stage. Its [published registration](https://palomar-registry.org/entry?id=PALOMAR-2026-12-25-000210&version=1) is separate evidence. Only the listed targets count towards a registration. Sharing a source file with another component does not register that component.

A match checks the files and recorded outcomes. It does not authenticate the publisher of a local checkout, run a kernel, establish mathematical priority or confer peer review. Follow [REPLAY.md](REPLAY.md) to rebuild. A digest mismatch can indicate a different version or a re-encoded report. Check the original bytes before drawing conclusions about the proof.

### Additional public checks

LeanVerified also reports results for the original [B15](https://isitsolved.com/lean/receipts/547bf1523267), [F1](https://isitsolved.com/lean/receipts/1422143267de) and [T20](https://isitsolved.com/lean/receipts/4bf54a0583d2) commits. Those three pages cover six, five and four named roots respectively. These pages are reading links outside the scope of this script. Ports in Lean Pool have separate source revisions and checks.
