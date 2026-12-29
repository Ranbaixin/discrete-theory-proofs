# Compared declarations

Each block reproduces a signature from the independent challenge. Read the linked challenge for its definitions, imports, namespaces, local notation, variables and instances. The declarations are excerpts. Build the solution module to check the proofs.

Overlapping results, auxiliary declarations and specializations can occur in multiple targets. Counts here describe comparisons only.

### B18 · Four equivalence classes of extremal binary three-weight codes of length 32

Binary linear codes of length 32 with all nonzero weights in {12,16,20} have dimension at most ten. At dimension ten there are precisely four classes under permutations of all 32 positions. The class of the extension by the all-ones word and the number of zero positions together form a complete invariant. Each optimal parent contains 1024 complements in two orbits of sizes 992 and 32. The solution also classifies binary [32,11] codes of minimum distance at least twelve under that hypothesis alone, proves optimality and determines automorphism orders and labelled counts. It includes a general square bound with an equality criterion and a sharp dimension bound of nine in length 19 at minimum distance at least six.

[Mathematical argument](components/B18/README.md) · [Challenge](components/B18/AllChallenge.lean) · [Proof entry](components/B18/Complete32.lean) · [Comparison targets](components/B18/comparator.json)

**`ThreeWeight.General.square_bound`** · [Original line 29](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L29) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L44) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L48) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L52)

```lean
theorem square_bound (C : Space n) (hn : 2 < n)
    (hw : ∀ w : C, w ≠ 0 →
      (n : ℤ) - 2 * wt w.val = 0 ∨ ((n : ℤ) - 2 * wt w.val)^2 = 2 * n) :
    2 ^ Module.finrank (ZMod 2) C ≤ n ^ 2 ∧
      (2 ^ Module.finrank (ZMod 2) C = n ^ 2 ↔ PairSumsDistinct C)
```

**`ThreeWeight.General.length32_pair_criterion`** · [Original line 35](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L35) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L51) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L55) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L59)

```lean
theorem length32_pair_criterion (C : Space 32)
    (hw : ∀ w : C, w ≠ 0 → wt w.val = 12 ∨ wt w.val = 16 ∨ wt w.val = 20) :
    Module.finrank (ZMod 2) C = 10 ↔ PairSumsDistinct C
```

**`ThreeWeight.General.Sharp32.optimal`** · [Original line 51](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L51) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L56) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L60) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L64)

```lean
theorem optimal :
    (∀ C : Space 32, Allowed C → Module.finrank (ZMod 2) C ≤ 10) ∧
    ∃ C : Space 32, Allowed C ∧ Module.finrank (ZMod 2) C = 10 ∧
      Projective C ∧ AllThree C
```

**`ThreeWeight.General.Sharp32.spectrum`** · [Original line 97](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L97) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L62) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L66) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L70)

```lean
theorem spectrum (C : Space 32) (hw : Allowed C) (hk : Module.finrank (ZMod 2) C = 10) :
    Realizes C 0 246 527 250 ∨ Realizes C 1 310 527 186
```

**`ThreeWeight.General.Sharp32.extension_spec`** · [Original line 100](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L100) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L67) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L71) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L75)

```lean
theorem extension_spec (C : Space 32) (hw : Allowed C) (hk : Module.finrank (ZMod 2) C = 10) :
    ExtendedAllowed (extension C) ∧ Module.finrank (ZMod 2) (extension C) = 11
```

**`ThreeWeight.General.Sharp32.selfComplementary`** · [Original line 103](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L103) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L73) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L77) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L81)

```lean
theorem selfComplementary (D : Space 32) (hd : ExtendedAllowed D)
    (hk : Module.finrank (ZMod 2) D = 11) : ComplementCounts D
```

**`ThreeWeight.General.Sharp32.extended_spectrum`** · [Original line 106](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L106) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L78) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L82) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L86)

```lean
theorem extended_spectrum (D : Space 32) (hd : ExtendedAllowed D)
    (hk : Module.finrank (ZMod 2) D = 11) : ExtendedSpectrum D
```

**`ThreeWeight.General.Sharp32.complement_iff`** · [Original line 109](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L109) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L83) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L87) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L91)

```lean
theorem complement_iff (D : Space 32) (hd : ExtendedAllowed D)
    (hk : Module.finrank (ZMod 2) D = 11) (E : Space 32) :
    IsComplement D E ↔ E ≤ D ∧ Allowed E ∧ Module.finrank (ZMod 2) E = 10
```

**`ThreeWeight.General.Sharp32.two_parents`** · [Original line 113](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L113) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L89) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L93) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L97)

```lean
theorem two_parents :
    ∃ D D' : Space 32, ExtendedAllowed D ∧ Module.finrank (ZMod 2) D = 11 ∧
    ExtendedAllowed D' ∧ Module.finrank (ZMod 2) D' = 11 ∧ ¬ Equivalent D D' ∧
    ∀ E : Space 32, ExtendedAllowed E → Module.finrank (ZMod 2) E = 11 →
      Equivalent E D ∨ Equivalent E D'
```

**`ThreeWeight.General.Sharp32.equivalence_criterion`** · [Original line 119](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L119) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L96) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L100) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L104)

```lean
theorem equivalence_criterion (C E : Space 32)
    (hc : Allowed C) (_kc : Module.finrank (ZMod 2) C = 10)
    (he : Allowed E) (ke : Module.finrank (ZMod 2) E = 10) :
    Equivalent C E ↔ Equivalent (extension C) (extension E) ∧ zeros C = zeros E
```

**`ThreeWeight.General.Sharp32.four_classes`** · [Original line 124](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L124) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L103) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L107) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L111)

```lean
theorem four_classes :
    ∃ R : Fin 4 → Space 32,
      (∀ i, Allowed (R i) ∧ Module.finrank (ZMod 2) (R i) = 10 ∧ zeros (R i) = i.val % 2) ∧
      (∀ i j, Equivalent (R i) (R j) → i = j) ∧
      ∀ C : Space 32, Allowed C → Module.finrank (ZMod 2) C = 10 →
        ∃! i, Equivalent C (R i)
```

**`ThreeWeight.General.Sharp32.class_size`** · [Original line 131](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L131) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L112) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L116) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L120)

```lean
theorem class_size (D : Space 32) (hd : ExtendedAllowed D)
    (hk : Module.finrank (ZMod 2) D = 11) (C : Space 32) (hc : IsComplement D C) :
    Nat.card {E : Space 32 // IsComplement D E ∧ Equivalent E C} =
      if zeros C = 0 then 992 else 32
```

**`ThreeWeight.General.Parent32.short_optimal`** · [Original line 142](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L142) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L119) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L123) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L127)

```lean
theorem short_optimal :
    (∀ C : Space 19, (∀ x : C, x ≠ 0 → 6 ≤ wt x.val) →
      Module.finrank (ZMod 2) C ≤ 9) ∧
    ∃ C : Space 19, (∀ x : C, x ≠ 0 → 6 ≤ wt x.val) ∧
      Module.finrank (ZMod 2) C = 9 ∧ (∃ x : C, wt x.val = 6)
```

**`ThreeWeight.General.Parent32.forced`** · [Original line 148](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L148) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L126) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L130) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L134)

```lean
theorem forced (D : Space 32) (hd : ∀ x : D, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) D = 11) :
    ExtendedAllowed D
```

**`ThreeWeight.General.Parent32.optimal_parents`** · [Original line 152](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L152) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L131) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L135) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L139)

```lean
theorem optimal_parents :
    (∀ D : Space 32, (∀ x : D, x ≠ 0 → 12 ≤ wt x.val) →
      Module.finrank (ZMod 2) D ≤ 11) ∧
    ∃ R : Fin 2 → Space 32,
      (∀ i, (∀ x : R i, x ≠ 0 → 12 ≤ wt x.val) ∧
        Module.finrank (ZMod 2) (R i) = 11 ∧ (∃ x : R i, wt x.val = 12)) ∧
      (∀ i j, Equivalent (R i) (R j) → i = j) ∧
      ∀ D : Space 32, (∀ x : D, x ≠ 0 → 12 ≤ wt x.val) →
        Module.finrank (ZMod 2) D = 11 → ∃! i, Equivalent D (R i)
```

**`ThreeWeight.General.Group32.parent_automorphisms`** · [Original line 174](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L174) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L142) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L146) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L150)

```lean
theorem parent_automorphisms (D : Space 32)
    (hd : ∀ x : D, x ≠ 0 → 12 ≤ wt x.val) (hk : Module.finrank (ZMod 2) D = 11) :
    order D = 4960
```

