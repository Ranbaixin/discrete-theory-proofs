# Finite certificates for factor equality at periods that are powers of the radix

Mark positions divisible by `k^s`, including position zero. The comparator
reads two starting positions and the factor length in three synchronized
base-`k` tracks, most significant digit first. Allow equal-width leading
zeros and the empty word. Here `k ≥ 2` need not be prime.

Run from this directory with Python 3.10 or newer and assertions enabled.
The standard library suffices. Preserve LF line endings.

```sh
python3 -IB reproduce.py
```

The driver verifies five input digests before regenerating four JSON
files in memory and comparing them with the stored bytes.

- `exact_power.py` produces `certificate.json` and, with `--matrices`,
  `matrices.json`. The 70-vertex graph leads to systems of orders 32,
  27, 25 and 23 as the radix goes from 2 through 5.
- `verify_power.py` reconstructs labels from distances to the first
  marker. See `verified.json` for the edge counts and matrix checks.
- `direct_power.py` enumerates 3,140,576 capped triples over small
  parameters. Its output is `direct_power.json`. For periods above 24 it
  uses representatives of offset patterns for the suffix test.

At radix two and exponent five the comparator has 382 states. The
divisibility generator has six. The [exact Lean comparison](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/e06be6d88465821465c95f816ecce19289cd8513/results/marker-exact)
uses **six times** the comparator count to avoid fractions. The finite
Python checks do not replace the general proof or count arbitrary
periods. OpenAI Codex assisted with the algorithms, certificates, tests
and documentation. Earlier work in the wider project also used DeepSeek
and MiMo.
