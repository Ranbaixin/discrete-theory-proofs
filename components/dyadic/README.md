# Window checks for dyadic shifts of the d-bonacci word

Use Python 3.10 or newer with its standard library and assertions enabled.
The long run uses substantial memory for the last few cases. Run it on
one core with several GiB of memory available. From this directory run
one of the following.

```sh
python3 -IB Finite/replay.py --count 1
python3 -IB Finite/replay.py --count 71
python3 -IB Finite/replay.py --count 103
python3 -IB Finite/replay.py
```

Each run recomputes its selected prefix of `Finite/checked.json`. The
default covers all 109 records. The three longer runs overlap.

| Parameter pairs | Windows | Quotient states |
| ---: | ---: | ---: |
| 71 | 69,821 | 13,644 |
| 103 | 580,816 | 66,129 |
| 109 | 906,902 | 98,549 |

For order `d ≥ 2` the shift is `2^k` with `0 ≤ k < d`. Input digits are
read most significant first. The rightmost weight is 1. A run of `d`
ones is illegal. For the full convention, the empty word and leading
zeros are legal, and rejection adds no live state. The program builds
reachable windows from ranks in the language, checks the signatures
against partition refinement, and tests access lengths and common phase
probes. At `(d,k)=(2,0)` the maximum shortest access length is 2 from
the initial window and 3 for positive canonical words.

The [separate Lean comparison, T21](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/2fccc19a4596fc4ec72d0cefc23daa53bcc01ca3/results/shift-checkpoints)
gives exact minima for shifts 1 and 2 and a place-value bound. Neither
this replay nor T21 establishes the general binomial formula for all
dyadic shifts. OpenAI Codex implemented the finite checks, replay
driver and documentation.