**`ThreeWeight.General.Group32.complement_automorphisms`** · [Original line 178](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L178) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L147) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L151) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L155)

```lean
theorem complement_automorphisms (C : Space 32) (hc : Allowed C)
    (hk : Module.finrank (ZMod 2) C = 10) :
    order C = if zeros C = 0 then 5 else 155
```

**`ThreeWeight.General.Group32.parent_count`** · [Original line 182](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L182) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L152) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L156) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L160)

```lean
theorem parent_count :
    Nat.card {D : Space 32 // (∀ x : D, x ≠ 0 → 12 ≤ wt x.val) ∧
      Module.finrank (ZMod 2) D = 11} * 4960 = 2 * Nat.factorial 32
```

**`ThreeWeight.General.Group32.complement_count`** · [Original line 186](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L186) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L157) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L161) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L165)

```lean
theorem complement_count (z : Fin 2) :
    Nat.card {C : Space 32 // Allowed C ∧ Module.finrank (ZMod 2) C = 10 ∧ zeros C = z.val} *
      (if z.val = 0 then 5 else 155) = 2 * Nat.factorial 32
```

**`ThreeWeight.General.Group32.same_group`** · [Original line 190](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32/AllChallenge.lean#L190) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L164) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L168) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L172)

```lean
theorem same_group :
    ∃ D E : Space 32,
      (∀ x : D, x ≠ 0 → 12 ≤ wt x.val) ∧ Module.finrank (ZMod 2) D = 11 ∧
      (∀ x : E, x ≠ 0 → 12 ≤ wt x.val) ∧ Module.finrank (ZMod 2) E = 11 ∧
      ¬ Equivalent D E ∧
      ∀ p : Equiv.Perm (Fin 32),
        (∀ w : Fin 32 → ZMod 2, w ∈ D ↔ (fun i => w (p i)) ∈ D) ↔
        (∀ w : Fin 32 → ZMod 2, w ∈ E ↔ (fun i => w (p i)) ∈ E)
```

### B19 · Optimal binary linear codes of length 31, their extensions and duals

Binary linear codes of length 31 and minimum distance at least twelve have dimension at most ten. There are two classes attaining ten and twelve labelled cyclic codes among the optima. Each optimum has a unique extension at a specified new zero position to a dimension-eleven parent of distance at least twelve. We prove the weight restrictions, class sizes, automorphism orders, covering radius eleven and the description of the deepest coset. For the duals of the optima in lengths 31 and 32 we determine the full spectra, the designs of minimum supports and the covering radii three and four.

[Mathematical argument](components/B19/README.md) · [Challenge](components/B19/ShortChallenge.lean) · [Proof entry](components/B19/ShortSolution.lean) · [Comparison targets](components/B19/comparator.json)

**`ThreeWeight.General.Base31.forced`** · [Original line 31](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L31) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L174) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L178) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L182)

```lean
theorem forced (C : Space 31) (hd : ∀ x : C, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) C = 10) :
    ∀ x : C, x ≠ 0 → wt x.val = 12 ∨ wt x.val = 16 ∨ wt x.val = 20
```

**`ThreeWeight.General.Distance31.optimal`** · [Original line 88](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L88) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L179) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L183) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L187)

```lean
theorem optimal :
    (∀ C : Space 31, far C → Module.finrank (ZMod 2) C ≤ 10) ∧
    ∃ R : Fin 2 → Space 31,
      (∀ i, far (R i) ∧ Module.finrank (ZMod 2) (R i) = 10 ∧
        countAt31 (R i) 12 = 310 ∧ countAt31 (R i) 16 = 527 ∧ countAt31 (R i) 20 = 186) ∧
      (∀ i j, Equivalent31 (R i) (R j) → i = j) ∧
      ∀ C : Space 31, far C → Module.finrank (ZMod 2) C = 10 →
        ∃! i, Equivalent31 C (R i)
```

**`ThreeWeight.General.Distance31.profile`** · [Original line 97](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L97) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L190) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L194) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L198)

```lean
theorem profile (C : Space 31) (hd : far C) (hk : Module.finrank (ZMod 2) C = 10) :
    countAt31 C 12 = 310 ∧ countAt31 C 16 = 527 ∧ countAt31 C 20 = 186 ∧
    (∀ i : Fin 31, ∃ x : C, x.val i ≠ 0) ∧
    (∀ i j : Fin 31, i ≠ j → ∃ x : C, x.val i ≠ x.val j)
```

**`ThreeWeight.General.Distance31.parent_iff`** · [Original line 102](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L102) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L197) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L201) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L205)

```lean
theorem parent_iff (C D : Space 31)
    (hc : far C) (kc : Module.finrank (ZMod 2) C = 10)
    (hd : far D) (kd : Module.finrank (ZMod 2) D = 10) :
    Equivalent31 C D ↔ Equivalent (extension (pad C)) (extension (pad D))
```

**`ThreeWeight.General.Distance31.unique_extension`** · [Original line 107](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L107) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L204) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L208) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L212)

```lean
theorem unique_extension (C : Space 31) (hd : far C)
    (hk : Module.finrank (ZMod 2) C = 10) :
    ∃! D : Space 32, far D ∧ Module.finrank (ZMod 2) D = 11 ∧ pad C ≤ D
```

**`ThreeWeight.General.Distance31.labelled_bijection`** · [Original line 111](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L111) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L209) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L213) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L217)

```lean
theorem labelled_bijection :
    ∃ e : {C : Space 31 // far C ∧ Module.finrank (ZMod 2) C = 10} ≃
      {D : Space 32 // far D ∧ Module.finrank (ZMod 2) D = 11},
      (∀ C, (e C).val = extension (pad C.val)) ∧
      (∀ D, (e.symm D).val = shorten D.val)
```

**`ThreeWeight.General.Distance31.symmetry`** · [Original line 117](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L117) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L216) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L220) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L224)

```lean
theorem symmetry (C : Space 31) (hd : far C) (hk : Module.finrank (ZMod 2) C = 10) :
    order31 C = 155 ∧ ∃ p : Equiv.Perm (Fin 31),
      (∀ w : Fin 31 → ZMod 2, w ∈ C ↔ (fun i => w (p i)) ∈ C) ∧
      orderOf p = 31 ∧ p.IsCycle ∧
      ∀ i j : Fin 31, ∃ k : ℕ, k < 31 ∧ (p ^ k) i = j
```

**`ThreeWeight.General.Distance31.cyclic_classes`** · [Original line 123](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L123) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L224) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L228) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L232)

```lean
theorem cyclic_classes :
    ∃ R : Fin 2 → Space 31,
      (∀ i, far (R i) ∧ Module.finrank (ZMod 2) (R i) = 10 ∧ Cyclic31 (R i)) ∧
      (∀ i j, Equivalent31 (R i) (R j) → i = j) ∧
      ∀ C : Space 31, far C → Module.finrank (ZMod 2) C = 10 →
        ∃! i, Equivalent31 C (R i)
```

**`ThreeWeight.General.Distance31.labelled_per_class`** · [Original line 130](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L130) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L232) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L236) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L240)

```lean
theorem labelled_per_class (C : Space 31) (hd : far C)
    (hk : Module.finrank (ZMod 2) C = 10) :
    Nat.card {D : Space 31 // Equivalent31 C D} * 155 = Nat.factorial 31
```

**`ThreeWeight.General.Distance31.labelled_count`** · [Original line 134](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L134) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L237) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L241) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L245)

```lean
theorem labelled_count :
    Nat.card {C : Space 31 // far C ∧ Module.finrank (ZMod 2) C = 10} * 155 =
      2 * Nat.factorial 31
```

**`ThreeWeight.General.CyclicMass.per_class`** · [Original line 142](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L142) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L242) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L246) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L250)

```lean
theorem per_class (C : Space 31) (hd : far C) (hk : Module.finrank (ZMod 2) C = 10) :
    Nat.card {D : Space 31 // Equivalent31 C D ∧ Cyclic31 D} = 6
```

**`ThreeWeight.General.CyclicMass.all_cyclic`** · [Original line 145](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L145) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L247) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L251) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L255)

```lean
theorem all_cyclic :
    Nat.card {C : Space 31 // far C ∧ Module.finrank (ZMod 2) C = 10 ∧ Cyclic31 C} = 12
```

**`ThreeWeight.General.Distance31.radius`** · [Original line 162](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L162) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L252) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L256) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L260)

