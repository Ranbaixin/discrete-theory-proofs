# Method libraries, calculations and references

The two method collections contain six standalone Lean projects and twenty comparison targets. Some reuse earlier results. The two calculation collections each contain four finite workflows. Use the scope and licensing notes for the selected files.

## [Suffix tests, shift bounds and periodic subspaces v1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/shift-methods-v1.0.0)

These four Lean projects separate three counting conventions. They treat legal suffixes for positive canonical inputs, bounds on shifts from a fixed state budget when all inputs are specified, and the extra undefined residual under right-extension closure. A separate linear algebra argument treats periodic subspaces.

[Guide](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/README.md) · [Pinned commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/6b8d11cba52e9a83849bdd54793ea51329e0618d) · [Manifest](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/CONTENTS.json) · [Statements](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/THEOREMS.md)

- [Two Lean supplements on shifts and periodicity](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S1/README.md) · [source 4178ef9eae](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/4178ef9eae0beb69f9e52476352e61e7fea92537)
- [Shift bounds and the undefined residual](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/README.md) · [source 2e0c6a9a97](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7)

## [Column-pair bounds and a five-row classification table v1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/code-methods-v1.0.0)

For eight-dimensional binary codes of length 48 with nonzero weights in {20, 24, 28}, two results bound counts of pairs of positions with specified sums of column functionals. A third statement computes the extrema of a separate integer relaxation. For length 32 a finite argument checks the converse and distinctness for a table of twelve ordered tuples.

[Guide](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/README.md) · [Pinned commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/c505b5f315522b38205e4b6f85925a1fb4f08ee2) · [Manifest](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/CONTENTS.json) · [Statements](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/THEOREMS.md)

