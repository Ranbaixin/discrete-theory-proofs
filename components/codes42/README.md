# Certificate replay for binary codes of lengths 42 and 48

This update to the [S4 checker](https://github.com/Ranbaixin/three-weight-code-involutions/tree/a6faa040bafe3449c2c3379f06f38a6ca2739449) accepts the same six certificate blocks after changes to pagination or surrounding prose. A separate option compares two witnesses with matrices in a companion source.

## Reproduce

Use Python 3.10 or later with the standard library. Save the [length-42 TeX source](https://aixiv.online/src/2612.10246v3) locally as lengths.tex. For the optional overlap check, also save the [length-48 TeX source](https://aixiv.online/src/2612.10197v2) as companion.tex. The programs run offline, read the files as text and never run TeX.

~~~sh
python3 -IB verify.py lengths.tex
python3 -IB verify.py lengths.tex --compare-48 companion.tex
python3 -IB controls.py lengths.tex --compare-48 companion.tex
~~~

For exact byte identity compare the input hashes in the JSON with the following public source fingerprints. The first can also be enforced by passing it to **--sha256**.

| Input | SHA256 |
|---|---|
| lengths.tex | ed6061f2b6ad68c291e8e833c952fddf338825c6de60c86653b1aa77134729de |
| companion.tex | 9d38bf95e394a64713a68eef93384509d2782156e547cd9ed71dea97518cbdd0 |

The input format is deliberately narrow. Keep the five literal table headers, rule delimiters, one verbatim block and one printed row per nonblank line. The checker strips outer whitespace and collapses internal runs of whitespace on each line. It pins the six resulting lists of rows before arithmetic. It also checks the recomputed numeric fields against the [original report](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a6faa040bafe3449c2c3379f06f38a6ca2739449/report.json), excluding its input hash. Both fingerprints use compact JSON, sorted object keys, ASCII and no terminal newline.

- Certificate SHA256 is 0935c1bd7da3744500d6d26c102e7a7da738246c42824c2d39f719f6f4fbdda2.
- Numeric SHA256 is 1ba801dcbb5a883dc5826c85d8b737d2e6f107c1e39274c29ec8e1b14c7ef0f7.

## Scope

The checks cover eight heavy-word matrices, 30 retained prefixes with positive frequency of weight 28, two equality examples, 15 lifts with 210 full-support translations each, their projected invariants and the six ranks of the mass calculation. The count of 3,150 is a lower bound. With the companion source present, the 48 ordered column labels of matrices II and III agree exactly with lifts 14 and 12, respectively. These examples should be counted only once.

The control program inserts 100 lines, uses CRLF and checks that the numeric output stays fixed. It tests corruption both before and after fingerprint verification. Exit status zero means the requested checks succeeded. The tests concern finite data only. They make no claim about prose, TeX macro expansion, displayed PDF content, human authorship or formal certification of entire papers.

## Source and licensing

The arithmetic derives from the MIT-licensed S4 verifier at the commit linked above. The [MIT notice](LICENSE) applies to this software and its documentation. The cited articles and third-party data are separate, with their own terms. OpenAI Codex prepared this update and its tests. The earlier project also used DeepSeek Flash and MiMo during exploration. No independent human verification is claimed.