```lean
theorem radius :
    (∀ y : Word, ∃ x : C, wt (x.val + y) ≤ 11) ∧
    (∃ y : Word, ∀ x : C, 11 ≤ wt (x.val + y))
```

**`ThreeWeight.General.Distance31.deepest_iff`** · [Original line 167](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L167) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L258) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L262) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L266)

```lean
theorem deepest_iff (y : Word) :
    (∀ x : C, 11 ≤ wt (x.val + y)) ↔ anti y ∈ C
```

**`ThreeWeight.General.Distance31.outer_distances`** · [Original line 170](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L170) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L264) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L268) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L272)

```lean
theorem outer_distances (C : Space 31) (hd : far C) (hk : Module.finrank (ZMod 2) C = 10)
    (y : Word) (hy : ∀ x : C, 11 ≤ wt (x.val + y)) :
    neighbours C y 11 = 186 ∧ neighbours C y 15 = 527 ∧
      neighbours C y 19 = 310 ∧ neighbours C y 31 = 1
```

**`ThreeWeight.General.Distance31.farthest_count`** · [Original line 176](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L176) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L271) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L275) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L279)

```lean
theorem farthest_count :
    Nat.card {y : Word // ∀ x : C, 11 ≤ wt (x.val + y)} = 1024
```

**`ThreeWeight.General.BinaryDual.macWilliams`** · [Original line 219](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L219) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L276) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L280) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L284)

```lean
theorem macWilliams (C : Space n) [Fintype C] (k : ℕ) :
    (∑ x : C, kraw n (wt x.val) k) =
      (2 : ℤ)^Module.finrank (ZMod 2) C * weightCount (dual C) k
```

**`ThreeWeight.General.BinaryDual.spectrum31`** · [Original line 223](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L223) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L282) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L286) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L290)

```lean
theorem spectrum31 (C : Space 31) (hd : ∀ x : C, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) C = 10) (k : ℕ) :
    weightCount (dual C) k = profile31.getD k 0
```

**`ThreeWeight.General.BinaryDual.spectrum32`** · [Original line 227](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L227) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L288) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L292) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L296)

```lean
theorem spectrum32 (C : Space 32) (hd : ∀ x : C, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) C = 11) (k : ℕ) :
    weightCount (dual C) k = profile32.getD k 0
```

**`ThreeWeight.General.BinaryDual.dual31`** · [Original line 231](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L231) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L294) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L298) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L302)

```lean
theorem dual31 (C : Space 31) (hd : ∀ x : C, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) C = 10) :
    (∀ x : dual C, x ≠ 0 → 5 ≤ wt x.val) ∧
    (∃ x : dual C, wt x.val = 5) ∧ weightCount (dual C) 5 = 186
```

**`ThreeWeight.General.BinaryDual.dual32`** · [Original line 236](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L236) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L301) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L305) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L309)

```lean
theorem dual32 (C : Space 32) (hd : ∀ x : C, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) C = 11) :
    (∀ x : dual C, x ≠ 0 → 6 ≤ wt x.val) ∧
    (∃ x : dual C, wt x.val = 6) ∧ weightCount (dual C) 6 = 992
```

**`ThreeWeight.General.BinaryDual.design31`** · [Original line 241](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L241) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L308) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L312) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L316)

```lean
theorem design31 (C : Space 31) (hd : ∀ x : C, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) C = 10) (T : Finset (Fin 31)) (ht : T.card = 2) :
    (blocksThrough C 5 T).card = 4
```

**`ThreeWeight.General.BinaryDual.design32`** · [Original line 245](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L245) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L314) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L318) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L322)

```lean
theorem design32 (C : Space 32) (hd : ∀ x : C, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) C = 11) (T : Finset (Fin 32)) (ht : T.card = 3) :
    (blocksThrough C 6 T).card = 4
```

**`ThreeWeight.General.BinaryDual.hamming`** · [Original line 253](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L253) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L320) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L324) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L328)

```lean
theorem hamming (x y : Fin n → ZMod 2) :
    wt (x + y) = (univ.filter fun i => x i ≠ y i).card
```

**`ThreeWeight.General.BinaryDual.packing31`** · [Original line 256](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L256) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L325) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L329) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L333)

```lean
theorem packing31 (C : Space 31) (hd : ∀ x : C, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) C = 10) (y : Fin 31 → ZMod 2) :
    let N := neighbours (dual C) y
    N 3 + N 2 + 5 * N 1 + 5 * N 0 = 5
```

**`ThreeWeight.General.BinaryDual.packing32`** · [Original line 261](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L261) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L332) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L336) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L340)

```lean
theorem packing32 (C : Space 32) (hd : ∀ x : C, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) C = 11) (y : Fin 32 → ZMod 2) :
    let N := neighbours (dual C) y
    N 4 + 8 * N 3 + 10 * N 2 + 40 * N 1 + 40 * N 0 = 40
```

**`ThreeWeight.General.BinaryDual.radius31`** · [Original line 266](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L266) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L339) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L343) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L347)

```lean
theorem radius31 (C : Space 31) (hd : ∀ x : C, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) C = 10) :
    (∀ y : Fin 31 → ZMod 2, ∃ x : dual C, wt (x.val + y) ≤ 3) ∧
    (∃ y : Fin 31 → ZMod 2, ∀ x : dual C, 3 ≤ wt (x.val + y)) ∧
    (∀ y : Fin 31 → ZMod 2, (∀ x : dual C, 3 ≤ wt (x.val + y)) →
      neighbours (dual C) y 3 = 5)
```

**`ThreeWeight.General.BinaryDual.radius32`** · [Original line 273](https://github.com/Ranbaixin/three-weight-code-involutions/blob/70b018a91c5991613918af09e6b358010a866490/results/short31/ShortChallenge.lean#L273) · [Lean Pool #1529](https://github.com/LeanPool/lean-pool/blob/eed2f92e0674e982417f2b9ef56bad947f2a3654/LeanPool/ShortBinaryCodes/Submission.lean#L347) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L351) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L355)

```lean
theorem radius32 (C : Space 32) (hd : ∀ x : C, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) C = 11) :
    (∀ y : Fin 32 → ZMod 2, ∃ x : dual C, wt (x.val + y) ≤ 4) ∧
    (∃ y : Fin 32 → ZMod 2, ∀ x : dual C, 4 ≤ wt (x.val + y)) ∧
    (∀ y : Fin 32 → ZMod 2, (∀ x : dual C, 4 ≤ wt (x.val + y)) →
      neighbours (dual C) y 4 = 40)
```

### B20R2 · Extendible binary codes of length 32, their covering layers and their parents

Every binary linear code of length 32, dimension ten and minimum distance at least 12 has covering radius at most 12. Equality holds exactly when an eleven-dimensional code of minimum distance at least 12 contains it on the same coordinates. The number of four-sets meeting every weight-20 support distinguishes the nine equality classes. Equal weight enumerators need not imply equal extendibility. We count labelled parents and determine the distance layers. In each parent, the minimum-weight supports form a 3-(32,12,22) design. Each block meets 60, 255 and 180 other blocks in 2, 4 and 6 points, respectively. Each labelled parent intersects 496 other parents of its own permutation type and 31 of the other type in dimension ten.

[Mathematical argument](components/B20R2/README.md) · [Challenge](components/B20R2/LayersChallenge.lean) · [Proof entry](components/B20R2/LayersSolution.lean) · [Comparison targets](components/B20R2/comparator.json)

**`ThreeWeight.Layers.Design32.point_design`** · [Original line 76](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L76) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L366)

```lean
theorem point_design (D : Space 32) (hd : ∀ x : D, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) D = 11) (i : Fin 32) :
    Nat.card {x : D // wt x.val = 12 ∧ i ∈ supp x.val} = 186
```

**`ThreeWeight.Layers.Design32.pair_design`** · [Original line 80](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L80) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L372)

```lean
theorem pair_design (D : Space 32) (hd : ∀ x : D, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) D = 11) (i j : Fin 32) (hij : i ≠ j) :
    Nat.card {x : D // wt x.val = 12 ∧ i ∈ supp x.val ∧ j ∈ supp x.val} = 66
```

**`ThreeWeight.Layers.Design32.triple_design`** · [Original line 84](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L84) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L379)

```lean
theorem triple_design (D : Space 32) (hd : ∀ x : D, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) D = 11) (i j k : Fin 32)
    (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    Nat.card {x : D // wt x.val = 12 ∧ i ∈ supp x.val ∧
      j ∈ supp x.val ∧ k ∈ supp x.val} = 22
```

**`ThreeWeight.Layers.Design32.intersection_numbers`** · [Original line 90](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L90) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L387)