- [Pair sums and a puncturing test for binary codes of length 48](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/components/S12/README.md) · [source 65cef70985](https://github.com/Ranbaixin/three-weight-code-involutions/tree/65cef70985da4de3a410b1ee483a101c30137399)
- [Twelve ordered five-row candidates](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/components/S15/README.md) · [source 1413dd346d](https://github.com/Ranbaixin/three-weight-code-involutions/tree/1413dd346d0a31f045bc0fcfebb2364e8a7bd49c)

## [Finite checks for binary codes of lengths 31, 32, 42 and 48 v1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/code-reproduction-v1.0.0)

These programs check explicit codes, finite tables and packed data used by Lean verifiers. They separate calculations on examples from universal statements about codes.

[Guide](https://github.com/Ranbaixin/discrete-theory-proofs/blob/5a14e449a23869d6b8fa8d8a32fd396cc49d3541/README.md) · [Pinned commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/5a14e449a23869d6b8fa8d8a32fd396cc49d3541) · [Manifest](https://github.com/Ranbaixin/discrete-theory-proofs/blob/5a14e449a23869d6b8fa8d8a32fd396cc49d3541/CONTENTS.json) · [Licenses](https://github.com/Ranbaixin/discrete-theory-proofs/blob/5a14e449a23869d6b8fa8d8a32fd396cc49d3541/LICENSES.md)

- [Finite checks for binary codes of lengths 31 and 32](https://github.com/Ranbaixin/discrete-theory-proofs/blob/5a14e449a23869d6b8fa8d8a32fd396cc49d3541/components/S10/README.md) · [source fa92670dc3](https://github.com/Ranbaixin/three-weight-code-involutions/tree/fa92670dc3da26343989ac849e58abba7549b277)
- [Reproducing the packed data for short binary codes](https://github.com/Ranbaixin/discrete-theory-proofs/blob/5a14e449a23869d6b8fa8d8a32fd396cc49d3541/components/S16/README.md) · [source f68a6f3902](https://github.com/Ranbaixin/three-weight-code-involutions/tree/f68a6f39022d97ebd3c6829b0f690bc0deb13301)
- [Length 42 spectra and lifts to length 48](https://github.com/Ranbaixin/discrete-theory-proofs/blob/5a14e449a23869d6b8fa8d8a32fd396cc49d3541/components/S4/README.md) · [source a6faa040ba](https://github.com/Ranbaixin/three-weight-code-involutions/tree/a6faa040bafe3449c2c3379f06f38a6ca2739449)
- [Sign, column and plane checks for the length-48 examples](https://github.com/Ranbaixin/discrete-theory-proofs/blob/5a14e449a23869d6b8fa8d8a32fd396cc49d3541/components/S7/README.md) · [source cfb0b359e0](https://github.com/Ranbaixin/three-weight-code-involutions/tree/cfb0b359e07552d7af42d467e0f3e36a3bbf41d3)

## [Finite experiments and certificate generators for automatic sequences v1.0.0](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/automata-reproduction-v1.0.0)

These programs reconstruct suffix witnesses, compare factors under different input conventions, check finite Tribonacci graphs and generate two fixed sets of Lean certificates.

[Guide](https://github.com/Ranbaixin/discrete-theory-proofs/blob/d993c66d9dcf7de0562f568f0e8ee516819f5a71/README.md) · [Pinned commit](https://github.com/Ranbaixin/discrete-theory-proofs/commit/d993c66d9dcf7de0562f568f0e8ee516819f5a71) · [Manifest](https://github.com/Ranbaixin/discrete-theory-proofs/blob/d993c66d9dcf7de0562f568f0e8ee516819f5a71/CONTENTS.json) · [Licenses](https://github.com/Ranbaixin/discrete-theory-proofs/blob/d993c66d9dcf7de0562f568f0e8ee516819f5a71/LICENSES.md)

- [Rebuild the Tribonacci shift certificates](https://github.com/Ranbaixin/discrete-theory-proofs/blob/d993c66d9dcf7de0562f568f0e8ee516819f5a71/components/S11/README.md) · [source 1c81874731](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/1c81874731edf902a26eaaace619e2756c6a7608)
- [Two finite checks for Fibonacci shifts](https://github.com/Ranbaixin/discrete-theory-proofs/blob/d993c66d9dcf7de0562f568f0e8ee516819f5a71/components/S5/README.md) · [source 4c38100251](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/4c38100251c410d155a53e7af5a67d3931de867f)
- [Finite checks for two factor-equality problems](https://github.com/Ranbaixin/discrete-theory-proofs/blob/d993c66d9dcf7de0562f568f0e8ee516819f5a71/components/S6/README.md) · [source d5ca3c77ae](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/d5ca3c77aea67979d74338c3c1a10bc096ed5651)
- [Finite checks for state counts near Tribonacci place values](https://github.com/Ranbaixin/discrete-theory-proofs/blob/d993c66d9dcf7de0562f568f0e8ee516819f5a71/components/S8/README.md) · [source 57e4f5f6e2](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/57e4f5f6e2f53fd9bc48b934ee2f1d8b4aa8727b)

## B16 at length 42

**Correction to the [construction note](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/README.md?plain=1#L122-L127).** To reproduce the seven examples, project the 48 columns, translate every projected label, then delete the six zero positions. The linear projection alone gives six zeros in just one example, the row with `t = 4`. The [Lean construction](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/Sharp42.lean#L15-L41) already uses the [translated labels](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/PlaneReduction.lean#L70-L82). The proof and the release files are unchanged.

Write `q` for a projected column and `y` for the label occurring six times. Replace each `q` by `q XOR y`. For a binary linear functional `x`, this adds the same bit `x(y)` to all 48 coordinates. The weight stays at `w` or becomes `48 − w`, so the [allowed weights](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/PlaneReduction.lean#L118-L146) are still 20, 24 and 28 for nonzero messages. Deleting the six zeros then leaves the weight unchanged.

The table counts words after deletion. Here `t` is the number of words of weight 28. The first entry of each Lean vector is the low bit, so `![1,1,0,1,1,0]` represents 27. In the last row the functional selecting bit 3 (counting from 0) gives weight 20 before translation and 28 after it. Simply deleting the six occurrences of 27 from the original projection would give weight 14.

| t | Label y | Zeros before translation | Weight 20 | Weight 24 | Weight 28 |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 42 | 21 | 0 |
| 1 | 1 | 0 | 43 | 19 | 1 |
| 2 | 1 | 2 | 44 | 17 | 2 |
| 3 | 1 | 0 | 45 | 15 | 3 |
| 4 | 0 | 6 | 46 | 13 | 4 |
| 5 | 1 | 2 | 47 | 11 | 5 |
| 7 | 27 | 2 | 49 | 7 | 7 |

Download [boolean-and-code-bounds-v1.0.0.zip](https://github.com/Ranbaixin/discrete-theory-proofs/releases/download/boolean-and-code-bounds-v1.0.0/boolean-and-code-bounds-v1.0.0.zip). In the download directory, run the following with Python 3.10 or later. It checks the ZIP digest and counts the weights of all 64 messages using the projected columns in [PlaneSpectrum.lean](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/PlaneSpectrum.lean) and [PlaneSharp.lean](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/PlaneSharp.lean). The single word of weight zero is omitted from the table.

```bash
python3 -IB - <<'PY'
from collections import Counter
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
from zipfile import ZipFile

tag = "boolean-and-code-bounds-v1.0.0"
data = Path(tag + ".zip").read_bytes()
assert sha256(data).hexdigest() == "07bc12d6d1f04e830a6d1dfc5a87850ea05323d330dc07116991a45e5729289f"
with ZipFile(BytesIO(data)) as archive:
    for t in (0, 1, 2, 3, 4, 5, 7):
        file = "PlaneSpectrum" if t < 5 else "PlaneSharp"
        name = {5: "fiveImage", 7: "sevenImage"}.get(t, f"image{t}")
        source = archive.read(f"{tag}/components/B16/{file}.lean").decode()
        block = source.split(f"def {name} :", 1)[1].split("\n\n", 1)[0]
        rows = re.findall(r"!\[([01](?:,[01]){5})\]", block)
        labels = [int(row.replace(",", "")[::-1], 2) for row in rows]
        assert len(labels) == 48
        y, = [q for q, n in Counter(labels).items() if n == 6]
        columns = [q ^ y for q in labels if q != y]
        weights = Counter(sum((x & c).bit_count() % 2 for c in columns)
                          for x in range(64))
        assert len(columns) == 42
        assert weights == Counter({0: 1, 20: 42 + t, 24: 21 - 2*t, 28: t})
        print(t, y, labels.count(0), weights[20], weights[24], weights[28])
PY
```

These seven six-dimensional examples prove attainability. For an arbitrary binary linear code of length 42, dimension six and minimum distance at least 20, the [general proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/Distance42.lean#L156-L172) shows that `t` cannot be six or exceed seven. The `t = 4` example here is distinct from the separate [heavy-word example](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/README.md?plain=1#L8-L11), which also contains a word of weight 32.

## Earlier GitHub editions

These links retain the version and scope of each original release. For the dimension bound without symmetry assumptions consult the full code collection in the [component index](INDEX.md).

- [Coordinate involutions in binary length-48 three-weight codes](https://github.com/Ranbaixin/three-weight-code-involutions/releases/tag/v1.0.0) · [c102e83f87](https://github.com/Ranbaixin/three-weight-code-involutions/commit/c102e83f878b7a089f76de3836aa9b2e804d4544)
- [A sharp dimension bound for binary codes of length 48 with weights 20, 24 and 28 — Preprint v1](https://github.com/Ranbaixin/three-weight-code-involutions/releases/tag/preprint-48-v1) · [d77c51783c](https://github.com/Ranbaixin/three-weight-code-involutions/commit/d77c51783cea07aff075c14ab306bf93992fb470)
- [Exact state counts for 33 Tribonacci shifts](https://github.com/Ranbaixin/tribonacci-shift-complexity/releases/tag/v1.0.0) · [5bd53a7a02](https://github.com/Ranbaixin/tribonacci-shift-complexity/commit/5bd53a7a0236dd1152188a89e456fd9d1bf91b8f)
- [Classical Thue–Morse overlap-free benchmark](https://github.com/Ranbaixin/tribonacci-shift-complexity/releases/tag/thue-morse-benchmark-v1) · [d17b71e2ac](https://github.com/Ranbaixin/tribonacci-shift-complexity/commit/d17b71e2acba45b45dd8ee1368a96da6ef6c3269)
- [Six further Tribonacci shifts and a quadratic factor-equality lower bound](https://github.com/Ranbaixin/tribonacci-shift-complexity/releases/tag/automata-supplement-v1) · [c6775483e5](https://github.com/Ranbaixin/tribonacci-shift-complexity/commit/c6775483e5bb3b098081a65359f508db0311cdec)

The [joint theorem on six Tribonacci place values](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/c6775483e5bb3b098081a65359f508db0311cdec/AdditionalShifts.lean#L13-L17) has a separate [comparison guide](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/6e63c2965c735d4bb2ff1133f06528e97ddd8258/weight-check/README.md). These six shifts differ from the six shifts in T3R.

|Shift|44|81|149|274|504|927|
|---|---:|---:|---:|---:|---:|---:|
|Minimum live states|44|65|90|106|150|200|

## Coordinate motion and rejection counts in earlier source snapshots

These two snapshots sit outside the release ZIPs. Cite the original revision and the declaration you use. The counts in the [release index](INDEX.md) stay unchanged.

### How many coordinates can move while codewords stay fixed?

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/3e260cf97782e51205a4e58e0ae245c63331e6f3) · [Mathematical argument](https://github.com/Ranbaixin/three-weight-code-involutions/blob/3e260cf97782e51205a4e58e0ae245c63331e6f3/MOTION.md) · [MIT notice](https://github.com/Ranbaixin/three-weight-code-involutions/blob/3e260cf97782e51205a4e58e0ae245c63331e6f3/LICENSE)

Let $C$ be a binary linear code of length 48 with nonzero weights in $\{20,24,28\}$. Let $s$ count the coordinates moved by a permutation $p$, and let $m$ count the words $x$ in $C$ with $x\circ p=x$. Swapping equal columns can move coordinates while fixing every word.

- For any $p$, [`fixed_motion_upper`](https://github.com/Ranbaixin/three-weight-code-involutions/blob/3e260cf97782e51205a4e58e0ae245c63331e6f3/Motion.lean#L53-L54) gives $m(s-8)\le 2304$ with integer subtraction.
- If $p$ preserves $C$, [`fixed_motion_lower`](https://github.com/Ranbaixin/three-weight-code-involutions/blob/3e260cf97782e51205a4e58e0ae245c63331e6f3/Motion.lean#L105-L106) gives $40(|C|-m)\le s|C|$.

Both bounds hold without assumptions on the dimension or cycle type. The upper bound uses [`Bias.cubic_minimum`](https://github.com/Ranbaixin/three-weight-code-involutions/blob/3e260cf97782e51205a4e58e0ae245c63331e6f3/Motion.lean#L14-L16). For a sign function $g$ on a finite abelian group $G$ with $g(0)=1$, it gives $4\sum_x g(x)\ge -3|G|$ if every multiplicative first difference satisfies [`IsQuad`](https://github.com/Ranbaixin/three-weight-code-involutions/blob/3e260cf97782e51205a4e58e0ae245c63331e6f3/Correlation.lean#L16-L22).

The original [motion comparison](https://github.com/Ranbaixin/three-weight-code-involutions/blob/3e260cf97782e51205a4e58e0ae245c63331e6f3/motion-comparator.json) targets only [`ThreeWeight.large_motion`](https://github.com/Ranbaixin/three-weight-code-involutions/blob/3e260cf97782e51205a4e58e0ae245c63331e6f3/Motion.lean#L148-L150), a conditional consequence for a code-preserving permutation in dimension nine. [P1](TARGETS.md#componentsp1) rules out that dimension. [Lean Pool PR #1784](https://github.com/LeanPool/lean-pool/pull/1784) instead pairs the three reusable statements with their [answers](https://github.com/Ranbaixin/lean-pool/blob/6324851ca0885193ca6a3ead37046fd7db070a87/LeanPool/BinaryThreeWeight/Submission.lean#L115-L131) under `LeanPool.BinaryThreeWeight`. This [Lean 4.36.0 version](https://github.com/Ranbaixin/lean-pool/blob/6324851ca0885193ca6a3ead37046fd7db070a87/LeanPool/BinaryThreeWeight/Motion.lean) preserves the MIT notice alongside the Apache-2.0 contribution header. Consult the PR for the status of the proposal.

### When does a Tribonacci shift need one more state?

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/cd35e011e9111c0fe92b7388516ea86f775967c8) · [Input convention](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/cd35e011e9111c0fe92b7388516ea86f775967c8/TribonacciSpec.lean#L25-L60) · [Two comparison targets](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/cd35e011e9111c0fe92b7388516ea86f775967c8/comparator.json)

Read binary words most significant digit first. The empty word and leading zeros are allowed. A word containing `111` is invalid. [T3R](TARGETS.md#componentst3r) counts live states of a partial machine. For a shift with live minimum $n$, [`Tribonacci.Exact.complete`](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/cd35e011e9111c0fe92b7388516ea86f775967c8/TotalShift.lean#L29-L83) gives a minimum of $n+1$ states for a complete Moore machine required to return a distinct fourth output on **every** invalid word. One absorbing state suffices. Every correct complete machine needs at least one rejecting state, and removing the rejecting states yields a correct partial machine.

[`Tribonacci.six_total`](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/cd35e011e9111c0fe92b7388516ea86f775967c8/TotalShift.lean#L85-L89) uses the same six shifts as T3R.

|Shift|33|34|43|45|80|82|
|---|---:|---:|---:|---:|---:|---:|
|Live states|37|44|55|55|78|60|
|States including rejection|38|45|56|56|79|61|

For the counting convention see [Zixuan He, Section 2, pp. 4–5](https://worldresearchstate.com/research/papers/WRS-P006010/v/1/paper.pdf). The [original licensing note](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/cd35e011e9111c0fe92b7388516ea86f775967c8/README.md#verification) limits the upstream MIT notice to `TribonacciSpec.lean` and `WindowCertificate.lean`. That snapshot grants no additional licence for `TotalShift.lean`.

The [Lean 4.36.0 adaptation](https://github.com/Ranbaixin/lean-pool/blob/3c6c03d88f4b12e0021cd8e08c8adce9a21579fd/LeanPool/TribonacciWindows/TotalShift.lean#L60-L121) imports the six instance modules directly. Its [two answers](https://github.com/Ranbaixin/lean-pool/blob/3c6c03d88f4b12e0021cd8e08c8adce9a21579fd/LeanPool/TribonacciWindows/Submission.lean#L99-L106), `problem_complete` and `problem_six_total`, use the same rejection convention. The maintainer [offers the adaptation under MIT](https://github.com/Ranbaixin/lean-pool/blob/3c6c03d88f4b12e0021cd8e08c8adce9a21579fd/LeanPool/TribonacciWindows/formalization.yaml#L80-L87) and contributes it to Lean Pool under Apache-2.0. See [PR #1774](https://github.com/LeanPool/lean-pool/pull/1774) for its status.

### Replay the original versions

Use separate clean checkouts with the pinned Lean 4.35.0 toolchain and Lake manifests. These snapshots are outside the scope of `replay.py`. Lake may download dependencies and build artifacts. From each repository root, run its own block.

```bash
set -eu
test "$(git rev-parse HEAD)" = 3e260cf97782e51205a4e58e0ae245c63331e6f3
lake exe cache get
lake build +MotionSolution
for m in CodeSpec Moments Involutions Solution Reduction Quadratic Correlation Motion MotionSolution
do
  lake env leanchecker --verbose "$m"
done
lake env lean --stdin <<'LEAN'
import MotionSolution
#print axioms ThreeWeight.Bias.cubic_minimum
#print axioms ThreeWeight.fixed_motion_upper
#print axioms ThreeWeight.fixed_motion_lower
#print axioms ThreeWeight.large_motion
LEAN
```

```bash
set -eu
test "$(git rev-parse HEAD)" = cd35e011e9111c0fe92b7388516ea86f775967c8
sha256sum --check SHA256SUMS
lake exe cache get
lake build +TotalShift
for m in TribonacciSpec WindowCertificate Instances.Shift33 Instances.Shift34 \
  Instances.Shift43 Instances.Shift45 Instances.Shift80 Instances.Shift82 Solution TotalShift
do
  lake env leanchecker --verbose "$m"
done
lake env lean --stdin <<'LEAN'
import TotalShift
#print axioms Tribonacci.Exact.complete
#print axioms Tribonacci.six_total
LEAN
```

These commands replay the local solution modules against their imports and print the axioms. Expect only `propext`, `Classical.choice` and `Quot.sound`. Statement comparison is a separate check. The original local comparisons used con-ron, NanoDa and the Lean kernel for `large_motion` in the first snapshot and both total-count theorems in the second. The latter check added the external kernels to the published configuration. Challenge files contain intentional holes and stay outside both solution trees.

Codex worked on the proofs, Lean implementations and checks. See the [project credits](CREDITS.md) for human responsibilities and the scope of earlier DeepSeek and MiMo assistance.

## Checking an earlier length-48 calculation

The [joint-row calculation](https://github.com/Ranbaixin/three-weight-code-involutions/tree/effa9d9e136f245e8d2e80811b0d7918bbd67ad6/unrestricted) tests whether a particular sign model can arise from a set of columns. The [argument](https://github.com/Ranbaixin/three-weight-code-involutions/blob/effa9d9e136f245e8d2e80811b0d7918bbd67ad6/JOINT.md) keeps the four remaining Walsh entries together at each frequency. Every completion must satisfy a collection of divisibility conditions modulo 16. The certificate shows how to combine those conditions to obtain a contradiction, sometimes after splitting into cases.

Start at the root of a clean checkout of this revision. Use Bash with Git, `sha256sum` and Python 3.11 or later. The Python checker uses only the standard library. Leave the C++ generator aside when checking the supplied data. It [overwrites the certificate](https://github.com/Ranbaixin/three-weight-code-involutions/blob/effa9d9e136f245e8d2e80811b0d7918bbd67ad6/GRIDS.md#L32-L46).

```bash
set -eu
test "$(git rev-parse HEAD)" = effa9d9e136f245e8d2e80811b0d7918bbd67ad6
cd unrestricted
printf '%s  %s\n' \
  eed116d23fd6cf08569e0cd4a0f43723821d17bdd6f7b3539b82bb722c12e4ad GridCheck.py \
  9f614c7568b0373514fb30d274588312cd35a4d17f34da3a6f3cbab88da1a93d joint.jsonl | sha256sum --check
python3 -IB GridCheck.py
```

Expect `exact prefix comparison 303 verified leaves 342` followed by the data digest. The three lines starting with `rejected` refer to deliberately damaged inputs.

The [Lean reduction](https://github.com/Ranbaixin/three-weight-code-involutions/blob/effa9d9e136f245e8d2e80811b0d7918bbd67ad6/SymRows.lean#L185-L202) assumes `Reduced` for both signs. Enumeration and the link from these certificate leaves to the Lean row domains remain external in this snapshot. Use [P1](TARGETS.md#componentsp1) for the unconditional dimension theorem.

## Related reading

The following references point to specific external preprint versions on aiXiv. Use the bylines and terms on the original publications. These links identify background reading and data sources. A Lean comparison establishes only its stated target.

- [State complexity of Fibonacci shifts and minimal linear representations](https://aixiv.online/pdf/2612.10195v2) · [aiXiv 2612.10195v2, source](https://aixiv.online/src/2612.10195v2)
- [Dimension and column geometry of binary codes of length 48 with weights 20, 24 and 28](https://aixiv.online/pdf/2612.10197v2) · [aiXiv 2612.10197v2, source](https://aixiv.online/src/2612.10197v2)
- [State complexity of factor equality in automatic sequences](https://aixiv.online/pdf/2612.10209v2) · [aiXiv 2612.10209v2, source](https://aixiv.online/src/2612.10209v2)
- [Input order and the state complexity of aligned factor equality](https://aixiv.online/pdf/2612.10244v3) · [aiXiv 2612.10244v3, source](https://aixiv.online/src/2612.10244v3)
- [Weight 28 in binary codes of length 42 and lifts to length 48](https://aixiv.online/pdf/2612.10246v3) · [aiXiv 2612.10246v3, source](https://aixiv.online/src/2612.10246v3)
- [Short alphabets for prescribed periods of coded substitutions and the cost of one-bit comparisons](https://aixiv.online/pdf/2612.10256v3) · [aiXiv 2612.10256v3, source](https://aixiv.online/src/2612.10256v3)
- [State counts near Tribonacci place values – Minimal automata, common recurrences and Hankel determinants](https://aixiv.online/pdf/2612.10257v3) · [aiXiv 2612.10257v3, source](https://aixiv.online/src/2612.10257v3)

[Machine-readable links and hashes](releases.json) · [Core comparison targets](INDEX.md)
