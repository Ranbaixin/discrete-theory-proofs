# Compared declarations

Each block reproduces a signature from the independent challenge. Read the linked challenge for its definitions, imports, namespaces, local notation, variables and instances. The declarations are excerpts. Build the solution module to check the proofs.

Overlapping results, auxiliary declarations and specializations can occur in multiple targets. Counts here describe comparisons only.

### T7R · A quadratic lower bound for factor equality in binary automatic sequences

For odd p at least three, marking the multiples of p uses p input states. Testing equality of factors on synchronized binary tracks for two starts and a length needs at least p^2 states, even with partial transitions. An input budget m at least three gives a worst-case lower bound (m-1)^2.

[Mathematical argument](components/T7R/README.md) · [Challenge](components/T7R/Challenge.lean) · [Proof entry](components/T7R/FactorEqualityLower.lean) · [Comparison targets](components/T7R/comparator.json)

**`FactorEquality.p_state_input`** · [Original line 38](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/34052ea4e96e071fc086a94aa5dbf58d905f59ea/results/factor/Challenge.lean#L38)

```lean
theorem p_state_input (p : Nat) [NeZero p] :
    Fintype.card (ZMod p) = p ∧ ∀ w : List Bool,
      (w.foldl (residueStep p) 0 = 0 ↔ mark p (binaryValue w))
```

**`FactorEquality.quadratic_lower`** · [Original line 41](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/34052ea4e96e071fc086a94aa5dbf58d905f59ea/results/factor/Challenge.lean#L41)

```lean
theorem quadratic_lower {p n : Nat} (hp : 3 ≤ p) (odd : Odd p) (m : Machine n)
    (correct : ∀ w, accepts m w ↔ EqualFactors p w) : p^2 ≤ n
```

**`FactorEquality.worst_case_lower`** · [Original line 43](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/34052ea4e96e071fc086a94aa5dbf58d905f59ea/results/factor/Challenge.lean#L43)

```lean
theorem worst_case_lower (m : Nat) (hm : 3 ≤ m) :
    ∃ p, 3 ≤ p ∧ Odd p ∧ p ≤ m ∧ ∀ n (a : Machine n),
      (∀ w, accepts a w ↔ EqualFactors p w) → (m-1)^2 ≤ n
```

### T7-U · A partition bound for factor equality in automatic sequences

For any base k at least two and any m-state generator on padded most-significant-digit-first input, a total automaton with m^4 (2m)^(8m) states tests equality of two factors on three synchronized tracks. It uses four partitions and four boundary states.

[Mathematical argument](components/T7-U/README.md) · [Challenge](components/T7-U/Challenge.lean) · [Proof entry](components/T7-U/Solution.lean) · [Comparison targets](components/T7-U/comparator.json)

**`FactorBound.factor_upper`** · [Original line 30](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/d2c9dfe7c0ddcf791a863e443396fc201974911c/results/factor-profile/Challenge.lean#L30) · [Lean Pool #1526](https://github.com/LeanPool/lean-pool/blob/7289281f88ccbbed71a5917403f0f9a83c8af195/LeanPool/FactorComparisons/Submission.lean#L25) · [Lean Pool #1547](https://github.com/LeanPool/lean-pool/blob/d19f44c49a9ee57bea7f7fea95bab2f08f8ca47e/LeanPool/FactorComparisons/Submission.lean#L27) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L32)

```lean
theorem factor_upper {k m : ℕ} (hk : 2 ≤ k) {A : Type}
    (h : ℕ → A) (q : Fin m) (δ : Fin m → Fin k → Fin m) (τ : Fin m → A)
    (H : Generates h q δ τ) :
    let n := m^4 * (2*m)^(8*m)
    ∃ (start : Fin n) (step : Fin n → Col k → Fin n) (out : Fin n → Bool),
      ∀ w : List (Col k), out (w.foldl step start) = true ↔ equalAt h (w.foldl extend initial)
```

### T8 · Lower bounds for comparing factors of automatic sequences

For t >= 2, a binary-output generator with 2t+2 states in base 1+t+t*t! forces at least t! states in every correct partial deterministic factor comparator. For fixed base two and t pairwise coprime lengths p(i) >= 2, another generator has sum_i p(i) + t + 3 states and forces at least product_i p(i) comparator states. Inputs are synchronized, padded and read most significant digit first.

[Mathematical argument](components/T8/README.md) · [Challenge](components/T8/LowerChallenge.lean) · [Proof entry](components/T8/LowerSolution.lean) · [Comparison targets](components/T8/comparator.json)

**`FactorBound.factorial_lower`** · [Original line 35](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/a1b3b43518e3854410e6395f62e6b143078d0b93/results/factor-lower/LowerChallenge.lean#L35) · [Lean Pool #1526](https://github.com/LeanPool/lean-pool/blob/7289281f88ccbbed71a5917403f0f9a83c8af195/LeanPool/FactorComparisons/Submission.lean#L34) · [Lean Pool #1547](https://github.com/LeanPool/lean-pool/blob/d19f44c49a9ee57bea7f7fea95bab2f08f8ca47e/LeanPool/FactorComparisons/Submission.lean#L36) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L41)

```lean
theorem factorial_lower (t : ℕ) (ht : 2 ≤ t) :
    let b := 1 + t + t * t.factorial
    ∃ (h : ℕ → Bool) (q : Fin (2*t+2))
      (δ : Fin (2*t+2) → Fin b → Fin (2*t+2)) (τ : Fin (2*t+2) → Bool),
      Generates h q δ τ ∧
      ∀ (n : ℕ) (s : Fin n) (f : Fin n → Col b → Option (Fin n)) (out : Fin n → Bool),
        (∀ w, accepts s f out w ↔ equalAt h (w.foldl extend initial)) → t.factorial ≤ n
```

**`FactorBound.binary_lower`** · [Original line 45](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/a1b3b43518e3854410e6395f62e6b143078d0b93/results/factor-lower/LowerChallenge.lean#L45) · [Lean Pool #1526](https://github.com/LeanPool/lean-pool/blob/7289281f88ccbbed71a5917403f0f9a83c8af195/LeanPool/FactorComparisons/Submission.lean#L44) · [Lean Pool #1547](https://github.com/LeanPool/lean-pool/blob/d19f44c49a9ee57bea7f7fea95bab2f08f8ca47e/LeanPool/FactorComparisons/Submission.lean#L46) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L51)

```lean
theorem binary_lower (t : ℕ)
    (p : Fin t → ℕ) (hp : ∀ i, 2 ≤ p i)
    (cop : ∀ i j, i ≠ j → (p i).Coprime (p j)) :
    let m := (∑ i, p i) + t + 3
    ∃ (h : ℕ → Bool) (q : Fin m) (δ : Fin m → Fin 2 → Fin m) (τ : Fin m → Bool),
      Generates h q δ τ ∧
      ∀ (n : ℕ) (s : Fin n) (f : Fin n → Col 2 → Option (Fin n)) (out : Fin n → Bool),
        (∀ w, accepts s f out w ↔ equalAt h (w.foldl extend initial)) → (∏ i, p i) ≤ n
```

### T9 · Fixed-base factor comparison beyond the maximum order of a permutation

For every integer base k >= 2 and budget m >= 1, there is a binary-output generator with at most m states for which every correct partial deterministic factor-equality automaton needs at least m squared states. For the same generator and m >= 2 it also needs strictly more states than the order of any permutation of m letters. Inputs are synchronous, padded and read most significant digit first.

[Mathematical argument](components/T9/README.md) · [Challenge](components/T9/OrderChallenge.lean) · [Proof entry](components/T9/FactorOrder.lean) · [Comparison targets](components/T9/comparator.json)

**`FactorBound.Unanimity.lcm_lower`** · [Original line 39](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/54d9b85026a03c31fe3311bbf34faae5fda00fd1/results/factor-order/OrderChallenge.lean#L39) · [Lean Pool #1526](https://github.com/LeanPool/lean-pool/blob/7289281f88ccbbed71a5917403f0f9a83c8af195/LeanPool/FactorComparisons/Submission.lean#L55) · [Lean Pool #1547](https://github.com/LeanPool/lean-pool/blob/d19f44c49a9ee57bea7f7fea95bab2f08f8ca47e/LeanPool/FactorComparisons/Submission.lean#L57) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L62)

```lean
theorem lcm_lower (hp : ∀ i, 2 ≤ p i) (varied : ∃ i j, p i ≠ p j) :
    let m := (∑ i, p i) + (t+1)
    ∃ (h : ℕ → Bool) (q : Fin m) (δ : Fin m → Fin k → Fin m) (τ : Fin m → Bool),
      Generates h q δ τ ∧
      ∀ (n : ℕ) (s : Fin n) (f : Fin n → Col k → Option (Fin n)) (out : Fin n → Bool),
        (∀ w, accepts s f out w ↔ equalAt h (w.foldl extend initial)) → Finset.univ.lcm p ≤ n
```

**`FactorBound.Unanimity.phase_lower`** · [Original line 46](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/54d9b85026a03c31fe3311bbf34faae5fda00fd1/results/factor-order/OrderChallenge.lean#L46) · [Lean Pool #1526](https://github.com/LeanPool/lean-pool/blob/7289281f88ccbbed71a5917403f0f9a83c8af195/LeanPool/FactorComparisons/Submission.lean#L65) · [Lean Pool #1547](https://github.com/LeanPool/lean-pool/blob/d19f44c49a9ee57bea7f7fea95bab2f08f8ca47e/LeanPool/FactorComparisons/Submission.lean#L67) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L72)

```lean
theorem phase_lower (hp : ∀ i, 2 ≤ p i)
    (cop : ∀ i j, i ≠ j → (p i).Coprime (p j))
    (varied : ∃ i j, p i ≠ p j) :
    let m := (∑ i, p i) + (t+1)
    ∃ (h : ℕ → Bool) (q : Fin m) (δ : Fin m → Fin k → Fin m) (τ : Fin m → Bool),
      Generates h q δ τ ∧
      ∀ (n : ℕ) (s : Fin n) (f : Fin n → Col k → Option (Fin n)) (out : Fin n → Bool),
        (∀ w, accepts s f out w ↔ equalAt h (w.foldl extend initial)) →
          ((∑ i, (p i - 1) / 2) + 1) * (∏ i, p i) ≤ n
```

**`FactorBound.above_landau`** · [Original line 57](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/54d9b85026a03c31fe3311bbf34faae5fda00fd1/results/factor-order/OrderChallenge.lean#L57) · [Lean Pool #1526](https://github.com/LeanPool/lean-pool/blob/7289281f88ccbbed71a5917403f0f9a83c8af195/LeanPool/FactorComparisons/Submission.lean#L78) · [Lean Pool #1547](https://github.com/LeanPool/lean-pool/blob/d19f44c49a9ee57bea7f7fea95bab2f08f8ca47e/LeanPool/FactorComparisons/Submission.lean#L80) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L85)

```lean
theorem above_landau (k m : ℕ) (hk : 2 ≤ k) (hm : 1 ≤ m) :
    ∃ b ≤ m, ∃ (h : ℕ → Bool) (q : Fin b) (δ : Fin b → Fin k → Fin b) (τ : Fin b → Bool),
      Generates h q δ τ ∧
      ∀ (n : ℕ) (s : Fin n) (f : Fin n → Col k → Option (Fin n)) (out : Fin n → Bool),
        (∀ w, accepts s f out w ↔ equalAt h (w.foldl extend initial)) →
        m^2 ≤ n ∧
        ∀ (t : ℕ) (a : Fin t → ℕ), (∀ i, 0 < a i) → (∑ i, a i) ≤ m →
          Finset.univ.lcm a + (if 2 ≤ m then 1 else 0) ≤ n
```

### T10R · Quartic state complexity of factor equality for periodic markers

In any integer base k >= 2, mark the multiples of k^s, where s >= 0. The minimal generator has s+1 states. Every partial deterministic factor comparator has at least s(s-1)^2(s-2)/6 states, and a total one exists with 8192(s+1)^4 states. Inputs are synchronous, padded and read most significant digit first. For every purely periodic word a correct partial comparator can be completed on the same states.

[Mathematical argument](components/T10R/README.md) · [Challenge](components/T10R/MarkerChallenge.lean) · [Proof entry](components/T10R/Quartic.lean) · [Comparison targets](components/T10R/comparator.json)

**`FactorBound.PowerTests.generator_minimum`** · [Original line 44](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/96a5cb6ff763f8a93332e5f1712c3e413e3fc9a1/results/power-marker/MarkerChallenge.lean#L44) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L154)

```lean
theorem generator_minimum (s : ℕ) :
    IsLeast {m : ℕ | ∃ (q : Fin m) (δ : Fin m → Fin k → Fin m) (τ : Fin m → Bool),
           Generates (mark (k^s)) q δ τ} (s+1)
```

**`FactorBound.PowerTests.quartic`** · [Original line 49](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/96a5cb6ff763f8a93332e5f1712c3e413e3fc9a1/results/power-marker/MarkerChallenge.lean#L49) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L160)

```lean
theorem quartic (k s : ℕ) (hk : 2 ≤ k)
    (r : ℕ) (q : Fin r) (f : Fin r → Col k → Option (Fin r)) (out : Fin r → Bool)
    (correct : ∀ w, accepts q f out w ↔ equalAt (mark (k^s)) (w.foldl extend initial)) :
    s*(s-1)^2*(s-2) ≤ 6*r
```

**`FactorBound.PowerTests.upper`** · [Original line 55](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/96a5cb6ff763f8a93332e5f1712c3e413e3fc9a1/results/power-marker/MarkerChallenge.lean#L55) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L168)

```lean
theorem upper (k s : ℕ) (hk : 2 ≤ k) :
    let N := 8192 * (s+1)^4
    ∃ (start : Fin N) (step : Fin N → Col k → Fin N) (out : Fin N → Bool),
      ∀ w : List (Col k), out (w.foldl step start) = true ↔
        equalAt (mark (k^s)) (w.foldl extend initial)
```

**`FactorBound.Live.totalize`** · [Original line 69](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/96a5cb6ff763f8a93332e5f1712c3e413e3fc9a1/results/power-marker/MarkerChallenge.lean#L69) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L176)

```lean
theorem totalize (h : ℕ → A) (hp : 0 < p) (per : ∀ i, h (i+p) = h i)
    (start : Fin n) (f : Fin n → Col k → Option (Fin n)) (out : Fin n → Bool)
    (correct : ∀ w, accepts start f out w ↔ equalAt h (w.foldl extend initial)) :
    ∃ g : Fin n → Col k → Fin n,
      (∀ u d z, f u d = some z → g u d = z) ∧
      ∀ w : List (Col k), out (w.foldl g start) = true ↔ equalAt h (w.foldl extend initial)
```

### T11 · Exact state counts for factor equality in a periodic sequence

For each base k >= 2 and exponent s >= 0, mark the nonnegative multiples of k^s. An explicit function of k and s gives six times the minimum number of states for comparing two factors. It is eventually quartic in s with leading coefficient 2, with separate formulas for base 2, base 3 and all larger bases. A partial deterministic comparator needs at least the stated minimum. A total deterministic comparator attains it. The three input tracks admit arbitrary common widths and leading zeros, including the empty word.

[Mathematical argument](components/T11/README.md) · [Challenge](components/T11/ChallengeDraft.lean) · [Proof entry](components/T11/ExactPower.lean) · [Comparison targets](components/T11/comparator.json)

**`MarkerExact.lower`** · [Original line 61](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/e06be6d88465821465c95f816ecce19289cd8513/results/marker-exact/ChallengeDraft.lean#L61) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L186)

```lean
theorem lower (k s : ℕ) (hk : 2 ≤ k) (r : ℕ)
    (start : Fin r) (f : Fin r → Col k → Option (Fin r)) (out : Fin r → Bool)
    (correct : ∀ w, accepts start f out w ↔
      equalAt (mark (k^s)) (w.foldl extend FactorBound.initial)) :
    sixTimes k s ≤ 6 * (r : ℤ)
```

**`MarkerExact.attain`** · [Original line 68](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/e06be6d88465821465c95f816ecce19289cd8513/results/marker-exact/ChallengeDraft.lean#L68) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L194)

```lean
theorem attain (k s : ℕ) (hk : 2 ≤ k) :
    ∃ (r : ℕ) (start : Fin r) (step : Fin r → Col k → Fin r) (out : Fin r → Bool),
      6 * (r : ℤ) = sixTimes k s ∧
      ∀ w : List (Col k), out (w.foldl step start) = true ↔
        equalAt (mark (k^s)) (w.foldl extend FactorBound.initial)
```

### T13 · Transversal partitions force large factor-equality automata

Take pairwise coprime positive periods p(i), with 0 <= t(i) < p(i), n = sum t(i) positive and b >= max t(i). There exists a positive c such that c b! is at least the product of the falling factorials (b)_{t(i)}. A binary-output generator with 1 + sum p(i) states in base 1+n+nc forces at least c states in each partial deterministic comparator for equality of two length-specified factors. More generally one can use any family of c distinct transversal partitions. With l+1 rows of width t one can take c = (t!)^l. Digits are synchronized, padded and read most significant first.

[Mathematical argument](components/T13/README.md) · [Challenge](components/T13/PaletteChallenge.lean) · [Proof entry](components/T13/Palette.lean) · [Comparison targets](components/T13/comparator.json)

**`FactorBound.Many.partitions`** · [Original line 43](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/834818f726cb638a1648ba3bae0c3016ae3e0ad4/results/factor-palette/PaletteChallenge.lean#L43) · [Lean Pool #1547](https://github.com/LeanPool/lean-pool/blob/d19f44c49a9ee57bea7f7fea95bab2f08f8ca47e/LeanPool/FactorComparisons/Submission.lean#L91) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L96)

```lean
theorem partitions {n c : ℕ} {I A : Type} [Fintype I] [DecidableEq I]
    (hn : 0 < n) (p : I → ℕ)
    (pos : ∀ i, 0 < p i)
    (cop : ∀ i j, i ≠ j → (p i).Coprime (p j))
    (row : Fin n → I) (j : Fin n → ℕ) (room : ∀ x, j x + 1 < p (row x))
    (inj : ∀ x y, row x = row y → j x = j y → x = y)
    (paint : Fin c → Fin n → A)
    (distinct : ∀ d x y, row x = row y → paint d x = paint d y → x = y)
    (apart : ∀ d e, (∀ x y, paint d x = paint d y ↔ paint e x = paint e y) → d = e) :
    let b := base n c
    ∃ (h : ℕ → Bool) (q : Fin (states p))
      (δ : Fin (states p) → Fin b → Fin (states p)) (τ : Fin (states p) → Bool),
      Generates h q δ τ ∧
      ∀ (m : ℕ) (s : Fin m) (f : Fin m → Col b → Option (Fin m)) (out : Fin m → Bool),
        (∀ w, accepts s f out w ↔ equalAt h (w.foldl extend initial)) → c ≤ m
```

**`FactorBound.Many.rows`** · [Original line 59](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/834818f726cb638a1648ba3bae0c3016ae3e0ad4/results/factor-palette/PaletteChallenge.lean#L59) · [Lean Pool #1547](https://github.com/LeanPool/lean-pool/blob/d19f44c49a9ee57bea7f7fea95bab2f08f8ca47e/LeanPool/FactorComparisons/Submission.lean#L109) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L114)

```lean
theorem rows (l t : ℕ) (ht : 0 < t)
    (p : Option (Fin l) → ℕ) (room : ∀ i, t < p i)
    (cop : ∀ i j, i ≠ j → (p i).Coprime (p j)) :
    let n := (l+1)*t
    let b := 1+n+n*(t.factorial^l)
    let m := (∑ i, p i)+1
    ∃ (h : ℕ → Bool) (q : Fin m) (δ : Fin m → Fin b → Fin m) (τ : Fin m → Bool),
      Generates h q δ τ ∧
      ∀ (v : ℕ) (s : Fin v) (f : Fin v → Col b → Option (Fin v)) (out : Fin v → Bool),
        (∀ w, accepts s f out w ↔ equalAt h (w.foldl extend initial)) → t.factorial^l ≤ v
```

**`FactorBound.many_factorials`** · [Original line 85](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/834818f726cb638a1648ba3bae0c3016ae3e0ad4/results/factor-palette/PaletteChallenge.lean#L85) · [Lean Pool #1547](https://github.com/LeanPool/lean-pool/blob/d19f44c49a9ee57bea7f7fea95bab2f08f8ca47e/LeanPool/FactorComparisons/Submission.lean#L122) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L127)

```lean
theorem many_factorials (l a : ℕ) (ha : 0 < a) :
    let t := l.factorial * a
    let n := (l+1)*t
    let b := 1+n+n*(t.factorial^l)
    let m := 1 + ∑ i : Option (Fin l), (1 + l.factorial * (a + Many.row i))
    ∃ (h : ℕ → Bool) (q : Fin m) (δ : Fin m → Fin b → Fin m) (τ : Fin m → Bool),
      Generates h q δ τ ∧
      ∀ (v : ℕ) (s : Fin v) (f : Fin v → Col b → Option (Fin v)) (out : Fin v → Bool),
        (∀ w, accepts s f out w ↔ equalAt h (w.foldl extend initial)) → t.factorial^l ≤ v
```

**`FactorBound.Many.palette`** · [Original line 70](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/834818f726cb638a1648ba3bae0c3016ae3e0ad4/results/factor-palette/PaletteChallenge.lean#L70) · [Lean Pool #1547](https://github.com/LeanPool/lean-pool/blob/d19f44c49a9ee57bea7f7fea95bab2f08f8ca47e/LeanPool/FactorComparisons/Submission.lean#L134) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L139)

```lean
theorem palette {I : Type} [Fintype I] [DecidableEq I]
    (p t : I → ℕ) (b : ℕ)
    (hn : 0 < ∑ i, t i) (colors : ∀ i, t i ≤ b)
    (space : ∀ i, t i < p i)
    (coprime : ∀ i j, i ≠ j → Nat.Coprime (p i) (p j)) :
    ∃ c : ℕ, 0 < c ∧ (∏ i, Nat.descFactorial b (t i)) ≤ c * b.factorial ∧
    let k := 1 + (∑ i, t i) + (∑ i, t i) * c
    let m := (∑ i, p i) + 1
    ∃ (h : ℕ → Bool) (start : Fin m) (step : Fin m → Fin k → Fin m) (label : Fin m → Bool),
      Generates h start step label ∧
      ∀ (v : ℕ) (init : Fin v) (read : Fin v → Col k → Option (Fin v)) (acc : Fin v → Bool),
        (∀ w, accepts init read acc w ↔ equalAt h (w.foldl extend initial)) → c ≤ v
```

### T14R · Longest row overlaps and factor equality at prescribed widths

Fix R word tables sharing m row labels. Table j has width Q_j > 0. A record consists of n >= 0 and two label sequences. Compare the two expansions in each table at offsets x,y for length n Q_j+z, where x,y,z range from 0 to Q_j-1. There are at most 6m^14 + m^28 (2+4m^2)^R different response functions. For N >= 1 and Q > 0, if a word of N rows first or last occurs at t in a word of N+1 rows of width Q, an aligned row pair has longest suffix-prefix overlap Q-t or t. For a fixed table of width Q, at most 4m^2 signed offsets d can each give the unique matching start Q+d among starts 1 through 2Q-1 for some N >= 1 rows within N+2 rows. A cyclic difference cover gives every offset using binary pulses. For b > 0, a binary table with 2b+1 labels and Q = 2b^2+1 realizes all 4b^2+1 offsets.

[Mathematical argument](components/T14R/README.md) · [Challenge](components/T14R/ProfileChallenge.lean) · [Proof entry](components/T14R/Profiles.lean) · [Comparison targets](components/T14R/comparator.json)

**`DiscreteTheory.Rows.extremal_overlap`** · [Original line 24](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/dc10de79c4f2e589aca7cfc2709cca9898e381b9/results/factor-tables/ProfileChallenge.lean#L24) · [Lean Pool #1568](https://github.com/LeanPool/lean-pool/blob/e81a90e95480c78dac01e011f9a353f090808033/LeanPool/FiniteWindows/Submission.lean#L25)

```lean
theorem extremal_overlap (Q : Int) (N : Nat) (X Y : Int → α) (t : Int)
    (positive : 0 < Q) (nonempty : 0 < N) (hit : occurs Q N X Y t)
    (extreme : (∀ s, occurs Q N X Y s → t ≤ s) ∨ (∀ s, occurs Q N X Y s → s ≤ t)) :
    witness Q N X Y t
```

**`DiscreteTheory.Rows.isolated_bound`** · [Original line 37](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/dc10de79c4f2e589aca7cfc2709cca9898e381b9/results/factor-tables/ProfileChallenge.lean#L37) · [Lean Pool #1568](https://github.com/LeanPool/lean-pool/blob/e81a90e95480c78dac01e011f9a353f090808033/LeanPool/FiniteWindows/Submission.lean#L33)

```lean
theorem isolated_bound {I : Type w} [Fintype I] [Fintype M] (W : M → Int → α)
    (Q : Int) (d : I → Int) (inj : Function.Injective d)
    (possible : ∀ i, isolated W Q (d i)) :
    Fintype.card I ≤ 4 * (Fintype.card M)^2
```

**`DiscreteTheory.Rows.cyclic_pulses`** · [Original line 50](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/dc10de79c4f2e589aca7cfc2709cca9898e381b9/results/factor-tables/ProfileChallenge.lean#L50) · [Lean Pool #1568](https://github.com/LeanPool/lean-pool/blob/e81a90e95480c78dac01e011f9a353f090808033/LeanPool/FiniteWindows/Submission.lean#L41)

```lean
theorem cyclic_pulses {M : Type u} (Q : Int) (P : M → Int) (diff : covers Q P)
    (d : Int) (l : -Q < d) (r : d < Q) : isolated (signals P) Q d
```

**`DiscreteTheory.Rows.all_shifts`** · [Original line 53](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/dc10de79c4f2e589aca7cfc2709cca9898e381b9/results/factor-tables/ProfileChallenge.lean#L53) · [Lean Pool #1568](https://github.com/LeanPool/lean-pool/blob/e81a90e95480c78dac01e011f9a353f090808033/LeanPool/FiniteWindows/Submission.lean#L48)

```lean
theorem all_shifts (b : Nat) (pos : 0 < b) :
    ∃ W : Option (Fin b × Bool) → Int → Bool,
      ∀ d : Int, -(2*(b : Int)*b+1) < d → d < 2*(b : Int)*b+1 →
        isolated W (2*(b : Int)*b+1) d
```

**`DiscreteTheory.Rows.response_bound`** · [Original line 68](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/dc10de79c4f2e589aca7cfc2709cca9898e381b9/results/factor-tables/ProfileChallenge.lean#L68) · [Lean Pool #1568](https://github.com/LeanPool/lean-pool/blob/e81a90e95480c78dac01e011f9a353f090808033/LeanPool/FiniteWindows/Submission.lean#L55)

```lean
theorem response_bound [Fintype M] [Fintype J] [Fintype I] (W : J → M → Int → α)
    (Q : J → Int) (pos : ∀ j, 0 < Q j) (R : I → Record M) (h : separated W Q R) :
    Fintype.card I ≤ 6*(Fintype.card M)^14 +
      (Fintype.card M)^28 * (2+4*(Fintype.card M)^2)^(Fintype.card J)
```

### T15 · Sharp position tests for a promised occurrence

A length n word has at least K occurrences among starts 0 through D. A mask tests a fixed set of positions for equality with a candidate. Over any alphabet with two distinct letters, for K at least two a mask works at all starts exactly when it includes the first and last max(0,D+1-K) positions, truncated to the pattern. For K=0, or K=1 and D positive, every position is necessary. For D=0 and K=1 every mask works. For an individual start f and 2 <= K <= D+1, the solution gives the full criterion. With k=K-1, all positions are required for n <= D-k. Otherwise positions i with f+i < D-k or f+i >= n+k are required. For K=2 the residue graph condition in the README is also necessary and together they suffice. For K>=3 the indicated positions alone suffice except at D=2k, f=k, k odd, where precisely the masks meeting [0,n) work.

[Mathematical argument](components/T15/README.md) · [Challenge](components/T15/SharpChallenge.lean) · [Proof entry](components/T15/TwoStarts.lean) · [Comparison targets](components/T15/comparator.json)

**`DiscreteTheory.Rows.optimal_mask`** · [Original line 30](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/31485ba5e62dae3602db21609ec5a418151ad12c/results/factor-masks/SharpChallenge.lean#L30) · [Lean Pool #1568](https://github.com/LeanPool/lean-pool/blob/e81a90e95480c78dac01e011f9a353f090808033/LeanPool/FiniteWindows/Submission.lean#L63)

```lean
theorem optimal_mask (α : Type u) (diff : ∃ x y : α, x ≠ y)
    (n D K : Nat) (two : 2 ≤ K) (S : Int → Prop) :
    reliable α n D K S ↔ coversEnds n (D+1-K) S
```

**`DiscreteTheory.Rows.weak_mask`** · [Original line 34](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/31485ba5e62dae3602db21609ec5a418151ad12c/results/factor-masks/SharpChallenge.lean#L34) · [Lean Pool #1568](https://github.com/LeanPool/lean-pool/blob/e81a90e95480c78dac01e011f9a353f090808033/LeanPool/FiniteWindows/Submission.lean#L69)

```lean
theorem weak_mask (α : Type u) (diff : ∃ x y : α, x ≠ y)
    (n D K : Nat) (few : K ≤ 1) (space : K ≤ D) (S : Int → Prop) :
    reliable α n D K S ↔ coversAll n S
```

**`DiscreteTheory.Rows.fixed_start`** · [Original line 38](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/31485ba5e62dae3602db21609ec5a418151ad12c/results/factor-masks/SharpChallenge.lean#L38) · [Lean Pool #1568](https://github.com/LeanPool/lean-pool/blob/e81a90e95480c78dac01e011f9a353f090808033/LeanPool/FiniteWindows/Submission.lean#L75)

```lean
theorem fixed_start (α : Type u) (n : Nat) (S : Int → Prop) :
    reliable α n 0 1 S
```

**`DiscreteTheory.Rows.optimal_at`** · [Original line 52](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/31485ba5e62dae3602db21609ec5a418151ad12c/results/factor-masks/SharpChallenge.lean#L52) · [Lean Pool #1568](https://github.com/LeanPool/lean-pool/blob/e81a90e95480c78dac01e011f9a353f090808033/LeanPool/FiniteWindows/Submission.lean#L80)

```lean
theorem optimal_at (α : Type u) (diff : ∃ x y : α, x ≠ y) (n D k f : Nat)
    (two : 2 ≤ k) (space : k ≤ D) (ok : f ≤ D) (S : Int → Prop) :
    reliableAt α n D (k+1) f S ↔ localRule n D k f S
```

**`DiscreteTheory.Rows.optimal_two`** · [Original line 67](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/31485ba5e62dae3602db21609ec5a418151ad12c/results/factor-masks/SharpChallenge.lean#L67) · [Lean Pool #1568](https://github.com/LeanPool/lean-pool/blob/e81a90e95480c78dac01e011f9a353f090808033/LeanPool/FiniteWindows/Submission.lean#L86)

```lean
theorem optimal_two (α : Type u) (diff : ∃ x y : α, x ≠ y) (n D f : Nat)
    (space : 1 ≤ D) (ok : f ≤ D) (S : Int → Prop) :
    reliableAt α n D 2 f S ↔ pairRule n D f S
```

### T17 · When boundary layers determine the cost of factor equality for periodic markers

For the indicator of multiples of any p >= 3 in any radix k >= 2, compare two factors given their starts and common length n. We give exact counts of residual languages over n = 0, over n >= p and over k*n >= p-1. Let H be the sum of the first and third counts. The minimum over partial deterministic comparators equals H exactly when p <= k+1. For every L >= 0 with k^L <= p-2, at least H + max(0,5L - [k=2 and p even]) states are necessary.

[Mathematical argument](components/T17/README.md) · [Challenge](components/T17/BoundaryChallenge.lean) · [Proof entry](components/T17/Boundaries.lean) · [Comparison targets](components/T17/comparator.json)

**`MarkerWindows.zero_size`** · [Original line 74](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/a3d2bb79866b1608be26adcc9d057c3e555aa4d4/results/marker-widths/BoundaryChallenge.lean#L74) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L202)

```lean
theorem zero_size (hp : 3 ≤ p) (hk : 2 ≤ k) (big : p ≤ k^R) :
    Nat.card (Set.range (atZero p k)) = total p k (vz p) 1 R ^ 2
```

**`MarkerWindows.full_size`** · [Original line 77](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/a3d2bb79866b1608be26adcc9d057c3e555aa4d4/results/marker-widths/BoundaryChallenge.lean#L77) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L208)

```lean
theorem full_size (hp : 3 ≤ p) (hk : 2 ≤ k) (big : p ≤ k^R) :
    Nat.card (Set.range (atFull p k)) = total p k (va p) 1 R
```

**`MarkerWindows.late_size`** · [Original line 80](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/a3d2bb79866b1608be26adcc9d057c3e555aa4d4/results/marker-widths/BoundaryChallenge.lean#L80) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L214)

```lean
theorem late_size (hp : 3 ≤ p) (hk : 2 ≤ k) (big : p ≤ k^R) :
    Nat.card (Set.range (later p k)) = lateNumber p k R
```

**`MarkerWindows.lower`** · [Original line 83](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/a3d2bb79866b1608be26adcc9d057c3e555aa4d4/results/marker-widths/BoundaryChallenge.lean#L83) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L219)

```lean
theorem lower (hp : 3 ≤ p) (hk : 2 ≤ k) (big : p ≤ k^R)
    (l : k^L+2 ≤ p) (h : m ∈ sizes p k) :
    baseline p k R + credit p k L ≤ m
```

**`MarkerWindows.tight`** · [Original line 87](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/a3d2bb79866b1608be26adcc9d057c3e555aa4d4/results/marker-widths/BoundaryChallenge.lean#L87) · [Lean Pool #1633](https://github.com/LeanPool/lean-pool/blob/5be6737e5bb2f93d18c78c4092e7fb3bdf859731/LeanPool/FactorComparisons/Submission.lean#L225)

```lean
theorem tight (hp : 3 ≤ p) (hk : 2 ≤ k) (big : p ≤ k^R) :
    IsLeast (sizes p k) (baseline p k R) ↔ p ≤ k+1
```

### T18R · A sharp onset bound for exact-length state equivalence

For an m-state deterministic machine compare two states by their outputs on every word of length exactly n. Assume a nonempty finite connected spanning family of non-loop edges. On each edge one letter maps its ends onto a designated successor edge in either order and every other letter merges them. Every eventual period of the resulting partitions works from length m-2, with a common positive period for all output assignments. This bound is sharp for each m >= 3. We prove a binary-output test for cyclic edge actions and construct a minimal reachable binary 14-state example with least positive period 120.

[Mathematical argument](components/T18R/README.md) · [Challenge](components/T18R/WidthChallenge.lean) · [Proof entry](components/T18R/WidthTheorems.lean) · [Comparison targets](components/T18R/comparator.json)

**`ExactWidth.uniform_shift`** · [Original line 54](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/176f0ee3dc47337d934a1363215ab21042bfef7d/results/edge-periods/WidthChallenge.lean#L54) · [Lean Pool #1554](https://github.com/LeanPool/lean-pool/blob/089fac56110ec66c4f789ef8e5fb7f6657aefb3d/LeanPool/LayerRelations/Submission.lean#L84) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L86)

```lean
theorem uniform_shift [Fintype E] [Nonempty E] [Fintype Q]
    (tr : Follows step l r pick next) (sp : Spans l r) (s : ℕ) :
    ∃ p : ℕ, s < p ∧ ∀ (f : Q → C) n, Fintype.card Q - 2 ≤ n →
      ∀ x y, MatchRows step f n x y ↔ MatchRows step f (n+p) x y
```

**`ExactWidth.onset_bound`** · [Original line 60](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/176f0ee3dc47337d934a1363215ab21042bfef7d/results/edge-periods/WidthChallenge.lean#L60) · [Lean Pool #1554](https://github.com/LeanPool/lean-pool/blob/089fac56110ec66c4f789ef8e5fb7f6657aefb3d/LeanPool/LayerRelations/Submission.lean#L92) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L94)

```lean
theorem onset_bound [Fintype E] [Nonempty E] [Fintype Q]
    (tr : Follows step l r pick next) (sp : Spans l r) (f : Q → C) (s d : ℕ)
    (per : ∀ j, s ≤ j → ∀ x y, MatchRows step f j x y ↔ MatchRows step f (j+d) x y)
    (n : ℕ) (hn : Fintype.card Q - 2 ≤ n) (x y : Q) :
    MatchRows step f n x y ↔ MatchRows step f (n+d) x y
```

**`ExactWidth.tight`** · [Original line 68](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/176f0ee3dc47337d934a1363215ab21042bfef7d/results/edge-periods/WidthChallenge.lean#L68) · [Lean Pool #1554](https://github.com/LeanPool/lean-pool/blob/089fac56110ec66c4f789ef8e5fb7f6657aefb3d/LeanPool/LayerRelations/Submission.lean#L101) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L103)

```lean
theorem tight (k : ℕ) :
    ∃ (t : Fin (k+3) → Bool → Fin (k+3)) (b : Fin (k+3) → Bool)
      (u v : Fin (k+2) → Fin (k+3)) (a : Fin (k+2) → Bool)
      (g : Fin (k+2) → Fin (k+2)),
      Spans u v ∧ Follows t u v a g ∧ t 0 false = 0 ∧
      (∀ x, ∃ w : List Bool, w.foldl t 0 = x) ∧
      (∀ x y, x ≠ y → ∃ w, eval t b x w ≠ eval t b y w) ∧
      ∀ n d : ℕ, 0 < d →
        ((∀ x y, MatchRows t b n x y ↔ MatchRows t b (n+d) x y) ↔ k+1 ≤ n)
```

**`ExactWidth.cyclic_test`** · [Original line 80](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/176f0ee3dc47337d934a1363215ab21042bfef7d/results/edge-periods/WidthChallenge.lean#L80) · [Lean Pool #1554](https://github.com/LeanPool/lean-pool/blob/089fac56110ec66c4f789ef8e5fb7f6657aefb3d/LeanPool/LayerRelations/Submission.lean#L113) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L115)

```lean
theorem cyclic_test (tr : Follows step l r pick next) (sp : Spans l r)
    {N : ℕ} (pos : 0 < N) (cycle : ∀ e, hop next N e = e) (o : Q → Bool) (d : ℕ) :
    Period step o d ↔ ∀ e, Calm o l r e ↔ Calm o l r (hop next d e)
```

**`ExactWidth.period_120`** · [Original line 85](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/176f0ee3dc47337d934a1363215ab21042bfef7d/results/edge-periods/WidthChallenge.lean#L85) · [Lean Pool #1554](https://github.com/LeanPool/lean-pool/blob/089fac56110ec66c4f789ef8e5fb7f6657aefb3d/LeanPool/LayerRelations/Submission.lean#L120) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L122)

```lean
theorem period_120 :
    ∃ (t : Fin 14 → Bool → Fin 14) (b : Fin 14 → Bool) (q : Fin 14),
      t q false = q ∧ (∀ x, ∃ w : List Bool, w.foldl t q = x) ∧
      (∀ x y, x ≠ y → ∃ w, eval t b x w ≠ eval t b y w) ∧
      ∀ d : ℕ, Period t b d ↔ 120 ∣ d
```

### T19R3 · Repeated relations and permutation periods of uniform substitutions

For a uniform substitution on n letters followed by a letter coding, count the distinct labelled equality relations of the coded blocks across all iteration levels. We classify every repetition, prove that the least onset is at most max(1,n-2) times binom(n,2), and show that the least positive eventual period divides lcm(1,...,binom(n,2)). For n and substitution length k both at least two, every permutation order on n-1 symbols occurs as the exact eventual period, even with all letters reachable from a prolongable start and both binary output values used. The maximum such order therefore bounds the maximum relation count from below.

[Mathematical argument](components/T19R3/README.md) · [Challenge](components/T19R3/LayerChallenge.lean) · [Proof entry](components/T19R3/LayerOrbit.lean) · [Comparison targets](components/T19R3/comparator.json)

**`NP13.classify`** · [Original line 33](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/9d36bdc1b813ad7b08b1f2df49d51a4378a655d6/results/layer-cycles/LayerChallenge.lean#L33) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L24)

```lean
theorem classify [Fintype Q] (φ : Q → List Q) (u : ∀ x, (φ x).length = k) (h : Q → B) :
    ∃ s d : ℕ, s ≤ max 1 (Fintype.card Q - 2) * (Fintype.card Q).choose 2 ∧
      0 < d ∧ R φ h = s+d ∧
      (∀ m : ℕ, (∀ q : ℕ, 0 < q → q ≤ (Fintype.card Q).choose 2 → q ∣ m) → d ∣ m) ∧
      ∀ (i e : ℕ), 0 < e → (At φ h i = At φ h (i+e) ↔ s ≤ i ∧ d ∣ e)
```

**`NP13.exact_permutation`** · [Original line 39](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/9d36bdc1b813ad7b08b1f2df49d51a4378a655d6/results/layer-cycles/LayerChallenge.lean#L39) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L33)

```lean
theorem exact_permutation {n k : ℕ} (hn : 0 < n) (hk : 2 ≤ k) (σ : Equiv.Perm (Fin n)) :
    Exact (n+1) k (orderOf σ)
```

**`NP13.Paper.original`** · [Original line 49](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/9d36bdc1b813ad7b08b1f2df49d51a4378a655d6/results/layer-cycles/LayerChallenge.lean#L49) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L38)

```lean
theorem original (n k : ℕ) (hn : 2 ≤ n) (hk : 2 ≤ k) :
    ∃ (φ : Fin n → List (Fin n)) (h : Fin n → Bool) (z : Fin n),
      (∀ x, (φ x).length = k) ∧
      (∃ u, φ z = z :: u) ∧
      (∀ x, ∃ r : ℕ, x ∈ (List.flatMap φ)^[r] [z]) ∧
      (h z = false ∧ ∃ x, h x = true) ∧
      0 < (Finset.univ : Finset (Equiv.Perm (Fin (n-1)))).sup orderOf ∧
      (∀ p : ℕ, (∃ s : ℕ, ∀ r, s ≤ r → ∀ x y,
        level φ h r x y ↔ level φ h (r+p) x y) ↔
        (Finset.univ : Finset (Equiv.Perm (Fin (n-1)))).sup orderOf ∣ p) ∧
      (Finset.univ : Finset (Equiv.Perm (Fin (n-1)))).sup orderOf ≤
        Nat.card (Set.range (level φ h))
```

### T20 · Computing the exact orbit of coded block relations

For a finite alphabet with uniform substitution and letter coding, compute the least onset and positive period of the sequence of equality relations on coded blocks. The solver uses Boolean relation powers, descending divisor tests and a backwards scan. Its output classifies every repetition and sums to the number of distinct relations. With M=binom(n,2) and T=max(1,n-2) M, at most T+M(M+1)/2 layer comparisons suffice, with layer indices at most T+M!. A separate prime-divisor criterion certifies any proposed pair.

[Mathematical argument](components/T20/README.md) · [Challenge](components/T20/AlgorithmChallenge.lean) · [Proof entry](components/T20/LayerAlgorithm.lean) · [Comparison targets](components/T20/comparator.json)

**`NP13.measure_spec`** · [Original line 96](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/f8373ce5d03797aa3504b903ff6aa6bb87b5d551/results/layer-solver/AlgorithmChallenge.lean#L96) · [Lean Pool #1527](https://github.com/LeanPool/lean-pool/blob/a9adbcf5bc03906bd4d4cd0ef9b2030e885acab9/LeanPool/LayerRelations/Submission.lean#L50) · [Lean Pool #1554](https://github.com/LeanPool/lean-pool/blob/089fac56110ec66c4f789ef8e5fb7f6657aefb3d/LeanPool/LayerRelations/Submission.lean#L51) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L53)

```lean
theorem measure_spec (r : ℕ) (z : Q × Q) :
    z ∈ measure φ u h r ↔ At φ h r z.1 z.2
```

**`NP13.analyse`** · [Original line 101](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/f8373ce5d03797aa3504b903ff6aa6bb87b5d551/results/layer-solver/AlgorithmChallenge.lean#L101) · [Lean Pool #1527](https://github.com/LeanPool/lean-pool/blob/a9adbcf5bc03906bd4d4cd0ef9b2030e885acab9/LeanPool/LayerRelations/Submission.lean#L56) · [Lean Pool #1554](https://github.com/LeanPool/lean-pool/blob/089fac56110ec66c4f789ef8e5fb7f6657aefb3d/LeanPool/LayerRelations/Submission.lean#L57) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L59)

```lean
theorem analyse {Q B : Type} [Fintype Q] [DecidableEq Q] [DecidableEq B]
    {k : ℕ} (φ : Q → List Q) (u : ∀ x, (φ x).length = k) (h : Q → B) :
    let n := Fintype.card Q
    let a := PeriodPeel.solve (n.choose 2) (max 1 (n-2) * n.choose 2) (equal φ u h)
    a.1 ≤ max 1 (n-2) * n.choose 2 ∧ 0 < a.2 ∧
    Nat.card (Set.range (At φ h)) = a.1 + a.2 ∧
    ∀ i e : ℕ, 0 < e → (At φ h i = At φ h (i+e) ↔ a.1 ≤ i ∧ a.2 ∣ e)
```

**`NP13.query_bound`** · [Original line 109](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/f8373ce5d03797aa3504b903ff6aa6bb87b5d551/results/layer-solver/AlgorithmChallenge.lean#L109) · [Lean Pool #1527](https://github.com/LeanPool/lean-pool/blob/a9adbcf5bc03906bd4d4cd0ef9b2030e885acab9/LeanPool/LayerRelations/Submission.lean#L66) · [Lean Pool #1554](https://github.com/LeanPool/lean-pool/blob/089fac56110ec66c4f789ef8e5fb7f6657aefb3d/LeanPool/LayerRelations/Submission.lean#L67) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L69)

```lean
theorem query_bound (M T : ℕ) :
    PeriodPeel.Queries T M.factorial (T + M * (M+1) / 2) (PeriodPeel.solve M T) ∧
    T + M.factorial < 2 ^ (max T (M*M) + 1)
```

**`NP13.at_certificate_iff`** · [Original line 113](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/f8373ce5d03797aa3504b903ff6aa6bb87b5d551/results/layer-solver/AlgorithmChallenge.lean#L113) · [Lean Pool #1527](https://github.com/LeanPool/lean-pool/blob/a9adbcf5bc03906bd4d4cd0ef9b2030e885acab9/LeanPool/LayerRelations/Submission.lean#L72) · [Lean Pool #1554](https://github.com/LeanPool/lean-pool/blob/089fac56110ec66c4f789ef8e5fb7f6657aefb3d/LeanPool/LayerRelations/Submission.lean#L73) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L75)

```lean
theorem at_certificate_iff {Q B : Type} [Fintype Q] {k : ℕ} (φ : Q → List Q)
    (u : ∀ x, (φ x).length = k) (h : Q → B) (s P : ℕ) :
    (0 < P ∧ At φ h s = At φ h (s + P) ∧
      (1 ≤ s → At φ h (s - 1) ≠ At φ h (s - 1 + P)) ∧
      ∀ p : ℕ, Nat.Prime p → p ∣ P → At φ h s ≠ At φ h (s + P / p)) ↔
    (0 < P ∧ ∀ i e : ℕ, 0 < e → (At φ h i = At φ h (i + e) ↔ s ≤ i ∧ P ∣ e))
```

### T22 · Period costs and permutation columns for coded uniform substitutions

Count the distinct labelled equality relations on n letters induced by coding the substitution iterates, starting at depth zero. For a uniform substitution with a permutation column σ the least positive eventual period P divides the order of σ. Its totient cost is at most n-1 and the relation count R is at most max(1,n-2) binom(n,2) plus the order of σ. Here n-1 uses truncated subtraction. For every fixed positive integer m, R^m < 2^n for all sufficiently large n in this class. A separate conditional theorem gives the same asymptotic inequality given numerical block certificates for the least period. We prove three arithmetic lemmas including a dilation bound and the implication from certificates to cost.

[Mathematical argument](components/T22/README.md) · [Challenge](components/T22/LayerChallenge.lean) · [Proof entry](components/T22/LayerSolution.lean) · [Comparison targets](components/T22/comparator.json)

**`NP13.weight_dilate`** · [Original line 52](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/752829cd9c26cd2d26ca797dbad7e5b0ee9ed19b/results/layer-checkpoints/LayerChallenge.lean#L52) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L129)

```lean
theorem weight_dilate {a n : ℕ} (ha : 0 < a) (hn : 0 < n) :
    max 1 (weight (a*n)) ≤ a * max 1 (weight n)
```

**`NP13.weight_of_blocks`** · [Original line 55](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/752829cd9c26cd2d26ca797dbad7e5b0ee9ed19b/results/layer-checkpoints/LayerChallenge.lean#L55) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L134)

```lean
theorem weight_of_blocks {n P : ℕ} (cert : HasBlocks n P) : weight P ≤ n - 1
```

**`NP13.subexponential`** · [Original line 57](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/752829cd9c26cd2d26ca797dbad7e5b0ee9ed19b/results/layer-checkpoints/LayerChallenge.lean#L57) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L138)

```lean
theorem subexponential (m : ℕ) (hm : 0 < m) :
    ∃ n₀ : ℕ, ∀ n : ℕ, n₀ ≤ n → ∀ s N : ℕ, 0 < N →
      s ≤ max 1 (n-2) * n.choose 2 → weight N ≤ n-1 → (s+N)^m < 2^n
```

**`NP13.layer_subexp_of_blocks`** · [Original line 61](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/752829cd9c26cd2d26ca797dbad7e5b0ee9ed19b/results/layer-checkpoints/LayerChallenge.lean#L61) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L144)

```lean
theorem layer_subexp_of_blocks (m : ℕ) (hm : 0 < m) :
    ∃ n₀ : ℕ, ∀ (Q B : Type) [Fintype Q], n₀ ≤ Fintype.card Q →
      ∀ (k : ℕ) (φ : Q → List Q) (_ : ∀ x, (φ x).length = k) (h : Q → B),
      (∀ d, Least φ h d → HasBlocks (Fintype.card Q) d) →
        (R φ h)^m < 2^Fintype.card Q
```

**`NP13.permuted_period`** · [Original line 73](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/752829cd9c26cd2d26ca797dbad7e5b0ee9ed19b/results/layer-checkpoints/LayerChallenge.lean#L73) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L152)

```lean
theorem permuted_period (d : Fin k) (σ : Equiv.Perm Q)
    (col : IsColumn φ u d σ) (P : ℕ) (least : Least φ h P) :
    P ∣ orderOf σ ∧ weight P ≤ Fintype.card Q - 1
```

**`NP13.permuted_bound`** · [Original line 77](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/752829cd9c26cd2d26ca797dbad7e5b0ee9ed19b/results/layer-checkpoints/LayerChallenge.lean#L77) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L159)

```lean
theorem permuted_bound (d : Fin k) (σ : Equiv.Perm Q) (col : IsColumn φ u d σ) :
    R φ h ≤ max 1 (Fintype.card Q - 2) * (Fintype.card Q).choose 2 + orderOf σ
```

**`NP13.permuted_subexponential`** · [Original line 80](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/752829cd9c26cd2d26ca797dbad7e5b0ee9ed19b/results/layer-checkpoints/LayerChallenge.lean#L80) · [Lean Pool #1706](https://github.com/LeanPool/lean-pool/blob/7543caefc8a278ea40cdd9ba779141584cbcd1ee/LeanPool/LayerRelations/Submission.lean#L166)

```lean
theorem permuted_subexponential (m : ℕ) (hm : 0 < m) :
    ∃ n₀ : ℕ, ∀ (Q B : Type) [Fintype Q], n₀ ≤ Fintype.card Q →
      ∀ (k : ℕ) (φ : Q → List Q) (u : ∀ x, (φ x).length = k) (h : Q → B)
        (d : Fin k) (σ : Equiv.Perm Q), IsColumn φ u d σ →
          (R φ h)^m < 2^Fintype.card Q
```