```lean
theorem intersection_numbers (D : Space 32)
    (hd : ∀ x : D, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) D = 11) (a : D) (ha : wt a.val = 12) :
    Nat.card {b : D // wt b.val = 12 ∧ (supp a.val ∩ supp b.val).card = 2} = 60 ∧
    Nat.card {b : D // wt b.val = 12 ∧ (supp a.val ∩ supp b.val).card = 4} = 255 ∧
    Nat.card {b : D // wt b.val = 12 ∧ (supp a.val ∩ supp b.val).card = 6} = 180
```

**`ThreeWeight.Layers.Design32.split12_count`** · [Original line 97](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L97) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L398)

```lean
theorem split12_count (D : Space 32)
    (hd : ∀ x : D, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) D = 11) (w : D) (hw : wt w.val = 12) :
    Nat.card {x : D // wt x.val = 12 ∧ wt (x.val + w.val) = 12} = 180
```

**`ThreeWeight.Layers.Design32.split16_count`** · [Original line 102](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L102) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L404)

```lean
theorem split16_count (D : Space 32)
    (hd : ∀ x : D, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) D = 11) (w : D) (hw : wt w.val = 16) :
    Nat.card {x : D // wt x.val = 12 ∧ wt (x.val + w.val) = 12} = 120
```

**`ThreeWeight.Layers.Design32.split20_count`** · [Original line 107](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L107) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L410)

```lean
theorem split20_count (D : Space 32)
    (hd : ∀ x : D, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) D = 11) (w : D) (hw : wt w.val = 20) :
    Nat.card {x : D // wt x.val = 12 ∧ wt (x.val + w.val) = 12} = 60
```

**`ThreeWeight.Layers.Design32.span_minimum`** · [Original line 112](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L112) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L416)

```lean
theorem span_minimum (D : Space 32) (hd : ∀ x : D, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) D = 11) :
    Submodule.span (ZMod 2) {w : W | w ∈ D ∧ wt w = 12} = D
```

**`ThreeWeight.Layers.Mass32.nearest_counts`** · [Original line 133](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L133) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L422)

```lean
theorem nearest_counts (D : Space 32) (hd : ∀ x : D, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) D = 11) :
    Nat.card {y : W // multi D y = 1} = 492528 * 2048 ∧
    Nat.card {y : W // multi D y = 2} = 184512 * 2048 ∧
    Nat.card {y : W // multi D y = 3} = 14880 * 2048
```

**`ThreeWeight.Layers.Odd32.all_odd`** · [Original line 144](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L144) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L430)

```lean
theorem all_odd (D : Space 32) (hd : ∀ x : D, x ≠ 0 → 12 ≤ wt x.val)
    (hk : Module.finrank (ZMod 2) D = 11) : OddBound D
```

**`ThreeWeight.Layers.Deep32.distribution`** · [Original line 152](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L152) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L436)

```lean
theorem distribution (D : Space 32) (hd : far D) (hk : Module.finrank (ZMod 2) D = 11) :
    (∀ y : W, ∃ x : D, wt (x.val + y) ≤ 8) ∧
    (∃ y : W, ∀ x : D, 8 ≤ wt (x.val + y)) ∧
    (∀ j : ℕ, Nat.card {y : W // layer D y j} = profile.getD j 0 * 2048)
```

**`ThreeWeight.Layers.Deep32.quotient_counts`** · [Original line 157](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L157) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L444)

```lean
theorem quotient_counts (D : Space 32) (hd : far D)
    (hk : Module.finrank (ZMod 2) D = 11) (j : ℕ) :
    Nat.card {s : W ⧸ D // ∃ y : W, D.mkQ y = s ∧ layer D y j} =
      [1,32,496,4960,35960,201376,691920,842208,320199].getD j 0
```

**`ThreeWeight.Layers.Deep32.deepest`** · [Original line 162](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L162) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L452)

```lean
theorem deepest (C : Space 32) (hw : Allowed C) (hk : Module.finrank (ZMod 2) C = 10) :
    (∀ y : W, ∃ x : C, wt (x.val + y) ≤ 12) ∧
    (∀ x : C, 12 ≤ wt (x.val + ones)) ∧
    (∀ y : W, (∀ x : C, 12 ≤ wt (x.val + y)) ↔ y + ones ∈ C)
```

**`ThreeWeight.Layers.Deep32.deepest_count`** · [Original line 167](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L167) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L459)

```lean
theorem deepest_count (C : Space 32) (hw : Allowed C) (hk : Module.finrank (ZMod 2) C = 10) :
    Nat.card {y : W // layer C y 12} = 1024 ∧
    Nat.card {s : W ⧸ C // ∃ y : W, C.mkQ y = s ∧ layer C y 12} = 1
```

**`ThreeWeight.Layers.Hit32.joint_count`** · [Original line 182](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L182) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L466)

```lean
theorem joint_count (C : Space 32) (hw : Allowed C) (hk : Module.finrank (ZMod 2) C = 10) :
    Nat.card {q : W ⧸ C // ∃ y : W, C.mkQ y = q ∧ layer C y 4 ∧ layer C (y + ones) 10} =
      transversals C
```

**`ThreeWeight.Layers.Hit32.complete`** · [Original line 186](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L186) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L473)

```lean
theorem complete {C E : Space 32} (hc : Allowed C) (kc : Module.finrank (ZMod 2) C = 10)
    (he : Allowed E) (ke : Module.finrank (ZMod 2) E = 10) :
    Equivalent C E ↔ transversals C = transversals E
```

**`ThreeWeight.Layers.Hit32.spectrum`** · [Original line 190](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L190) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L480)

```lean
theorem spectrum (t : ℕ) :
    (∃ C : Space 32, Allowed C ∧ Module.finrank (ZMod 2) C = 10 ∧ transversals C = t) ↔
    t = 230 ∨ t = 305 ∨ t = 930 ∨ t = 1085
```

**`ThreeWeight.Layers.Hit32.zero_criterion`** · [Original line 194](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L194) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L487)

```lean
theorem zero_criterion (C : Space 32) (hc : Allowed C) (kc : Module.finrank (ZMod 2) C = 10) :
    zeros C = 1 ↔ 930 ≤ transversals C
```

**`ThreeWeight.Layers.Hyper32.all_hyperplanes`** · [Original line 214](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L214) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L492)

```lean
theorem all_hyperplanes (D : Space 32) (hd : far D)
    (hk : Module.finrank (ZMod 2) D = 11) :
    Nat.card {C : Space 32 // Member D C} = 1023 ∧
    Nat.card {C : Space 32 // IsComplement D C} = 1024 ∧
    Nat.card {C : Space 32 // C ≤ D ∧ Module.finrank (ZMod 2) C = 10} = 2047
```

**`ThreeWeight.Layers.Hyper32.cover_bound`** · [Original line 220](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L220) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L499)

```lean
theorem cover_bound (C : Space 32) (h : far C) (k : Module.finrank (ZMod 2) C = 10)
    (y : W) : ∃ x : C, wt (x.val + y) ≤ 12
```

**`ThreeWeight.Layers.Hyper32.extendible`** · [Original line 223](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L223) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L505)

```lean
theorem extendible (C : Space 32) (h : far C) (k : Module.finrank (ZMod 2) C = 10) :
    (∃ y, layer C y 12) ↔ Liftable C
```

**`ThreeWeight.Layers.Hyper32.no_constant`** · [Original line 226](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L226) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L510)

```lean
theorem no_constant (C : Space 32) (h : far C) (k : Module.finrank (ZMod 2) C = 10)
    (one : ones ∉ C) : (∃ y, layer C y 12) ↔ Allowed C
```

**`ThreeWeight.Layers.Hyper32.one_or_two`** · [Original line 229](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L229) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L516)

```lean
theorem one_or_two (C : Space 32) (hc : Eligible C) :
    parentCount C = 1 ∨ parentCount C = 2
```

**`ThreeWeight.Layers.Hyper32.five_classes`** · [Original line 232](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L232) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L521)

```lean
theorem five_classes :
    ∃ R : Fin 5 → Space 32,
      (∀ i, Eligible (R i) ∧ ones ∈ R i) ∧
      (∀ i j, Equivalent (R i) (R j) → i = j) ∧
      ∀ C : Space 32, Eligible C → ones ∈ C → ∃! i, Equivalent C (R i)
```

**`ThreeWeight.Layers.Hyper32.nine_classes`** · [Original line 245](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L245) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L529)

