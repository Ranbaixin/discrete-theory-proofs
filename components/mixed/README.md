# Periodic markers and factor equality

Given a positive period p, let h(i) equal 1 if p divides i and 0 otherwise,
including h(0) = 1. A word over triples of base-k digits represents starts
a and b and a length n. Read most significant digits first, allowing leading
zeros. The empty word denotes three zeros. Accept exactly when the factors
of length n starting at a and b agree. The count is the number of states
of a minimal deterministic recognizer of this language.

## Run

Use CPython 3.14.10 on Linux for byte comparisons. Keep assertions enabled.
The code uses the standard library and works offline. From this directory
run the following commands in a POSIX shell with GNU coreutils.

```sh
set -eu
sha256sum -c SHA256SUMS
python3 -IBS mixed_exact.py 2 3 2
python3 -IBS controls.py
out=$(mktemp -d)
python3 -IBS verify.py > "$out/certificate.json"
cmp certificate.json "$out/certificate.json"
for script in cross full probes sharp
do
    python3 -IBS "$script.py" > "$out/$script.json"
    cmp "$script.json" "$out/$script.json"
done
printf 'Results in %s\n' "$out"
```

The evaluator takes integers k, m, s for p = m k^s. It requires k and m
at least 2, gcd(k, m) = 1 and s nonnegative. The example returns 102.
For k = 2 and m = 3 the counts at exponents 1 through 4 are 32, 102, 282,
625. The first uses the small-scale procedure. At exponents 2 and 3 the
evaluator adds 4 and 2 after dividing the polynomial numerator by six.
The helper `polynomial` alone returns numerator coefficients.

## What the checks cover

* `verify.py` constructs finite subset graphs for bases 2 through 9. It
  computes transitions, fifth differences, and coefficient and exception
  checks. At base two the graph has 41 vertices and 264 edges. The other
  seven graphs have 38 vertices and 256 edges each.
* `cross.py` compares the evaluator with direct minimization on 72 examples
  (613,468 states before minimization). It also checks higher-scale tables
  and compares an enumeration of ordinary records with a slower one.
* `full.py` minimizes automata on 95 examples (655,610 states), including
  pure powers with m = 1. It also checks single-track generator sizes.
  The two grids share 45 triples, so together they cover 122 distinct
  parameter triples. No assertion about all parameters follows from the grids.
* `probes.py` and `sharp.py` test selected prefix and suffix constructions
  with fixed seeds. The latter tests both orientations on 23,068 examples.
  Some probes use the known parameters to choose offsets.
* `controls.py` checks consistency between grids, rejection of five invalid
  inputs, and direct minimal counts 14 and 28 at base 6 with periods 12
  and 18. Both periods lie outside the specified input domain of the
  evaluator for s = 1.

The finite graph calculation relies on mathematical arguments for
classification, reachability and reduction to the finite parameter range.
This software does not verify those arguments or supply an end-to-end Lean
proof. It makes no claim for arbitrary automatic sequences.

## Credits and license

OpenAI Codex assisted with derivations, programming, checks and technical
writing. The wider project also used DeepSeek and MiMo in earlier work.
This software carries no claim of personal verification or peer review.
See [LICENSE](LICENSE) for the MIT terms.
