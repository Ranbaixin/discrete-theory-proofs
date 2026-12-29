# Compared declarations

Each block reproduces a signature from the independent challenge. Read the linked challenge for its definitions, imports, namespaces, local notation, variables and instances. The declarations are excerpts. Build the solution module to check the proofs.

Overlapping results, auxiliary declarations and specializations can occur in multiple targets. Counts here describe comparisons only.

### TRI33 · Tribonacci shifts 0 through 32

Exact live-state minima for the first 33 shifts in the padded partial model.

[Mathematical argument](components/TRI33/README.md) · [Challenge](components/TRI33/Challenge.lean) · [Proof entry](components/TRI33/Solution.lean) · [Comparison targets](components/TRI33/comparator.json)

**`Tribonacci.numeral_weights`** · [Original line 66](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/5bd53a7a0236dd1152188a89e456fd9d1bf91b8f/Challenge.lean#L66) · [Lean Pool #1634](https://github.com/LeanPool/lean-pool/blob/133995f95f0997e8541e84d23fe17d6f5014495f/LeanPool/TribonacciWindows/Submission.lean#L29)

```lean
public theorem numeral_weights : weight 0 = 1 ∧ weight 1 = 2 ∧ weight 2 = 4 ∧
    ∀ k, weight (k+3) = weight (k+2) + weight (k+1) + weight k
```

**`Tribonacci.exact_first_33`** · [Original line 71](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/5bd53a7a0236dd1152188a89e456fd9d1bf91b8f/Challenge.lean#L71) · [Lean Pool #1634](https://github.com/LeanPool/lean-pool/blob/133995f95f0997e8541e84d23fe17d6f5014495f/LeanPool/TribonacciWindows/Submission.lean#L34)

```lean
public theorem exact_first_33 (c : Fin 33) : Exact c.val (counts.getD c.val 0)
```

**`Tribonacci.strict_drop`** · [Original line 75](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/5bd53a7a0236dd1152188a89e456fd9d1bf91b8f/Challenge.lean#L75) · [Lean Pool #1634](https://github.com/LeanPool/lean-pool/blob/133995f95f0997e8541e84d23fe17d6f5014495f/LeanPool/TribonacciWindows/Submission.lean#L38)

```lean
public theorem strict_drop {m n : Nat} (hm : Exact 13 m) (hn : Exact 14 n) : n < m
```

### T3R · Six exact live-state counts for shifted Tribonacci words

Tribonacci shifts 33, 34, 43, 45, 80 and 82 have minimum live-state counts 37, 44, 55, 55, 78 and 60 respectively. The forbidden run is 111. Numerals are binary, most significant digit first. The empty word and leading zeros are allowed. Inputs with a forbidden run of ones have undefined output. Counts exclude any rejecting sink.

[Mathematical argument](components/T3R/README.md) · [Challenge](components/T3R/Challenge.lean) · [Proof entry](components/T3R/Solution.lean) · [Comparison targets](components/T3R/comparator.json)

**`Tribonacci.Shift33.exact_count`** · [Original line 60](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/5282d57149639e2db2e5039d5873de0f95c7e12f/results/six-shifts/Challenge.lean#L60) · [Lean Pool #1634](https://github.com/LeanPool/lean-pool/blob/133995f95f0997e8541e84d23fe17d6f5014495f/LeanPool/TribonacciWindows/Submission.lean#L42)

```lean
theorem Shift33.exact_count : Exact 33 37
```

**`Tribonacci.Shift34.exact_count`** · [Original line 61](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/5282d57149639e2db2e5039d5873de0f95c7e12f/results/six-shifts/Challenge.lean#L61) · [Lean Pool #1634](https://github.com/LeanPool/lean-pool/blob/133995f95f0997e8541e84d23fe17d6f5014495f/LeanPool/TribonacciWindows/Submission.lean#L46)

```lean
theorem Shift34.exact_count : Exact 34 44
```

**`Tribonacci.Shift43.exact_count`** · [Original line 62](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/5282d57149639e2db2e5039d5873de0f95c7e12f/results/six-shifts/Challenge.lean#L62) · [Lean Pool #1634](https://github.com/LeanPool/lean-pool/blob/133995f95f0997e8541e84d23fe17d6f5014495f/LeanPool/TribonacciWindows/Submission.lean#L50)

```lean
theorem Shift43.exact_count : Exact 43 55
```

**`Tribonacci.Shift45.exact_count`** · [Original line 63](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/5282d57149639e2db2e5039d5873de0f95c7e12f/results/six-shifts/Challenge.lean#L63) · [Lean Pool #1634](https://github.com/LeanPool/lean-pool/blob/133995f95f0997e8541e84d23fe17d6f5014495f/LeanPool/TribonacciWindows/Submission.lean#L54)

```lean
theorem Shift45.exact_count : Exact 45 55
```

**`Tribonacci.Shift80.exact_count`** · [Original line 64](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/5282d57149639e2db2e5039d5873de0f95c7e12f/results/six-shifts/Challenge.lean#L64) · [Lean Pool #1634](https://github.com/LeanPool/lean-pool/blob/133995f95f0997e8541e84d23fe17d6f5014495f/LeanPool/TribonacciWindows/Submission.lean#L58)

```lean
theorem Shift80.exact_count : Exact 80 78
```

**`Tribonacci.Shift82.exact_count`** · [Original line 65](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/5282d57149639e2db2e5039d5873de0f95c7e12f/results/six-shifts/Challenge.lean#L65) · [Lean Pool #1634](https://github.com/LeanPool/lean-pool/blob/133995f95f0997e8541e84d23fe17d6f5014495f/LeanPool/TribonacciWindows/Submission.lean#L62)

```lean
theorem Shift82.exact_count : Exact 82 60
```

### T2 · State lower bounds for positive shifts of d-bonacci words

For d ≥ 2 and cut(k) equal to the sum of the first k positional weights, shift s > cut(k) of the d-bonacci word requires at least d+(d-1)(k+1) states. This also holds when 2^k ≤ s. At d=2 the latter gives k+3. The forbidden run consists of d ones. Numerals are binary, most significant digit first. The empty word and leading zeros are allowed. Inputs with a forbidden run of ones have undefined output. Counts exclude any rejecting sink.

[Mathematical argument](components/T2/README.md) · [Challenge](components/T2/MultiChallenge.lean) · [Proof entry](components/T2/MultiSolution.lean) · [Comparison targets](components/T2/comparator.json)

**`Multinacci.logarithmic`** · [Original line 52](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/1d1e342657ac8c63e853f5c5dca45243c05b5412/results/multinacci/MultiChallenge.lean#L52) · [Lean Pool #1524](https://github.com/LeanPool/lean-pool/blob/17d82ae01acdc3e26d3b68a0b8a9ced3dce360c8/LeanPool/DBonacciShifts/Submission.lean#L23) · [Lean Pool #1564](https://github.com/LeanPool/lean-pool/blob/067d2ce11f87e087cf9754e581bc92ba8c1f446f/LeanPool/DBonacciShifts/Submission.lean#L24) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L27)

```lean
theorem logarithmic (d s k : ℕ) (hd : 2 ≤ d) (h : 2^k ≤ s) (n : ℕ) (m : Machine n)
    (ok : ∀ w, observe m w = shiftedBy d s w) : d+(d-1)*(k+1) ≤ n
```

**`Multinacci.lower`** · [Original line 55](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/1d1e342657ac8c63e853f5c5dca45243c05b5412/results/multinacci/MultiChallenge.lean#L55) · [Lean Pool #1524](https://github.com/LeanPool/lean-pool/blob/17d82ae01acdc3e26d3b68a0b8a9ced3dce360c8/LeanPool/DBonacciShifts/Submission.lean#L29) · [Lean Pool #1564](https://github.com/LeanPool/lean-pool/blob/067d2ce11f87e087cf9754e581bc92ba8c1f446f/LeanPool/DBonacciShifts/Submission.lean#L30) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L33)

```lean
theorem lower (d s k : ℕ) (hd : 2 ≤ d) (h : cut d k < s) (n : ℕ) (m : Machine n)
    (ok : ∀ w, observe m w = shiftedBy d s w) : d+(d-1)*(k+1) ≤ n
```

**`Multinacci.fibonacci`** · [Original line 58](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/1d1e342657ac8c63e853f5c5dca45243c05b5412/results/multinacci/MultiChallenge.lean#L58) · [Lean Pool #1524](https://github.com/LeanPool/lean-pool/blob/17d82ae01acdc3e26d3b68a0b8a9ced3dce360c8/LeanPool/DBonacciShifts/Submission.lean#L35) · [Lean Pool #1564](https://github.com/LeanPool/lean-pool/blob/067d2ce11f87e087cf9754e581bc92ba8c1f446f/LeanPool/DBonacciShifts/Submission.lean#L36) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L39)

```lean
theorem fibonacci (s k : ℕ) (h : 2^k ≤ s) (n : ℕ) (m : Machine n)
    (ok : ∀ w, observe m w = shiftedBy 2 s w) : k+3 ≤ n
```

### T4 · A Tribonacci state lower bound using only canonical inputs

Let T_m be the length of the m-th iterate of the Tribonacci substitution on 0. For m ≥ 3, shift T_m - 1 needs at least 2m states even when outputs are constrained only on canonical inputs. Zero is the empty word. Positive numerals start with 1 and avoid 111 throughout. Other inputs are unrestricted.

[Mathematical argument](components/T4/README.md) · [Challenge](components/T4/Challenge.lean) · [Proof entry](components/T4/Canonical.lean) · [Comparison targets](components/T4/comparator.json)

**`Tribonacci.Canonical.lower`** · [Original line 58](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/135682b6be15213a688de9c9942d98e2bc820b4e/results/canonical/Challenge.lean#L58)

```lean
theorem lower (m : Nat) (_ : 3 ≤ m) (n : Nat) (M : Machine n)
    (_ : CanonicalOK M (weight m - 1)) : 2*m ≤ n
```

### T5R · The last distinguishing suffix length for equal phases of shifted d-bonacci words

For shift s > 0 and d ≥ 2, let j be the unique index with cut(j) < s ≤ cut(j+1), where cut sums the initial positional weights. Legal prefixes with the same trailing count of ones agree on every suffix longer than j. Some pair differs on a suffix of length j with both extensions legal. This measures a distinguishing length within one phase, without claiming a minimum machine size.

[Mathematical argument](components/T5R/README.md) · [Challenge](components/T5R/CutoffChallenge.lean) · [Proof entry](components/T5R/CutoffSolution.lean) · [Comparison targets](components/T5R/comparator.json)

**`Multinacci.Late.cutoff`** · [Original line 55](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/a2ecd828cee1056b0a303c5a78b7cdd9d0d0f26b/results/late/CutoffChallenge.lean#L55) · [Lean Pool #1564](https://github.com/LeanPool/lean-pool/blob/067d2ce11f87e087cf9754e581bc92ba8c1f446f/LeanPool/DBonacciShifts/Submission.lean#L105) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L108)

```lean
theorem cutoff (d s j : ℕ) (hd : 2 ≤ d) (lo : cut d j < s) (hi : s ≤ cut d (j+1)) :
    (∀ p q u : List Bool, legal d 0 p = true → legal d 0 q = true →
      phase 0 p = phase 0 q → j < u.length →
      shiftedBy d s (p++u) = shiftedBy d s (q++u)) ∧
    (∃ p q u : List Bool, legal d 0 p = true ∧ legal d 0 q = true ∧
      phase 0 p = phase 0 q ∧ u.length = j ∧
      shiftedBy d s (p++u) ≠ shiftedBy d s (q++u))
```

**`Multinacci.Late.precise`** · [Original line 63](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/a2ecd828cee1056b0a303c5a78b7cdd9d0d0f26b/results/late/CutoffChallenge.lean#L63) · [Lean Pool #1564](https://github.com/LeanPool/lean-pool/blob/067d2ce11f87e087cf9754e581bc92ba8c1f446f/LeanPool/DBonacciShifts/Submission.lean#L115) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L118)

```lean
theorem precise (d s : ℕ) (hd : 2 ≤ d) (hs : 0 < s) :
    ∃! j : ℕ, cut d j < s ∧ s ≤ cut d (j+1) ∧
      (∀ p q u : List Bool, legal d 0 p = true → legal d 0 q = true →
        phase 0 p = phase 0 q → j < u.length →
        shiftedBy d s (p++u) = shiftedBy d s (q++u)) ∧
      (∃ p q u : List Bool, legal d 0 p = true ∧ legal d 0 q = true ∧
        phase 0 p = phase 0 q ∧ u.length = j ∧
        legal d 0 (p++u) = true ∧ legal d 0 (q++u) = true ∧
        shiftedBy d s (p++u) ≠ shiftedBy d s (q++u))
```

### T6 · Positive canonical inputs preserve the state complexity of shifted d-bonacci words

For every integer d ≥ 2 and shift s ≥ 0, consider partial output machines reading binary digits most significant first. Correctness only on words beginning with 1 and avoiding d consecutive ones has the same feasible state counts as correctness on all legal words, including padding and the empty word, with rejection of all illegal words. One may change the initial state and delete some transitions on 1 while preserving the state set, outputs and all transitions on 0. If L(k) sums the first k digit weights, n ≥ d + (d−1)k for s ≥ L(k), and n ≥ d + (d−1)(k+1) for s > L(k).

[Mathematical argument](components/T6/README.md) · [Challenge](components/T6/PointChallenge.lean) · [Proof entry](components/T6/PointSolution.lean) · [Comparison targets](components/T6/comparator.json)

**`Multinacci.CanonicalPoint.complete`** · [Original line 55](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/655e9385823f5ac940350f0828510bb4e4028d7c/results/positive-canonical/PointChallenge.lean#L55) · [Lean Pool #1524](https://github.com/LeanPool/lean-pool/blob/17d82ae01acdc3e26d3b68a0b8a9ced3dce360c8/LeanPool/DBonacciShifts/Submission.lean#L41) · [Lean Pool #1564](https://github.com/LeanPool/lean-pool/blob/067d2ce11f87e087cf9754e581bc92ba8c1f446f/LeanPool/DBonacciShifts/Submission.lean#L42) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L45)

```lean
theorem complete (d s : ℕ) (hd : 2 ≤ d) (n : ℕ) (a : Machine n)
    (ok : ∀ v, legal d 0 (true :: v) = true →
      observe a (true :: v) = shiftedBy d s (true :: v)) :
    ∃ b : Machine n, b.output = a.output ∧
      (∀ r, b.step r false = a.step r false) ∧
      (∀ r, b.step r true = a.step r true ∨ b.step r true = none) ∧
      ∀ w, observe b w = shiftedBy d s w
```

**`Multinacci.CanonicalPoint.same_budget`** · [Original line 63](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/655e9385823f5ac940350f0828510bb4e4028d7c/results/positive-canonical/PointChallenge.lean#L63) · [Lean Pool #1524](https://github.com/LeanPool/lean-pool/blob/17d82ae01acdc3e26d3b68a0b8a9ced3dce360c8/LeanPool/DBonacciShifts/Submission.lean#L51) · [Lean Pool #1564](https://github.com/LeanPool/lean-pool/blob/067d2ce11f87e087cf9754e581bc92ba8c1f446f/LeanPool/DBonacciShifts/Submission.lean#L52) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L55)

```lean
theorem same_budget (d s : ℕ) (hd : 2 ≤ d) (n : ℕ) :
    (∃ a : Machine n, ∀ v, legal d 0 (true :: v) = true →
        observe a (true :: v) = shiftedBy d s (true :: v)) ↔
    (∃ b : Machine n, ∀ w, observe b w = shiftedBy d s w)
```

**`Multinacci.CanonicalPoint.full_bound`** · [Original line 68](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/655e9385823f5ac940350f0828510bb4e4028d7c/results/positive-canonical/PointChallenge.lean#L68) · [Lean Pool #1524](https://github.com/LeanPool/lean-pool/blob/17d82ae01acdc3e26d3b68a0b8a9ced3dce360c8/LeanPool/DBonacciShifts/Submission.lean#L58) · [Lean Pool #1564](https://github.com/LeanPool/lean-pool/blob/067d2ce11f87e087cf9754e581bc92ba8c1f446f/LeanPool/DBonacciShifts/Submission.lean#L59) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L62)

```lean
theorem full_bound (d s k : ℕ) (hd : 2 ≤ d) (hs : cut d k < s)
    (n : ℕ) (a : Machine n)
    (ok : ∀ v, legal d 0 (true :: v) = true →
      observe a (true :: v) = shiftedBy d s (true :: v)) :
    d + (d-1)*(k+1) ≤ n
```

**`Multinacci.CanonicalPoint.inclusive`** · [Original line 74](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/655e9385823f5ac940350f0828510bb4e4028d7c/results/positive-canonical/PointChallenge.lean#L74) · [Lean Pool #1524](https://github.com/LeanPool/lean-pool/blob/17d82ae01acdc3e26d3b68a0b8a9ced3dce360c8/LeanPool/DBonacciShifts/Submission.lean#L66) · [Lean Pool #1564](https://github.com/LeanPool/lean-pool/blob/067d2ce11f87e087cf9754e581bc92ba8c1f446f/LeanPool/DBonacciShifts/Submission.lean#L67) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L70)

```lean
theorem inclusive (d s k : ℕ) (hd : 2 ≤ d) (hs : cut d k ≤ s)
    (n : ℕ) (a : Machine n)
    (ok : ∀ v, legal d 0 (true :: v) = true →
      observe a (true :: v) = shiftedBy d s (true :: v)) :
    d + (d-1)*k ≤ n
```

### T16 · Classifying all single-suffix phase tests for shifted d-bonacci words

For d >= 2 and shift s >= 0, recover the number of trailing ones of a legal prefix by reading the shifted d-bonacci letter after a common legal suffix. Consider either all padded legal prefixes or just those beginning in 1. Write c(r) for the sum of the first r weights and H = 2^(d-2). A suffix of length r legal from every phase works exactly when its value plus s equals c(r), or equals c(r)+H with r >= d-1. There is one test if s < 2H and exactly two otherwise. Their lengths differ by at most one. The minimum length is the first r with c(r) >= s for s < 2H, or c(r) >= s-H otherwise.

[Mathematical argument](components/T16/README.md) · [Challenge](components/T16/ProbeChallenge.lean) · [Proof entry](components/T16/ProbeCount.lean) · [Comparison targets](components/T16/comparator.json)

**`Multinacci.Probes.one_probe`** · [Original line 58](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/9ea6455fc12758402cbd674c97f15051b246ad48/results/phase-probes/ProbeChallenge.lean#L58) · [Lean Pool #1524](https://github.com/LeanPool/lean-pool/blob/17d82ae01acdc3e26d3b68a0b8a9ced3dce360c8/LeanPool/DBonacciShifts/Submission.lean#L74) · [Lean Pool #1564](https://github.com/LeanPool/lean-pool/blob/067d2ce11f87e087cf9754e581bc92ba8c1f446f/LeanPool/DBonacciShifts/Submission.lean#L75) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L78)

```lean
theorem one_probe (d s : ℕ) (hd : 2 ≤ d) (pos : Bool) (w : List Bool) :
    Probe d s pos w ↔ safeProbe d w ∧
      (value d w + s = cut d w.length ∨
        (d-1 ≤ w.length ∧ value d w + s = cut d w.length + 2^(d-2)))
```

**`Multinacci.Probes.unique_small`** · [Original line 63](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/9ea6455fc12758402cbd674c97f15051b246ad48/results/phase-probes/ProbeChallenge.lean#L63) · [Lean Pool #1524](https://github.com/LeanPool/lean-pool/blob/17d82ae01acdc3e26d3b68a0b8a9ced3dce360c8/LeanPool/DBonacciShifts/Submission.lean#L81) · [Lean Pool #1564](https://github.com/LeanPool/lean-pool/blob/067d2ce11f87e087cf9754e581bc92ba8c1f446f/LeanPool/DBonacciShifts/Submission.lean#L82) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L85)

```lean
theorem unique_small (d s : ℕ) (hd : 2 ≤ d) (hs : s < 2^(d-1)) (pos : Bool) :
    ∃! w, Probe d s pos w
```

**`Multinacci.Probes.exactly_two`** · [Original line 66](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/9ea6455fc12758402cbd674c97f15051b246ad48/results/phase-probes/ProbeChallenge.lean#L66) · [Lean Pool #1524](https://github.com/LeanPool/lean-pool/blob/17d82ae01acdc3e26d3b68a0b8a9ced3dce360c8/LeanPool/DBonacciShifts/Submission.lean#L86) · [Lean Pool #1564](https://github.com/LeanPool/lean-pool/blob/067d2ce11f87e087cf9754e581bc92ba8c1f446f/LeanPool/DBonacciShifts/Submission.lean#L87) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L90)

```lean
theorem exactly_two (d s : ℕ) (hd : 2 ≤ d) (hs : 2^(d-1) ≤ s) (pos : Bool) :
    ∃ u v : List Bool, u ≠ v ∧
      value d u + s = cut d u.length ∧
      value d v + s = cut d v.length + 2^(d-2) ∧
      v.length ≤ u.length ∧ u.length ≤ v.length + 1 ∧
      (u.length = v.length + 1 ↔ cut d v.length < s) ∧
      ∀ w, Probe d s pos w ↔ w=u ∨ w=v
```

**`Multinacci.Probes.width`** · [Original line 74](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/9ea6455fc12758402cbd674c97f15051b246ad48/results/phase-probes/ProbeChallenge.lean#L74) · [Lean Pool #1524](https://github.com/LeanPool/lean-pool/blob/17d82ae01acdc3e26d3b68a0b8a9ced3dce360c8/LeanPool/DBonacciShifts/Submission.lean#L96) · [Lean Pool #1564](https://github.com/LeanPool/lean-pool/blob/067d2ce11f87e087cf9754e581bc92ba8c1f446f/LeanPool/DBonacciShifts/Submission.lean#L97) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L100)

```lean
theorem width (d s l : ℕ) (hd : 2 ≤ d) (pos : Bool) :
    (∃ w : List Bool, Probe d s pos w ∧ w.length ≤ l) ↔
      (if s < 2^(d-1) then s else s-2^(d-2)) ≤ cut d l
```

### T21 · Two exact shifts and a place-value bound for d-bonacci words

For every d >= 2 the minimum live-state counts at shifts 1 and 2 of the d-bonacci word are 2d-1 and 3d-2. These hold both for exact rejection of illegal inputs and for correctness only on positive canonical inputs. We verify explicit machines reading most significant digit first. For m >= 1, the shift U_m-1 requires at least d+(d-1)m states even on positive canonical inputs, where U_m is the length of the m-th substitution iterate on 0. This gives 2m+3 for d=3.

[Mathematical argument](components/T21/README.md) · [Challenge](components/T21/BoundsChallenge.lean) · [Proof entry](components/T21/BoundsSolution.lean) · [Comparison targets](components/T21/comparator.json)

**`Multinacci.Dyadic.exact_one`** · [Original line 57](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2fccc19a4596fc4ec72d0cefc23daa53bcc01ca3/results/shift-checkpoints/BoundsChallenge.lean#L57) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L130)

```lean
theorem exact_one (d : ℕ) (hd : 2 ≤ d) :
    IsLeast (full d 1) (2 * d - 1) ∧ IsLeast (positive d 1) (2 * d - 1)
```

**`Multinacci.Dyadic.exact_two`** · [Original line 60](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2fccc19a4596fc4ec72d0cefc23daa53bcc01ca3/results/shift-checkpoints/BoundsChallenge.lean#L60) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L135)

```lean
theorem exact_two (d : ℕ) (hd : 2 ≤ d) :
    IsLeast (full d 2) (3 * d - 2) ∧ IsLeast (positive d 2) (3 * d - 2)
```

**`Multinacci.CanonicalPoint.weight_bound`** · [Original line 71](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2fccc19a4596fc4ec72d0cefc23daa53bcc01ca3/results/shift-checkpoints/BoundsChallenge.lean#L71) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L140)

```lean
theorem weight_bound (d m : ℕ) (hd : 2 ≤ d) (hm : 1 ≤ m)
    (n : ℕ) (a : Machine n)
    (ok : ∀ v, legal d 0 (true :: v) = true →
      observe a (true :: v) = shiftedBy d (weight d m - 1) (true :: v)) :
    d + (d - 1) * m ≤ n
```

**`Multinacci.CanonicalPoint.tribonacci_weight_bound`** · [Original line 77](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2fccc19a4596fc4ec72d0cefc23daa53bcc01ca3/results/shift-checkpoints/BoundsChallenge.lean#L77) · [Lean Pool #1701](https://github.com/LeanPool/lean-pool/blob/0d3d1a128ac9062359129a4ccbaed19c9a00d696/LeanPool/DBonacciShifts/Submission.lean#L147)

```lean
theorem tribonacci_weight_bound (m : ℕ) (hm : 1 ≤ m)
    (n : ℕ) (a : Machine n)
    (ok : ∀ v, legal 3 0 (true :: v) = true →
      observe a (true :: v) = shiftedBy 3 (weight 3 m - 1) (true :: v)) :
    2 * m + 3 ≤ n
```