```lean
theorem nine_classes :
    ∃ R : Fin 9 → Space 32,
      (∀ i, Eligible (R i) ∧ transversals (R i) = score i) ∧
      (∀ i j, Equivalent (R i) (R j) → i = j) ∧
      ∀ C : Space 32, Eligible C → ∃! i, Equivalent C (R i)
```

**`ThreeWeight.Layers.Hyper32.classification`** · [Original line 251](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L251) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L537)

```lean
theorem classification {C E : Space 32} (hc : Eligible C) (he : Eligible E) :
    Equivalent C E ↔ transversals C = transversals E
```

**`ThreeWeight.Layers.Hyper32.catalogue`** · [Original line 254](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L254) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L542)

```lean
theorem catalogue (C : Space 32) (hc : Eligible C) :
    ∃! i : Fin 9, transversals C = score i ∧
      countAt C 12 = light i ∧ countAt C 16 = middle i ∧ countAt C 20 = heavy i ∧
      Group32.order C = sizes i ∧ parentCount C = degrees i ∧
      Nat.card {s : W ⧸ C // ∃ y : W, C.mkQ y = s ∧ layer C y 12} = degrees i ∧
      Nat.card {y : W // layer C y 12} = degrees i * 1024
```

**`ThreeWeight.Layers.Hyper32.labelled`** · [Original line 261](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L261) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L555)

```lean
theorem labelled :
    Nat.card {C : Space 32 // Eligible C} * 4960 = 3567 * Nat.factorial 32 ∧
    Nat.card {C : Space 32 // Eligible C ∧ parentCount C = 1} * 4960 = 3040 * Nat.factorial 32 ∧
    Nat.card {C : Space 32 // Eligible C ∧ parentCount C = 2} * 4960 = 527 * Nat.factorial 32
```

**`ThreeWeight.Layers.Hyper32.boundary`** · [Original line 271](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L271) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L563)

```lean
theorem boundary :
    ∃ C E : Space 32, commonProfile C ∧ commonProfile E ∧
      (∀ t : ℕ, countAt C t = countAt E t) ∧
      transversals C = 160 ∧ transversals E = 272 ∧ Liftable C ∧ ¬ Liftable E
```

**`ThreeWeight.Layers.Peer32.degrees`** · [Original line 285](https://github.com/Ranbaixin/three-weight-code-involutions/blob/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32/LayersChallenge.lean#L285) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L570)

```lean
theorem degrees (D : Space 32) (hd : far D) (hk : Module.finrank (ZMod 2) D = 11) :
    Nat.card {E : Space 32 // Adj D E ∧ Equivalent D E} = 496 ∧
    Nat.card {E : Space 32 // Adj D E ∧ ¬ Equivalent D E} = 31 ∧
    Nat.card {E : Space 32 // Adj D E} = 527
```

### B21 · Intersections, antipodes and graph symmetries of binary codes of length 32

Use labelled binary linear codes of length 32, dimension eleven and minimum distance at least twelve as vertices. Join two when they meet in dimension ten. The graph is connected and bipartite. On retaining only edges between inequivalent codes, each component is determined by an intrinsic affine space and has 129024 vertices. We prove its distance distribution, characterize the unique vertex at distance seven by the coordinate group and determine the full group of graph symmetries of the component.

[Mathematical argument](components/B21/README.md) · [Challenge](components/B21/GeometryChallenge.lean) · [Proof entry](components/B21/GeometrySolution.lean) · [Comparison targets](components/B21/comparator.json)

**`ThreeWeight.Geometry.inhabited_graph`** · [Original line 67](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L67) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L670)

```lean
theorem inhabited_graph :
    ∃ D E : Code, Across D E
```

**`ThreeWeight.Geometry.swap_criterion`** · [Original line 71](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L71) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L674)

```lean
theorem swap_criterion (D E : Code) (d : Optimal D) :
    Within D E ↔
      ∃ i j : Fin 32, i ≠ j ∧ Carries D E (Equiv.swap i j)
```

**`ThreeWeight.Geometry.within_components`** · [Original line 76](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L76) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L680)

```lean
theorem within_components (D E : Code) (d : Optimal D) :
    ReflTransGen Within D E ↔ Equivalent D E
```

**`ThreeWeight.Geometry.connected`** · [Original line 80](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L80) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L685)

```lean
theorem connected (D E : Code) (d : Optimal D) (e : Optimal E) :
    ReflTransGen Adj D E
```

**`ThreeWeight.Geometry.bipartite`** · [Original line 84](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L84) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L690)

```lean
theorem bipartite :
    ∃ f : Code → Bool, ∀ D E, Adj D E → f D ≠ f E
```

**`ThreeWeight.Geometry.core_chart`** · [Original line 88](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L88) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L694)

```lean
theorem core_chart (D : Code) (d : Optimal D) :
    ∃ p : Perm, ∀ w : W, w ∈ Core D ↔ (fun i => w (p i)) ∈ flat
```

**`ThreeWeight.Geometry.core_size`** · [Original line 92](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L92) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L700)

```lean
theorem core_size (D : Code) (d : Optimal D) :
    Nat.card (Core D) = 64
```

**`ThreeWeight.Geometry.core_weight`** · [Original line 96](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L96) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L705)

```lean
theorem core_weight (D : Code) (d : Optimal D) (w : W) (h : w ∈ Core D)
    (z : w ≠ 0) (o : w ≠ ones) :
    wt w = 16
```

**`ThreeWeight.Geometry.component_core`** · [Original line 101](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L101) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L711)

```lean
theorem component_core (D E : Code) (d : Optimal D) (e : Optimal E) :
    Part D E ↔ Core D = Core E
```

**`ThreeWeight.Geometry.core_within`** · [Original line 105](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L105) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L716)

```lean
theorem core_within (D E : Code) (h : Within D E) :
    Nat.card (Core D ∩ Core E : Set W) = 32
```

**`ThreeWeight.Geometry.part_count`** · [Original line 109](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L109) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L721)

```lean
theorem part_count (D : Code) (d : Optimal D) :
    Nat.card {E : Code // Part D E} = 129024
```

**`ThreeWeight.Geometry.arcs`** · [Original line 113](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L113) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L726)

```lean
theorem arcs (D E U V : Code) (a : Across D E) (b : Across U V) :
    ∃ f : Equiv.Perm Code, f D = U ∧ f E = V ∧ Symmetry f
```

**`ThreeWeight.Geometry.diameter_bound`** · [Original line 117](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L117) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L731)

```lean
theorem diameter_bound (D E : Code) (d : Optimal D) (g : Part D E) :
    ∃ n ≤ 7, Walk n D E
```

**`ThreeWeight.Geometry.opposite_vertex`** · [Original line 121](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L121) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L736)

```lean
theorem opposite_vertex (D : Code) (d : Optimal D) :
    ∃! E, Shell 7 D E
```

**`ThreeWeight.Geometry.opposite_iff`** · [Original line 125](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L125) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L741)

```lean
theorem opposite_iff (D E : Code) (d : Optimal D) (e : Optimal E) :
    Shell 7 D E ↔ E ≠ D ∧ groupOf D = groupOf E
```

**`ThreeWeight.Geometry.opposite_across`** · [Original line 129](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L129) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L746)

```lean
theorem opposite_across (D E : Code) (d : Optimal D) (h : Shell 7 D E) :
    Optimal E ∧ ¬ Equivalent D E
```

**`ThreeWeight.Geometry.meet_far`** · [Original line 133](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L133) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L751)

```lean
theorem meet_far (D E : Code) (d : Optimal D) (h : Shell 7 D E) :
    ((D ⊓ E : Code) : Set W) = Core D
```

**`ThreeWeight.Geometry.reverse_edge`** · [Original line 137](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L137) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L756)

```lean
theorem reverse_edge (D E U V : Code) (a : Across D E)
    (u : Shell 7 D U) (v : Shell 7 E V) :
    Module.finrank (ZMod 2) (U ⊓ V : Code) = 7 ∧ Shell 5 U V
```

**`ThreeWeight.Geometry.symmetry_count`** · [Original line 142](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L142) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L762)

```lean
theorem symmetry_count (D : Code) (d : Optimal D) :
    Nat.card {f : Equiv.Perm Code // Supported D f} = 19998720
```

**`ThreeWeight.Geometry.coordinate_iff`** · [Original line 146](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L146) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L767)

```lean
theorem coordinate_iff (D : Code) (d : Optimal D) (f : Equiv.Perm Code) (s : Symmetry f) :
    Equivalent D (f D) ↔ ∃ p : Perm, ∀ C, Part D C → Carries C (f C) p
```

