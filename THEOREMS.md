# Lean declarations and proof origins

Each source link is pinned to a commit. The excerpts are theorem declarations. Read the linked file for local notation, namespace parameters and definitions. The solution module in the comparison configuration can import the theorem from another file.

## [components/S1/guarded-layers](components/S1/guarded-layers/README.md)

### `Multinacci.CanonicalPoint.zero_positions`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4178ef9eae0beb69f9e52476352e61e7fea92537/guarded-layers/PointChallenge.lean#L55) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4178ef9eae0beb69f9e52476352e61e7fea92537/guarded-layers/Endpoint.lean#L56) · Transitive axioms recorded in the source check are Classical.choice, Quot.sound, propext.

```lean
theorem zero_positions (d s j : ℕ) (hd : 2 ≤ d)
    (lo : cut d j < s) (hi : s ≤ cut d (j+1))
    (n : ℕ) (m : Machine n)
    (ok : ∀ v, legal d 0 (true :: v) = true →
      observe m (true :: v) = shiftedBy d s (true :: v)) :
    ∃ u : List Bool, u.length = j ∧ legal d 0 u = true ∧
      value d u + s = cut d (j+1) ∧ 1 + (d-1)*(u.count false + 1) ≤ n
```

### `Multinacci.CanonicalPoint.cut_bound`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4178ef9eae0beb69f9e52476352e61e7fea92537/guarded-layers/PointChallenge.lean#L63) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4178ef9eae0beb69f9e52476352e61e7fea92537/guarded-layers/Endpoint.lean#L67) · Transitive axioms recorded in the source check are Classical.choice, Quot.sound, propext.

```lean
theorem cut_bound (d k : ℕ) (hd : 2 ≤ d) (n : ℕ) (m : Machine n)
    (ok : ∀ v, legal d 0 (true :: v) = true →
      observe m (true :: v) = shiftedBy d (cut d k) (true :: v)) :
    1 + (d-1)*k ≤ n
```

### `Multinacci.CanonicalPoint.zero_shift`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4178ef9eae0beb69f9e52476352e61e7fea92537/guarded-layers/PointChallenge.lean#L68) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4178ef9eae0beb69f9e52476352e61e7fea92537/guarded-layers/Endpoint.lean#L88) · Transitive axioms recorded in the source check are Classical.choice, Quot.sound, propext.

```lean
theorem zero_shift (d : ℕ) (hd : 2 ≤ d) (n : ℕ) (m : Machine n)
    (ok : ∀ v, legal d 0 (true :: v) = true →
      observe m (true :: v) = shiftedBy d 0 (true :: v)) :
    d ≤ n
```

### `Multinacci.CanonicalPoint.positive_endpoint`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4178ef9eae0beb69f9e52476352e61e7fea92537/guarded-layers/PointChallenge.lean#L73) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4178ef9eae0beb69f9e52476352e61e7fea92537/guarded-layers/Endpoint.lean#L147) · Transitive axioms recorded in the source check are Classical.choice, Quot.sound, propext.

```lean
theorem positive_endpoint (d s k : ℕ) (hd : 2 ≤ d) (hs : cut d k ≤ s)
    (n : ℕ) (m : Machine n)
    (ok : ∀ v, legal d 0 (true :: v) = true →
      observe m (true :: v) = shiftedBy d s (true :: v)) :
    d + (d-1)*(k+1) ≤ d*n
```

## [components/S1/cycle-flag](components/S1/cycle-flag/README.md)

### `NP13.cycle_flag`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4178ef9eae0beb69f9e52476352e61e7fea92537/cycle-flag/FlagChallenge.lean#L11) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4178ef9eae0beb69f9e52476352e61e7fea92537/cycle-flag/CycleFlag.lean#L10) · Transitive axioms recorded in the source check are Classical.choice, Quot.sound, propext.

```lean
theorem cycle_flag (T : V →ₗ[ℚ] V) (U F : ℕ → Submodule ℚ V)
    {D a b r : ℕ} (hD : 0 < D) (per : ∀ j, U (j+D) = U j)
    (base : F 0 ≤ ⨅ j, U j) (top : (⨆ j, U j) ≤ F r)
    (shift : ∀ j x, x ∈ U j → T x ∈ U (j+1))
    (stable : ∀ i x, x ∈ F i → T x ∈ F i)
    (drop : ∀ i, i < r → ∀ x, x ∈ F (i+1) → T (T x) - T x ∈ F i)
    (hb : 0 < b) (cycle : ∀ x, T^[a+b] x = T^[a] x) (x : V) (hx : x ∈ ⨆ j, U j) :
    T^[a] x ∈ ⨅ j, U j
```

