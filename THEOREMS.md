# Lean declarations and proof origins

Each source link is pinned to a commit. The excerpts are theorem declarations. Read the linked file for local notation, namespace parameters and definitions. The solution module in the comparison configuration can import the theorem from another file.

## [components/S12](components/S12/README.md)

### `Tests48.oneLabel`

[Challenge](https://github.com/Ranbaixin/three-weight-code-involutions/blob/65cef70985da4de3a410b1ee483a101c30137399/Challenge.lean#L8) · [Proof](https://github.com/Ranbaixin/three-weight-code-involutions/blob/65cef70985da4de3a410b1ee483a101c30137399/Solution.lean#L11) · Transitive axioms recorded in the source check are Classical.choice, Quot.sound, propext.

```lean
theorem oneLabel (C : Code) (a : C →+ ZMod 2) (d : Module.finrank (ZMod 2) C = 8)
    (h : AllowedWeights C) (ha : a ≠ 0) :
    pairs C 0 - 8 ≤ pairs C a ∧ pairs C a + pairs C 0 ≤ 16
```

### `Tests48.fourLabels`

[Challenge](https://github.com/Ranbaixin/three-weight-code-involutions/blob/65cef70985da4de3a410b1ee483a101c30137399/Challenge.lean#L12) · [Proof](https://github.com/Ranbaixin/three-weight-code-involutions/blob/65cef70985da4de3a410b1ee483a101c30137399/Solution.lean#L16) · Transitive axioms recorded in the source check are Classical.choice, Quot.sound, propext.

```lean
theorem fourLabels (C : Code) (a b : C →+ ZMod 2) (d : Module.finrank (ZMod 2) C = 8)
    (h : AllowedWeights C) (ha : a ≠ 0) (hb : b ≠ 0) (hne : a ≠ b) :
    pairs C 0 + pairs C a + pairs C b + pairs C (a + b) ≤ 25
```

### `Tests48.punctureTable`

[Challenge](https://github.com/Ranbaixin/three-weight-code-involutions/blob/65cef70985da4de3a410b1ee483a101c30137399/Challenge.lean#L16) · [Proof](https://github.com/Ranbaixin/three-weight-code-involutions/blob/65cef70985da4de3a410b1ee483a101c30137399/Solution.lean#L21) · Transitive axioms recorded in the source check are Classical.choice, Quot.sound, propext.

```lean
theorem punctureTable :
    (∀ z ≤ 3, IsGreatest {p : ℤ | admissible z p} 12) ∧
    IsGreatest {p : ℤ | admissible 4 p} 9 ∧ ¬ ∃ p : ℤ, admissible 5 p
```

## [components/S15](components/S15/README.md)

### `ThreeWeight.General.Clique32.constraints_iff`

[Challenge](https://github.com/Ranbaixin/three-weight-code-involutions/blob/1413dd346d0a31f045bc0fcfebb2364e8a7bd49c/Challenge.lean#L22) · [Proof](https://github.com/Ranbaixin/three-weight-code-involutions/blob/1413dd346d0a31f045bc0fcfebb2364e8a7bd49c/Clique32Exact.lean#L20) · Transitive axioms recorded in the source check are Classical.choice, Quot.sound, propext.

```lean
theorem constraints_iff {a b c d e : ℕ} :
    RowConstraints a b c d e ↔ (a, b, c, d, e) ∈ solutions
```

### `ThreeWeight.General.Clique32.twelve_distinct`

[Challenge](https://github.com/Ranbaixin/three-weight-code-involutions/blob/1413dd346d0a31f045bc0fcfebb2364e8a7bd49c/Challenge.lean#L25) · [Proof](https://github.com/Ranbaixin/three-weight-code-involutions/blob/1413dd346d0a31f045bc0fcfebb2364e8a7bd49c/Clique32Exact.lean#L29) · Transitive axioms recorded in the source check are none.

```lean
theorem twelve_distinct :
    solutions.length = 12 ∧ solutions.Nodup
```