**`ThreeWeight.Geometry.distance_profile`** · [Original line 150](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L150) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L774)

```lean
theorem distance_profile (D : Code) (d : Optimal D) :
    level 0 D = 1 ∧ level 1 D = 31 ∧ level 2 D = 620 ∧ level 3 D = 8215 ∧
      level 4 D = 46221 ∧ level 5 D = 56265 ∧ level 6 D = 17670 ∧ level 7 D = 1
```

**`ThreeWeight.Geometry.second_split`** · [Original line 155](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L155) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L782)

```lean
theorem second_split (D : Code) (d : Optimal D) :
    Nat.card {E : Code // Shell 2 D E ∧ overlap D E = 1} = 310 ∧
    Nat.card {E : Code // Shell 2 D E ∧ overlap D E = 2} = 310 ∧
    ∀ E, Shell 2 D E → overlap D E = 1 ∨ overlap D E = 2
```

**`ThreeWeight.Geometry.unequal_intersections`** · [Original line 161](https://github.com/Ranbaixin/three-weight-code-involutions/blob/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32/GeometryChallenge.lean#L161) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L789)

```lean
theorem unequal_intersections (D : Code) (d : Optimal D) :
    ¬ ∃ m : ℕ, ∀ E, Shell 2 D E → overlap D E = m
```

### B22 · A missing position in the minimum supports of binary codes of length 32

Consider a binary linear code of length 32, dimension ten and minimum distance at least twelve. Suppose some position vanishes on every word of weight twelve. We obtain twenty classes up to arbitrary coordinate permutation, determine their automorphism orders, labelled counts and weight enumerators, and characterize the farthest cosets. At length 31 with the same dimension and distance bound we identify the entire distance-ten layer as the 31 one-bit neighbours of the all-one coset.

[Mathematical argument](components/B22/README.md) · [Challenge](components/B22/MissedChallenge.lean) · [Proof entry](components/B22/MissedSolution.lean) · [Comparison targets](components/B22/comparator.json)

**`ThreeWeight.Missed.classification`** · [Original line 81](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L81) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L581)

```lean
theorem classification :
    ∃ r, Pattern r
```

**`ThreeWeight.Missed.gap_iff`** · [Original line 85](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L85) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L585)

```lean
theorem gap_iff (C : Code 32) (d : far C) (k : ten C) (i : Fin 32) :
    gap C i ↔ ∀ w ∈ C, w i = 0 ↔ wt w % 2 = 0
```

**`ThreeWeight.Missed.positions`** · [Original line 89](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L89) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L590)

```lean
theorem positions (C : Code 32) (h : Family C) :
    Nat.card {i : Fin 32 // gap C i} = if Repeated C then 2 else 1
```

**`ThreeWeight.Missed.triple_test`** · [Original line 93](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L93) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L596)

```lean
theorem triple_test (C : Code 32) (h : Family C) (i : Fin 32) (g : gap C i) :
    Triple C ↔ ∃! p, PairAt C i p
```

**`ThreeWeight.Missed.mass`** · [Original line 97](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L97) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L601)

```lean
theorem mass :
    Nat.card {C : Code 32 // Family C} * 155 = 2017 * Nat.factorial 32
```

**`ThreeWeight.Missed.mass_by_type`** · [Original line 101](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L101) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L605)

```lean
theorem mass_by_type :
    Nat.card {C : Code 32 // Family C ∧ ZeroCol C} * 155 = 2 * Nat.factorial 32 ∧
    Nat.card {C : Code 32 // Family C ∧ Repeated C} * 155 = 31 * Nat.factorial 32 ∧
    Nat.card {C : Code 32 // Family C ∧ Projective C} * 155 = 1984 * Nat.factorial 32
```

**`ThreeWeight.Missed.mass_by_triple`** · [Original line 107](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L107) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L614)

```lean
theorem mass_by_triple :
    Nat.card {C : Code 32 // Family C ∧ Triple C} * 155 = 930 * Nat.factorial 32 ∧
    Nat.card {C : Code 32 // Family C ∧ Projective C ∧ ¬Triple C} * 155 =
      1054 * Nat.factorial 32
```

**`ThreeWeight.Missed.weights`** · [Original line 113](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L113) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L622)

```lean
theorem weights (C : Code 32) (h : Family C) (w : W 32) (hw : w ∈ C) :
    wt w = 0 ∨ wt w = 12 ∨ wt w = 13 ∨ wt w = 16 ∨ wt w = 17 ∨
    wt w = 20 ∨ wt w = 21
```

**`ThreeWeight.Missed.enumerator`** · [Original line 118](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L118) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L628)

```lean
theorem enumerator (C : Code 32) (h : Family C) :
    (ZeroCol C ∧ Counts C 310 0 527 0 186 0) ∨
    (Repeated C ∧ Counts C 190 120 255 272 66 120) ∨
    (Projective C ∧ Triple C ∧ Counts C 158 152 255 272 98 88) ∨
    (Projective C ∧ ¬Triple C ∧ Counts C 150 160 271 256 90 96)
```

**`ThreeWeight.Missed.radius`** · [Original line 125](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L125) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L636)

```lean
theorem radius (C : Code 32) (h : Family C) :
    (∀ y : W 32, ∃ x : C, wt (x.val + y) ≤ R C) ∧ Exact C one (R C)
```

**`ThreeWeight.Missed.farthest`** · [Original line 129](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L129) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L642)

```lean
theorem farthest (C : Code 32) (h : Family C) (y : W 32) :
    AtLeast C y (R C) ↔ y + one ∈ C ∨
      (¬ZeroCol C ∧ ∃ i, gap C i ∧ y + one + unit i ∈ C)
```

**`ThreeWeight.Missed.farthest_count`** · [Original line 134](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L134) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L648)

```lean
theorem farthest_count (C : Code 32) (h : Family C) :
    Nat.card {y : W 32 // AtLeast C y (R C)} = N C * 1024
```

**`ThreeWeight.Missed.last_pair`** · [Original line 138](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L138) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L653)

```lean
theorem last_pair (D : Code 31) (d : far D) (k : ten D) (y : W 31) :
    AtLeast D y 10 ↔ ∃ x : D, wt (x.val + anti y) ≤ 1
```

**`ThreeWeight.Missed.penultimate`** · [Original line 142](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L142) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L658)

```lean
theorem penultimate (D : Code 31) (d : far D) (k : ten D) (y : W 31) :
    Exact D y 10 ↔ ∃ x : D, wt (x.val + anti y) = 1
```

**`ThreeWeight.Missed.layer_count`** · [Original line 146](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32/MissedChallenge.lean#L146) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L663)

```lean
theorem layer_count (D : Code 31) (d : far D) (k : ten D) :
    Nat.card {y : W 31 // Exact D y 10} = 31 * 1024
```

### B23 · Reconstructing binary codes of length 32 from their minimum supports

For binary linear codes of length 32, dimension ten and minimum distance at least twelve, assume some position is missed by every word of weight twelve. The twenty code types yield nineteen support systems on all 32 positions. Exactly one admits two inequivalent codes. A single four-point count distinguishes all nineteen. We determine labelled reconstruction numbers, stabilizers and deepest cosets of the span of the minimum words. A character identity gives a recognition test and its sharp boundaries.

[Mathematical argument](components/B23/README.md) · [Challenge](components/B23/RecoveryChallenge.lean) · [Proof entry](components/B23/RecoverySolution.lean) · [Comparison targets](components/B23/comparator.json)

**`ThreeWeight.Recovery.character_test`** · [Original line 104](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L104) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L796)

```lean
theorem character_test (n : ℕ) (C : Code n) (h : n % 2 = 0) (k : ℕ) :
    energy C = ((n : ℤ) - 1) * 2 ^ k ↔
    Module.finrank (ZMod 2) C = k ∧ ∃ i, parity C i ∧ separated C i
```

**`ThreeWeight.Recovery.odd_failure`** · [Original line 109](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L109) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L802)

```lean
theorem odd_failure :
    ∃ C D : Code 5, (∀ i : Fin 5, ∃ x : C, x.val i ≠ 0) ∧
    (∀ i : Fin 5, ∃ x : D, x.val i ≠ 0) ∧
    Module.finrank (ZMod 2) C = 1 ∧ Module.finrank (ZMod 2) D = 2 ∧
    energy C = 32 ∧ energy D = 32
```

**`ThreeWeight.Recovery.criterion`** · [Original line 116](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L116) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L809)

```lean
theorem criterion (C : Code 32) :
    Family C ↔ far C ∧ energy C = 31744
```

