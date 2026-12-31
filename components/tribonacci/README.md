# Locating the finite Tribonacci tables across TeX editions

The [S8 verifier](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/57e4f5f6e2f53fd9bc48b934ee2f1d8b4aa8727b)
checks a fixed version of the calculations near Tribonacci place values. A change to
pagination or the introduction can move its input rows. This companion finds
the same ten blocks in another local TeX source and reports their new locations.

## Local comparison

Use Python 3.10 or later. Obtain the
[published v3 TeX source](https://aixiv.online/src/2612.10257v3) as `v3.tex`.
The original is 62,059 bytes with SHA-256
`d328facd597b54b810f1355b72fbb33d85945ed67f55eef54c03c73677e13f8e`.
No article or tables are distributed here.

```sh
python3 -IB tribonacci_tables.py --self-test v3.tex
python3 -IB tribonacci_tables.py v3.tex
python3 -IB tribonacci_tables.py edition.tex
```

For the last command supply a second TeX file to compare. The program reads
at most 2 MiB of local source plus one byte for overflow detection. It does
not run TeX, fetch data or load other source files. The reference file gives
`exact_reference_file: true`. A changed edition can pass the table checks
while this field is false. The self-test requires the exact v3 file. It tests
relocation with CRLF, one digit change on every selected line, removal and
duplication of each block, and two order changes.

| Key | v3 lines, inclusive | Data used by S8 |
|---|---:|---|
| middle | 490–495 | Six graph sizes and failure counts |
| residues | 712–713 | Two rows modulo three |
| curvature | 734 | Eleven initial values |
| axis | 741–742 | Integer vector |
| discs | 833–838 | Root centres and intervals |
| presentation | 1131–1160 | Thirty labelled rows |
| polynomial | 1177 | Powers and signed coefficients |
| edges | 1193 | Six labelled edge counts |
| support | 1198 | Numbers of nonzero entries at step 53 |
| minors | 1223–1228 | Leading minors at index 21 |

Each of the 56 selected lines must occur once, in the same order, with
the lines in each block contiguous. The script normalizes CRLF to LF
and compares SHA-256 values over exact line bytes. A layout change
inside a block, even harmless reindentation, requires manual comparison.
Other lines are outside the test. Matching text does not establish that
TeX renders it, or that the surrounding statements use the same conventions.

## Recomputing the numerical checks

The independent computation still uses the exact v3 source. Take the
`components/S8` directory from the
[automata reproduction release](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/automata-reproduction-v1.0.0)
and run the following commands there, substituting the path of the original file.

```sh
python3 -IB verify.py /path/to/v3.tex > replay.json
cmp replay.json summary.json
python3 -IB controls.py /path/to/v3.tex
```

The SHA-256 of the expected output is
`aafda38a1b009c49f9f0f4325904c39c1de64695aebf60109c78af7ecf616feb`.
The locator leaves S8 and its source check unchanged. S8 provides finite
checks of the graphs and arithmetic. The general recurrence and the
asymptotic statements require the mathematical arguments in the article.

## Credit and licence

OpenAI Codex wrote the comparison program, tests and documentation.
The MIT licence applies to this software. The article and its source retain
their original terms.
