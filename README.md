# Finite checks for word shifts, periodic comparisons and binary codes

[Edition 1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/finite-replays-v1.0.0) · [Roles and AI use](CREDITS.md) · [Citation](CITATION.cff) · [MIT](LICENSE)

For a first example, compare the input `11` in the two Fibonacci representations. It is an illegal shift. One representation gives 5 and the other gives 0. They agree on every valid shift tested here. Run `python3 -IB components/fibonacci/fibonacci.py --self-test` to see the counts, minors and corruption tests.

## Reproduce the checks

Use an unmodified extraction of the named ZIP. Verify the ZIP against the separate SHA256SUMS asset first. The extracted folder has its own manifest for the individual files. Save any local output and external data outside this folder.

Use CPython 3.14 on Linux for byte comparisons. Keep assertions enabled. The drivers use the standard library, run one program at a time and need no network. For the longer runs allow several minutes and several GiB of free RAM.

~~~sh
python3 -IB check.py
python3 -IB check.py --quick
python3 -IB check.py --full
~~~

The first command verifies the inventory. The second adds the Fibonacci sample, mixed-period controls and one dyadic case. The third runs all five self-contained components. Each OK line gives a program name and the SHA256 of its output with LF endings. To read the numerical results, use the individual commands in each guide.

| Guide | What is recomputed | Scope |
|---|---|---|
| [Fibonacci](components/fibonacci/README.md) | 8,191 words and two invertible sample blocks | 377 shifts, with distinct rules for illegal digits |
| [Dyadic shifts](components/dyadic/README.md) | 906,902 windows and 98,549 quotient states | 109 parameter pairs in total |
| [Pure powers](components/power/README.md) | Four outputs including a 70-vertex graph | Periods that are powers of the radix |
| [Mixed periods](components/mixed/README.md) | Graph certificates and two overlapping grids | The evaluator requires a coprime multiplier of at least two |
| [Binary spectra](components/spectrum/README.md) | Constructions and dual distributions | 2,396,672 words. Formal feasibility alone does not give a code |

## Three additional checks with public inputs

Place these four files in a separate directory. Follow each guide for public sources, fingerprints and licensing. Only the checks with the corresponding switches run.

| Guide | Filenames | What to look for |
|---|---|---|
| [Plane moves at length 48](components/planes48/README.md) | `cases.json` | Six moves introducing a zero column in four fixed matrices |
| [Codes at length 42](components/codes42/README.md) | `lengths.tex`, `companion.tex` | Six certificate blocks independent of line numbers. Lifts 14 and 12 reappear as matrices II and III |
| [Tribonacci tables](components/tribonacci/README.md) | `v3.tex` | Ten blocks of 56 lines in total. See S8 for arithmetic replay |

~~~sh
python3 -IB check.py --inputs ../inputs
~~~

Combine `--full` and `--inputs ../inputs` to run all eight components. No TeX is executed. The scripts do not validate the surrounding prose, entire manuscripts or all parameter values. The [separate Lean collections](https://github.com/Ranbaixin/discrete-theory-proofs/blob/50676b7c40a27fd2ef90fee71d4bc71528da29de/INDEX.md) have their own theorem statements, hypotheses and proof checks. No Lean files change in this edition.