**`ThreeWeight.Recovery.recognition`** · [Original line 120](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L120) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L814)

```lean
theorem recognition (C : Code 32) (d : far C) (k : ten C) :
    ((∃ i, gap C i) ↔ Collapsed C) ∧ (Collapsed C ↔ energy C = 31744) ∧
    (energy C = 31744 ↔ energy C < 33792)
```

**`ThreeWeight.Recovery.strict_cutoff`** · [Original line 125](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L125) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L821)

```lean
theorem strict_cutoff :
    ∃ C : Code 32, Projective C ∧ ten C ∧ far C ∧
    (∃ x : C, wt x.val = 12) ∧ energy C = 33792 ∧ (∀ i, ¬gap C i) ∧ ¬Family C
```

**`ThreeWeight.Recovery.strict_distance`** · [Original line 130](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L130) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L827)

```lean
theorem strict_distance :
    ∃ D : Code 32, Projective D ∧ ten D ∧ energy D = 31744 ∧
    (∀ y : D, y ≠ 0 → 11 ≤ wt y.val) ∧ (∃ y : D, wt y.val = 11) ∧ ¬Collapsed D ∧ ¬Family D
```

**`ThreeWeight.Recovery.span`** · [Original line 135](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L135) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L833)

```lean
theorem span (C : Code 32) (h : Family C) :
    ∀ w : W 32, w ∈ H C ↔ w ∈ C ∧ wt w % 2 = 0
```

**`ThreeWeight.Recovery.dimension`** · [Original line 139](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L139) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L838)

```lean
theorem dimension (C : Code 32) (h : Family C) :
    Module.finrank (ZMod 2) (H C) = if ZeroCol C then 10 else 9
```

**`ThreeWeight.Recovery.classification`** · [Original line 143](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L143) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L844)

```lean
theorem classification :
    ∃ r : Fin 19 → Code 32, (∀ i, Family (r i)) ∧
    (∀ i j, Diagram (r i) (r j) → i = j) ∧ ∀ C, Family C → ∃ i, Diagram C (r i)
```

**`ThreeWeight.Recovery.scalar_test`** · [Original line 148](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L148) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L850)

```lean
theorem scalar_test (C D : Code 32) (h : Family C) (k : Family D) :
    Diagram C D ↔ q C = q D
```

**`ThreeWeight.Recovery.spectrum`** · [Original line 152](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L152) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L855)

```lean
theorem spectrum (C : Code 32) (h : Family C) :
    ∃ i, row i C
```

**`ThreeWeight.Recovery.realization`** · [Original line 156](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L156) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L860)

```lean
theorem realization (i : Fin 19) :
    ∃ C, row i C
```

**`ThreeWeight.Recovery.inequivalent`** · [Original line 160](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L160) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L865)

```lean
theorem inequivalent (C : Code 32) (h : Family C) :
    (∃ D, Family D ∧ low C = low D ∧ ¬Equivalent C D) ↔ q C = 10050
```

**`ThreeWeight.Recovery.multiplicity`** · [Original line 164](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L164) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L871)

```lean
theorem multiplicity (C : Code 32) (h : Family C) :
    copies C = if Repeated C ∨ Triple C ∨ q C = 10050 then 2 else 1
```

**`ThreeWeight.Recovery.parent_count`** · [Original line 168](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L168) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L878)

```lean
theorem parent_count (C : Code 32) (h : Family C) :
    copies C = parents C
```

**`ThreeWeight.Recovery.unique_mass`** · [Original line 172](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L172) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L883)

```lean
theorem unique_mass :
    mass 1 * 155 = 994 * Nat.factorial 32
```

**`ThreeWeight.Recovery.ambiguous_mass`** · [Original line 176](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L176) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L887)

```lean
theorem ambiguous_mass :
    mass 2 * 310 = 1023 * Nat.factorial 32
```

**`ThreeWeight.Recovery.span_cover`** · [Original line 180](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L180) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L891)

```lean
theorem span_cover (C : Code 32) (h : Family C) (z : ¬ ZeroCol C) :
    (∀ y, ∃ x : H C, wt (x.val + y) ≤ 13) ∧ ∃ y, Exact (H C) y 13
```

**`ThreeWeight.Recovery.deep_iff`** · [Original line 184](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L184) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L897)

```lean
theorem deep_iff (C : Code 32) (h : Family C) (z : ¬ ZeroCol C) (y : W 32) :
    Exact (H C) y 13 ↔ Family (extend C y) ∧
    low C = low (extend C y) ∧ y ∉ H C
```

**`ThreeWeight.Recovery.deep_counts`** · [Original line 189](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L189) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L904)

```lean
theorem deep_counts (C : Code 32) (h : Family C) (z : ¬ ZeroCol C) :
    Nat.card (deepest C 13) = copies C ∧
    Nat.card {y : W 32 // Exact (H C) y 13} = 512 * copies C
```

**`ThreeWeight.Recovery.leaders`** · [Original line 194](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L194) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L911)

```lean
theorem leaders (C : Code 32) (h : Family C) (z : ¬ ZeroCol C) (y : W 32) (l : Exact (H C) y 13) :
    Leaders C y = if Repeated C then 120 else if Triple C then 152 else 160
```

**`ThreeWeight.Recovery.all_leaders`** · [Original line 198](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L198) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L919)

```lean
theorem all_leaders (C : Code 32) (h : Family C) (z : ¬ ZeroCol C) :
    Nat.card {y : W 32 // Exact (H C) y 13 ∧ wt y = 13} = copies C * countAt C 13
```

