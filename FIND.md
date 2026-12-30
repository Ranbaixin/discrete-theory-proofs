# Find a proof by name

Use Python 3.11 or later in a trusted checkout of this index. [locate.py](locate.py)
reads local files. It needs no Lean installation, package downloads or network access.

```bash
python3 -IB locate.py minimal_dimension
python3 -IB locate.py --exact FibShift.ZeroExtension.minimal_dimension
```

The first search finds two minimum dimensions for matrix representations
over the nonnegative integers. Both compute the Fibonacci shift state counts
on legal shift words. [F2](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F2/ZeroDigits.lean#L16-L21)
also requires score zero on every illegal word and gives dimension 9.
[F3](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F3/LegalDigits.lean#L16-L20)
imposes no condition on illegal words and gives dimension 6. The second
search selects F2.

## Choose the right version

One match shows the [software citation key](CITING.md), original and release
commits, comparison configuration, both source locations, ZIP download and
SHA256. Use **Proof entry** to read a proof or its wrapper. **Specification**
may contain a placeholder. The original line links and the released copies
are tied to separate commits. Keep the commit and line number together.

```bash
python3 -IB locate.py --component B26
python3 -IB locate.py --exact problem_lower
python3 -IB locate.py --project DBonacciShifts --exact problem_lower
```

- Only the collision example in B26 has a direct Lean Pool pair in this
  edition. The selected file for all three targets is `palomar.json`.
- `problem_lower` occurs in both DBonacciShifts and SwitchActions.
  The last command selects the bound in `Multinacci.lower`.
- In B25, [the Lean Pool port](https://github.com/LeanPool/lean-pool/pull/1719)
  uses an earlier development. The two links added to the index after the
  software release do not change the original ZIP. See the
  [source comparison](TARGETS.md#reading-the-lean-pool-column).

## Inspect a release without extracting it

Download the ZIP attached to [Fibonacci shifts](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/fibonacci-shifts-v1.0.0)
to the current directory. Compare the digest against a trusted copy of
[DOWNLOADS.sha256](DOWNLOADS.sha256). Then run

```bash
python3 -IB locate.py --exact FibShift.exact_msd --zip fibonacci-shifts-v1.0.0.zip
```

Expect the hypothesis `2 ≤ s` at line 44 of `Challenge.lean` and line 16 of
`Solution.lean`. The default is six lines starting at each anchor. Use
`--lines 20` for more context. A fixed window may include the next declaration
or end before the proof does.

The reader checks the ZIP digest before reading any members. It checks that
the comparison selects the declaration and that each anchor starts a theorem
whose written name is a suffix of the full Lean name. It does not resolve
namespaces, execute code in the ZIP or run a proof checker.
For a kernel check use the [replay instructions](REPLAY.md).

## Use the data

[locations.tsv](locations.tsv) has one row for each of 332 comparison targets.
The 312 main entries and 20 method entries may include related claims. The
calculation packages have [separate instructions](GUIDE.md).

- Without `--exact`, a name query matches substrings ignoring case. It searches
  the released declaration name, the upstream comparison name and the name
  used to prove that comparison. With `--exact`, a name must match in full,
  including case. Filters for component, collection and project always use
  exact names. All filters apply together. Omit a filter to search across
  all its values. An empty or whitespace-only filter is an error.
- With several matches, the reader lists all candidates. With `--zip`,
  exactly one match is required. Without filters, use `--json` to obtain
  all records as an array. Exit status 0 means matches, 1 means no match and
  2 indicates an invalid request or a failed file check. A ZIP query with
  zero or multiple matches exits with status 2.
- In JSON, `commit` identifies the released copy and `source_commit` the
  original development. The key `component_registry` refers to the component's
  Palomar entry, where available. A registration is distinct from peer review.
- A non-null `pool` describes one [recorded merge](lean-pool.tsv).
  The name in `proof_reference` comes from the upstream answer. It can differ
  from the released declaration. Where present, `port_source` identifies an
  earlier source. A null field reports the limits of this index. The reader
  does not check live services or establish equivalence across libraries.

The script checks pinned copies of [locations.tsv](locations.tsv),
[lean-pool.tsv](lean-pool.tsv), [index.json](index.json),
[releases.json](releases.json) and [software.csl.json](software.csl.json)
next to it. Use unmodified files from one edition. The pins detect different
bytes, including newline conversions. The script itself must come from a
trusted source. Use a trusted directory as well. The reader follows the
path to the script and its parent directories. It rejects a symbolic link
as an index file or as the supplied ZIP.

For attribution see [CREDITS.md](CREDITS.md). The software citation covers
curation and maintenance. Cite the underlying mathematical sources separately.