## [components/S2/residuals](components/S2/residuals/README.md)

### `PartialObservation.one_sink`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/residuals/Challenge.lean#L15) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/residuals/DeadResidual.lean#L15) · Transitive axioms recorded in the source check are Classical.choice, Quot.sound, propext.

```lean
theorem one_sink (closed : ∀ u v, f u = none → f (u ++ v) = none)
    (miss : ∃ u, f u = none) [Fintype (Total f)] [Fintype (Live f)] :
    Fintype.card (Total f) = Fintype.card (Live f) + 1
```

## [components/S2/shift-bounds](components/S2/shift-bounds/README.md)

### `Tribonacci.Growth.step`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/Challenge.lean#L16) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/TribonacciCap.lean#L3) · Transitive axioms recorded in the source check are Quot.sound, propext.

```lean
theorem step (n : ℕ) : n < 2 * ((n - 3) / 2) + 5
```

### `Tribonacci.Growth.cap`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/Challenge.lean#L18) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/TribonacciCap.lean#L5) · Transitive axioms recorded in the source check are Classical.choice, Quot.sound, propext.

```lean
theorem cap (s n : ℕ) (m : Machine n) (ok : ∀ w, observe m w = shiftedBy s w) :
    s ≤ cut ((n-3)/2) ∧ s < 2^((n-3)/2)
```

### `Multinacci.step`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/Challenge.lean#L24) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/MultinacciCap.lean#L3) · Transitive axioms recorded in the source check are Quot.sound, propext.

```lean
theorem step (n d q : ℕ) (h : n - d < q) : n < d + q
```

### `Multinacci.cap`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/Challenge.lean#L26) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/MultinacciCap.lean#L5) · Transitive axioms recorded in the source check are Classical.choice, Quot.sound, propext.

```lean
theorem cap (d s n : ℕ) (hd : 2 ≤ d) (m : Machine n)
    (ok : ∀ w, observe m w = shiftedBy d s w) :
    s ≤ cut d ((n-d)/(d-1)) ∧ s < 2^((n-d)/(d-1))
```

### `ceilOffset`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/OffsetGoal.lean#L4) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/Offset.lean#L1) · Transitive axioms recorded in the source check are Quot.sound, propext.

```lean
theorem ceilOffset (b c : Nat) : (∀ n : Nat, n < 2 * ((n - b) / 2) + c) ↔ b + 2 ≤ c
```

### `OffsetGeneral.step`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/Challenge.lean#L33) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/OffsetGeneral.lean#L3) · Transitive axioms recorded in the source check are Quot.sound, propext.

```lean
theorem step (a b c : ℕ) (ha : 0 < a) (h : b + (a - 1) < c) :
    b + a ≤ c
```

### `OffsetGeneral.cap`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/Challenge.lean#L36) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/OffsetGeneral.lean#L6) · Transitive axioms recorded in the source check are Quot.sound, propext.

```lean
theorem cap (a b c : ℕ) (ha : 0 < a) :
    (∀ n : ℕ, n < a * ((n - b) / a) + c) ↔ b + a ≤ c
```

### `sharpSubtraction`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/Challenge.lean#L41) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/Bridge.lean#L8) · Transitive axioms recorded in the source check are Classical.choice, Quot.sound, propext.

```lean
theorem sharpSubtraction (d b : ℕ) (hd : 2 ≤ d) :
    (∀ n : ℕ, n < (d-1) * ((n-b)/(d-1)) + (d+(d-1))) ↔ b ≤ d
```

### `triThreshold`

[Challenge](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/Challenge.lean#L44) · [Proof](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds/Bridge.lean#L13) · Transitive axioms recorded in the source check are Classical.choice, Quot.sound, propext.

```lean
theorem triThreshold (b : Nat) :
    (∀ n : Nat, n < 2 * ((n - b) / 2) + 5) ↔ b ≤ 3
```
