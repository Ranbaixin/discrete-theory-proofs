# Read a Lean statement beside its proof

Build one HTML file from a selection of **original content ZIPs**.
Use Python 3.11 or later and a trusted copy of this index. The reader
works without Lean, a web server or a network connection.

## First page

Follow [Checking a download](CHECKS.md) to verify and unpack the
index. Keep the index files together. For this example, download
[fibonacci-shifts-v1.0.0.zip](https://github.com/Ranbaixin/discrete-theory-proofs/releases/download/fibonacci-shifts-v1.0.0/fibonacci-shifts-v1.0.0.zip).
Leave that file compressed. Set `archives` to the directory containing
it. Run these commands in the index directory.

```sh
set -eu
archives=/path/to/content
python3 -IB browse.py --archives "$archives" --only Z03 --output fibonacci.html
```

The expected counts are 6 projects, 23 comparison targets and 123 Lean
file paths. Open `fibonacci.html` in a modern browser with JavaScript
enabled. The file includes all the Lean sources for this selection.

## Read an example

* Start with `FibShift.exact_msd` in F1. Look at `hs : 2 ≤ s` on
  the two highlighted lines. The statement can use `sorry` in place
  of a proof. The solution uses `conjecture_6_4`.
* Type `small_msd` in **Find a target**. `FibShift.small_msd` gives
  the minima 2 and 3 for shifts 0 and 1 respectively. Replace the query
  with `F1 regular` to find `FibShift.fibonacci_regular`. Use **Reset
  filters** to clear the collection and target filters.
* The file menu in each panel opens a source from the selected project.
  Imports can lead to supporting lemmas in other files. The line button
  returns to the selected declaration and clears the text search.
  On narrow screens use **Statement** and **Proof** to move between panels.
* **Find text in both files** searches the two files currently displayed.
  Enter and Shift+Enter step through matching lines. Both searches
  ignore case. Use the [command-line lookup](FIND.md) for terminal work.

## Select more collections

Run `python3 -IB check.py` to see the download list with collection
IDs. For example, with the Z01 and Z03 ZIPs in the same directory, run

```sh
python3 -IB browse.py --archives "$archives" --only Z01 Z03 --output two.html
```

Omit `--only` to load all eleven Lean collections, Z01 through Z09,
M01 and M02. This needs 11 ZIPs and covers 60 projects, 332 comparison
targets and 2,198 Lean file paths. Identical files share storage within
the page. Projects can use different sources with the same filename.
The two [calculation supplements](GUIDE.md) are separate downloads.

The generator checks each selected ZIP against the index, resolves
both source locations for every selected target and writes a new file.
It refuses to overwrite an existing path. Only use the output after a
zero exit status.

## Cite and verify

**Sources & citation** gives the collection tag, key in
[software.bib](software.bib), original source revision, ZIP digest,
credits and links. Opening an external link connects to that site.
Follow the [citation guide](CITING.md) and keep the original ZIP with
its notices, component references and AI disclosures. Use the collection
citation at the root of its ZIP. Nested citation and archive metadata
describe earlier source snapshots and may have old labels. A Palomar record
can cover a subset of the targets in a component. The Lean Pool links
refer to particular merged versions whose statements can differ.

The HTML is a reading aid. It contains source text and locations,
with simple keyword coloring. For proof verification use the original
ZIP and the [kernel replay guide](REPLAY.md). For some components you
can also [test an intentionally changed signature](CONTROLS.md).
