# Dimensions and dual distributions of binary codes

Run the following from this directory with Python 3.10 or newer, using its
standard library. Keep assertions enabled and preserve LF line endings.

```sh
set -eu
python3 -IB check.py > reproduced.txt
cmp check.txt reproduced.txt
```

For each integer `u` from 3 through 7, set `t = 2^u` and `n = t(t−1)`.
The three allowed nonzero weights are `(n−t)/2`, `n/2` and `(n+t)/2`.
The program reconstructs generator columns from field multiplication,
enumerates the full constructions in Gray order and tests dimensions
`2u` through `3u` along the way. Prefixes of dimension `2u` omit the
smallest weight. The last line should report 2,396,672 words, 45 formal
projective distributions and 266,613 dual coefficients.

The formal test goes through `4u−2`. A feasible formal distribution need
not be realizable. In each row of `check.txt`, the displayed frequencies
and fourth dual coefficient are for the **formal** dimension `3u+1`.
The digest covers all dual coefficients for that row's value of `u`.
For example, at length 56 the run constructs codes up to dimension 9,
while the output row describes a formal distribution at dimension 10.

[Separate Lean development, B12](https://github.com/Ranbaixin/three-weight-code-involutions/tree/5b32b9dbdf925235100af43c76c2f71bd57337f9/results/pair-spectrum)
covers the maximum dimension and the projective spectrum with all three
weights present. This finite experiment does not establish the general
MacWilliams feasibility interval. OpenAI Codex developed the companion
program and assisted with its verification and documentation.