**`ThreeWeight.Recovery.zero_case`** · [Original line 202](https://github.com/Ranbaixin/three-weight-code-involutions/blob/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32/RecoveryChallenge.lean#L202) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L925)

```lean
theorem zero_case (C : Code 32) (h : Family C) (z : ZeroCol C) :
    H C = C ∧ (∀ y, ∃ x : H C, wt (x.val + y) ≤ 12) ∧
    Exact (H C) (fun _ => 1) 12 ∧ Nat.card (deepest C 12) = 1 ∧
    Nat.card {y : W 32 // Exact (H C) y 12} = 1024
```

### B24 · Ranks of weight-twelve spans in subcodes of binary codes of lengths 31 and 32

For each ten-dimensional binary code of length 32 with nonzero weights in {12,16,20}, determine every pair consisting of a subcode dimension and the rank of the span of its weight-twelve words. There are 29 pairs in full support and 26 with a zero coordinate. The latter spectrum holds for every binary code of length 31, dimension ten and minimum distance at least twelve. We prove sharp generation thresholds, an internal gap at dimension five, and general projection and moment bounds.

[Mathematical argument](components/B24/README.md) · [Challenge](components/B24/RanksChallenge.lean) · [Proof entry](components/B24/RanksSolution.lean) · [Comparison targets](components/B24/comparator.json)

**`ThreeWeight.Ranks.projection`** · [Original line 59](https://github.com/Ranbaixin/three-weight-code-involutions/blob/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32/RanksChallenge.lean#L59) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L934)

```lean
theorem projection (n : ℕ) (C D : Code n) (h : D ≤ C) (f : Form D) (j : ℤ) :
    2*j*mult D f + n ≤ collisions C + j*(j+1)*2^(Module.finrank F C - Module.finrank F D)
```

**`ThreeWeight.Ranks.light_multiplicity`** · [Original line 63](https://github.com/Ranbaixin/three-weight-code-involutions/blob/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32/RanksChallenge.lean#L63) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L940)

```lean
theorem light_multiplicity (n : ℕ) (C D : Code n) (h : D ≤ C) (l : light C D)
    (b : ℤ) (hb : 0 ≤ b) (wide : ∀ x : D, x ≠ 0 → (n:ℤ) - 2 * wt x.val ≤ b)
    (f : Form C) :
    (2:ℤ)^Module.finrank F C * (mult C f + mult C 0) ≤
    2 * ((2:ℤ)^Module.finrank F D * b + n - b)
```

**`ThreeWeight.Ranks.two_moments`** · [Original line 70](https://github.com/Ranbaixin/three-weight-code-involutions/blob/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32/RanksChallenge.lean#L70) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L947)

```lean
theorem two_moments (n : ℕ) (C D : Code n) (h : D ≤ C) (l : light C D)
    (a b : ℤ) (wide : ∀ x : C, 2 * (wt x.val : ℤ) ≤ n+b)
    (bound : ∀ x : D, x ≠ 0 → ((n:ℤ) - 2 * wt x.val)^2 ≤ a) :
    (2:ℤ)^Module.finrank F C * (collisions C + b * mult C 0) ≤
    (2:ℤ)^Module.finrank F D * (a + b * mult D 0) + n^2 - a
```

**`ThreeWeight.Ranks.quotient`** · [Original line 77](https://github.com/Ranbaixin/three-weight-code-involutions/blob/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32/RanksChallenge.lean#L77) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L955)

```lean
theorem quotient (n : ℕ) (C D : Code n) (h : D ≤ C) (l : light C D)
    (a b j : ℤ) (hb : 0 ≤ b) (hj : 0 < j) (wide : ∀ x : C, 2 * (wt x.val : ℤ) ≤ n+b)
    (bound : ∀ x : D, x ≠ 0 → ((n:ℤ) - 2 * wt x.val)^2 ≤ a)
    (large : b ≤ 2*j*2^(Module.finrank F C - Module.finrank F D)) :
    (2:ℤ)^Module.finrank F C * (2*(n+b*mult C 0)-b*(j+1)) ≤
    2*(2^Module.finrank F D * a + n^2 - a)
```

**`ThreeWeight.Ranks.generate`** · [Original line 85](https://github.com/Ranbaixin/three-weight-code-involutions/blob/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32/RanksChallenge.lean#L85) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L964)

```lean
theorem generate (n : ℕ) (C D : Code n) (h : D ≤ C)
    (r : ℕ) (rank : Module.finrank F C ≤ Module.finrank F D + r)
    (s : uniquePairs C) (b : ℤ) (wide : ∀ x : D, 2*(wt x.val : ℤ) ≤ n+b)
    (strict : (b+1)^2 < 4 * ((n : ℤ) - 2 * 2^r + b * mult D 0)) :
    Submodule.span F {x : D | 2 * wt x.val < n} = ⊤
```

**`ThreeWeight.Ranks.drop_two`** · [Original line 92](https://github.com/Ranbaixin/three-weight-code-involutions/blob/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32/RanksChallenge.lean#L92) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L972)

```lean
theorem drop_two (C D : Code 32) (h : D ≤ C) (l : light C D)
    (w : window C) (k : 6 ≤ Module.finrank F C)
    (gap : Module.finrank F D + 2 ≤ Module.finrank F C) :
    Module.finrank F C = 6 ∧ Module.finrank F D = 4 ∧ mult C 0 = 0
```

**`ThreeWeight.Ranks.interval31`** · [Original line 98](https://github.com/Ranbaixin/three-weight-code-involutions/blob/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32/RanksChallenge.lean#L98) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L979)

```lean
theorem interval31 (C : Code 31) (w : window C) (k : 6 ≤ Module.finrank F C) :
    Module.finrank F C ≤ Module.finrank F (Submodule.span F {x | x ∈ C ∧ wt x < 16}) + 1
```

**`ThreeWeight.Ranks.gap_at_five`** · [Original line 102](https://github.com/Ranbaixin/three-weight-code-involutions/blob/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32/RanksChallenge.lean#L102) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L985)

```lean
theorem gap_at_five (D : Code 32) (w : weights D) (z : 0 < mult D 0) (h : Module.finrank F D = 5) :
    Module.finrank F (twelves D) ≠ 1
```

**`ThreeWeight.Ranks.restrict_rank`** · [Original line 106](https://github.com/Ranbaixin/three-weight-code-involutions/blob/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32/RanksChallenge.lean#L106) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L991)

```lean
theorem restrict_rank (K V : Type) [Field K] [AddCommGroup V] [Module K V] [Module.Finite K V]
    (S : Set V) (D : Submodule K V) (hs : S ⊆ D) (u v : ℕ)
    (hu : u ≤ Module.finrank K (Submodule.span K S))
    (hv : v + Module.finrank K (Submodule.span K S) ≤ Module.finrank K D) :
    ∃ E : Submodule K V, E ≤ D ∧ Module.finrank K E = u + v ∧
      Module.finrank K (Submodule.span K (S ∩ (E : Set V))) = u
```

**`ThreeWeight.Ranks.spectrum32`** · [Original line 114](https://github.com/Ranbaixin/three-weight-code-involutions/blob/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32/RanksChallenge.lean#L114) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L999)

```lean
theorem spectrum32 (C : Code 32) (w : weights C) (h : Module.finrank F C = 10) (k r : ℕ) :
    attained C k r ↔
    k ≤ 10 ∧ r ≤ k ∧ (k = 5 → zeros C = 1 → r ≠ 1) ∧
    (k = 6 → 4 + zeros C ≤ r) ∧ (k = 7 → 6 + zeros C ≤ r) ∧
    (8 ≤ k → r = k)
```

**`ThreeWeight.Ranks.threshold32`** · [Original line 121](https://github.com/Ranbaixin/three-weight-code-involutions/blob/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32/RanksChallenge.lean#L121) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L1007)

```lean
theorem threshold32 (C : Code 32) (w : weights C) (h : Module.finrank F C = 10) :
    (∀ D : Code 32, D ≤ C → 8 ≤ Module.finrank F D + zeros C → twelves D = D) ∧
    ∃ D : Code 32, D ≤ C ∧ Module.finrank F D + zeros C = 7 ∧ twelves D < D
```

**`ThreeWeight.Ranks.spectrum31`** · [Original line 126](https://github.com/Ranbaixin/three-weight-code-involutions/blob/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32/RanksChallenge.lean#L126) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L1015)

```lean
theorem spectrum31 (C : Code 31) (d : ∀ x : C, x ≠ 0 → 12 ≤ wt x.val)
    (h : Module.finrank F C = 10) (k r : ℕ) :
    attained C k r ↔
    k ≤ 10 ∧ r ≤ k ∧ (k = 5 → r ≠ 1) ∧ (k = 6 → 5 ≤ r) ∧
    (7 ≤ k → r = k)
```

**`ThreeWeight.Ranks.extremal31`** · [Original line 133](https://github.com/Ranbaixin/three-weight-code-involutions/blob/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32/RanksChallenge.lean#L133) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L1023)

```lean
theorem extremal31 (D : Code 31) (d : ∀ x : D, x ≠ 0 → 12 ≤ wt x.val)
    (h : Module.finrank F D = 10) :
    ∃ C : Code 31, C ≤ D ∧ Module.finrank F C = 6 ∧
    Nat.card {x : C // wt x.val = 12} = 21 ∧ Nat.card {x : C // wt x.val = 16} = 25 ∧
    Nat.card {x : C // wt x.val = 20} = 17 ∧
    Module.finrank F (twelves C) = 5 ∧ twelves C < C
```

### B26 · Four-point transversals of binary codes of length 32

A sharp bound, a spectrum criterion and two inequivalent codes with the same weight distribution and transversal count.

[Mathematical argument](components/B26/README.md) · [Challenge](components/B26/Challenge.lean) · [Proof entry](components/B26/Solution.lean) · [Comparison targets](components/B26/palomar.json)

**`ThreeWeight.Edge32Comparison.collision`** · [Original line 60](https://github.com/Ranbaixin/three-weight-code-involutions/blob/dbfbb517be3f051eccdff2f452f9ed54a82f1bb0/results/edge32/Challenge.lean#L60)

```lean
theorem collision :
    ∃ C E : Code,
      witness C ∧ witness E ∧
      (∀ j : ℕ, count C j = count E j) ∧
      fourCount C = 10085 ∧ fourCount E = 10085 ∧
      ¬ equivalent C E
```

**`ThreeWeight.Edge32Comparison.sharp`** · [Original line 68](https://github.com/Ranbaixin/three-weight-code-involutions/blob/dbfbb517be3f051eccdff2f452f9ed54a82f1bb0/results/edge32/Challenge.lean#L68)

```lean
theorem sharp :
    (∀ C : Code, distanceCondition C → Module.finrank (ZMod 2) C = 10 → ¬ extendsToEleven C →
      ∀ y : Word, ∃ x : C, weight (x.val + y) ≤ 11) ∧
    ∃ C E : Code, witness C ∧ witness E ∧ ¬ equivalent C E
```

**`ThreeWeight.Edge32Comparison.maximal_of_spectrum`** · [Original line 74](https://github.com/Ranbaixin/three-weight-code-involutions/blob/dbfbb517be3f051eccdff2f452f9ed54a82f1bb0/results/edge32/Challenge.lean#L74)

```lean
theorem maximal_of_spectrum {C : Code} (hd : distanceCondition C)
    (hk : Module.finrank (ZMod 2) C = 10) (s : spectrum C) :
    ∀ D : Code, distanceCondition D → C ≤ D → D = C
```
