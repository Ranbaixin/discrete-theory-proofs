# Length 48 · which of the plane moves introduce a zero column?

The [S7 finite check](https://github.com/Ranbaixin/three-weight-code-involutions/tree/cfb0b359e07552d7af42d467e0f3e36a3bbf41d3)
counts 365 moves preserving the allowed weights among 143,073 ordered moves.
Here we isolate the six of those 365 that introduce a zero column. We count
moves, without identifying equivalent codes. This test concerns four fixed
matrices only.

Use Python 3.10 or later and the original
[cases.json](https://github.com/Ranbaixin/three-weight-code-involutions/blob/cfb0b359e07552d7af42d467e0f3e36a3bbf41d3/cases.json).
The same file is in the [versioned software collection](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/code-reproduction-v1.0.0)
under `components/S7`. Its SHA256 is
`521afe0962cb4ff66b4b992db45d0182b8a3dbc172d46c7c525c27bb46aee821`.

```sh
python3 -IB zero_moves.py /path/to/cases.json > local.json
cmp local.json zero_moves.json
```

A source plane has four occupied labels. Its three smallest labels
a < b < c determine the fourth as a XOR b XOR c. We require the fourth to
exceed c, counting each plane once. None of the input matrices has a zero
column. Of the 63 other parallel planes, only the translate by a contains
zero. We therefore need only one destination per source. Remove one copy of
each source label and add one copy of each destination label. Recompute all
255 nonzero message weights by binary dot products and retain the move if
every weight belongs to {20, 24, 28}. The output lists the labels and the
three frequencies in increasing weight order for each successful move.

| Matrix | Possible moves to zero | Successful moves to zero |
| --- | ---: | ---: |
| P | 684 | 3 |
| I | 459 | 1 |
| II | 564 | 2 |
| III | 564 | 0 |
| Total | 2,271 | 6 |

The [source article](https://aixiv.online/pdf/2612.10197v2) and
[S7 input credits](https://github.com/Ranbaixin/three-weight-code-involutions/blob/cfb0b359e07552d7af42d467e0f3e36a3bbf41d3/README.md#sources-and-credit)
identify the original material and its [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) terms.
The new program reads the public input locally. It reports the individual
moves and counts without redistributing the input file. OpenAI Codex
implemented and tested the program and prepared this note. No independent
human verification is claimed.
