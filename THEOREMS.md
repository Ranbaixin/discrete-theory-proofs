# Compared declarations

Each block reproduces a signature from the independent challenge. Read the linked challenge for its definitions, imports, namespaces, local notation, variables and instances. The declarations are excerpts. Build the solution module to check the proofs.

Overlapping results, auxiliary declarations and specializations can occur in multiple targets. Counts here describe comparisons only.

### P1 · A sharp dimension bound for binary codes of length 48 with weights 20, 24 and 28

For binary linear codes of length 48 with nonzero weights in {20,24,28}, the largest dimension is eight. An example realizes all three weights. Zero and repeated columns are allowed. No symmetry is required.

[Mathematical argument](components/P1/README.md) · [Challenge](components/P1/CompleteChallenge.lean) · [Proof entry](components/P1/CompleteSolution.lean) · [Comparison targets](components/P1/comparator.json)

**`ThreeWeight.maximum_arbitrary_columns`** · [Original line 36](https://github.com/Ranbaixin/three-weight-code-involutions/blob/07725e890628d3189b0e930a7cffec02674656d8/CompleteChallenge.lean#L36) · [Lean Pool #1531](https://github.com/LeanPool/lean-pool/blob/f04f2c54e06d0fffa0ccaba0f12fc61ea9cb6864/LeanPool/BinaryThreeWeight/Submission.lean#L40) · [Lean Pool #1588](https://github.com/LeanPool/lean-pool/blob/18332da1194ce2958cb384e031b58880a9305fa4/LeanPool/BinaryThreeWeight/Submission.lean#L42)

```lean
theorem maximum_arbitrary_columns :
    IsGreatest {k : ℕ | ∃ C : Code, AllowedWeights C ∧ Module.finrank (ZMod 2) C = k} 8
```

**`ThreeWeight.arbitrary_dimension_bound`** · [Original line 40](https://github.com/Ranbaixin/three-weight-code-involutions/blob/07725e890628d3189b0e930a7cffec02674656d8/CompleteChallenge.lean#L40) · [Lean Pool #1531](https://github.com/LeanPool/lean-pool/blob/f04f2c54e06d0fffa0ccaba0f12fc61ea9cb6864/LeanPool/BinaryThreeWeight/Submission.lean#L44) · [Lean Pool #1588](https://github.com/LeanPool/lean-pool/blob/18332da1194ce2958cb384e031b58880a9305fa4/LeanPool/BinaryThreeWeight/Submission.lean#L46)

```lean
theorem arbitrary_dimension_bound (C : Code) (hw : AllowedWeights C) :
    Module.finrank (ZMod 2) C ≤ 8
```

**`ThreeWeight.maximum_arbitrary_three`** · [Original line 43](https://github.com/Ranbaixin/three-weight-code-involutions/blob/07725e890628d3189b0e930a7cffec02674656d8/CompleteChallenge.lean#L43) · [Lean Pool #1531](https://github.com/LeanPool/lean-pool/blob/f04f2c54e06d0fffa0ccaba0f12fc61ea9cb6864/LeanPool/BinaryThreeWeight/Submission.lean#L49) · [Lean Pool #1588](https://github.com/LeanPool/lean-pool/blob/18332da1194ce2958cb384e031b58880a9305fa4/LeanPool/BinaryThreeWeight/Submission.lean#L51)

```lean
theorem maximum_arbitrary_three :
    IsGreatest {k : ℕ | ∃ C : Code, AllowedWeights C ∧ RealizesThree C ∧
      Module.finrank (ZMod 2) C = k} 8
```

### P2m · A sharp bound for doubly even self-complementary binary codes of length 48

Among binary linear codes of length 48 containing the all-one word, with every weight divisible by four and minimum distance at least 20, the largest dimension is nine.

[Mathematical argument](components/P2m/README.md) · [Challenge](components/P2m/SharpChallenge.lean) · [Proof entry](components/P2m/SharpSolution.lean) · [Comparison targets](components/P2m/comparator.json)

**`ThreeWeight.maximum_self_complementary_arbitrary`** · [Original line 33](https://github.com/Ranbaixin/three-weight-code-involutions/blob/1564bbd9686c0a7440ae3596ec4eedbd840dfe96/results/selfsharp48/SharpChallenge.lean#L33) · [Lean Pool #1588](https://github.com/LeanPool/lean-pool/blob/18332da1194ce2958cb384e031b58880a9305fa4/LeanPool/BinaryThreeWeight/Submission.lean#L56)

```lean
theorem maximum_self_complementary_arbitrary :
    IsGreatest {k : ℕ | ∃ C : Code, (1 : Word) ∈ C ∧
      (∀ x ∈ C, x ≠ 0 → 20 ≤ weight x ∧ 4 ∣ weight x) ∧
      Module.finrank (ZMod 2) C = k} 9
```

### B2 · Sharp column collision and central weight bounds at length 48

For binary linear codes of length 48 and dimension eight with nonzero weights in {20,24,28}, at most four unordered pairs of positions induce identical functionals and at least 67 words have weight 24. A single full-support code attains both bounds.

[Mathematical argument](components/B2/README.md) · [Challenge](components/B2/ExactChallenge.lean) · [Proof entry](components/B2/ExactSolution.lean) · [Comparison targets](components/B2/comparator.json)

**`collisionExtrema`** · [Original line 33](https://github.com/Ranbaixin/three-weight-code-involutions/blob/3934af210549baf2634fa865643a2f10c584e88f/results/p4/ExactChallenge.lean#L33) · [Lean Pool #1528](https://github.com/LeanPool/lean-pool/blob/5b0a63d6466fb7945584dff299e205c129858db7/LeanPool/ColumnGeometry/Submission.lean#L23) · [Lean Pool #1571](https://github.com/LeanPool/lean-pool/blob/2f2ae08d111e87acc59331f70f0ba69a1afa01d4/LeanPool/ColumnGeometry/Submission.lean#L27)

```lean
theorem collisionExtrema :
    (∀ (C : Code) [Fintype C] (_d : Module.finrank (ZMod 2) C = 8)
      (_w : ∀ x : C, x ≠ 0 → weight x.val = 20 ∨ weight x.val = 24 ∨ weight x.val = 28),
      (∑ i : Fin 48, ∑ j : Fin 48, if i < j ∧ (∀ x : C, x.val i = x.val j)
        then (1:ℤ) else 0) ≤ 4 ∧ 67 ≤ (univ.filter fun x : C => weight x.val = 24).card) ∧
    ∃ C : Code, Module.finrank (ZMod 2) C = 8 ∧ FullSupport C ∧
      (∀ x : C, x ≠ 0 → weight x.val = 20 ∨ weight x.val = 24 ∨ weight x.val = 28) ∧
      (∑ i : Fin 48, ∑ j : Fin 48, if i < j ∧ (∀ x : C, x.val i = x.val j)
        then (1:ℤ) else 0) = 4 ∧
      ∀ [Fintype C], (univ.filter fun x : C => weight x.val = 24).card = 67
```

### B3 · Six coordinate positions on an affine plane in the dual of a binary code

For binary linear codes of length 48 and dimension eight with nonzero weights in {20,24,28}, at most six coordinate positions map into one affine plane in the dual. Positions are counted with multiplicity. An explicit code and plane attain six.

[Mathematical argument](components/B3/README.md) · [Challenge](components/B3/PlaneChallenge.lean) · [Proof entry](components/B3/PlaneSolution.lean) · [Comparison targets](components/B3/comparator.json)

**`planeMaximum`** · [Original line 32](https://github.com/Ranbaixin/three-weight-code-involutions/blob/bebc54f8fbc8b26e5ab3e537dbdce712a244a63e/results/plane-six/PlaneChallenge.lean#L32) · [Lean Pool #1528](https://github.com/LeanPool/lean-pool/blob/5b0a63d6466fb7945584dff299e205c129858db7/LeanPool/ColumnGeometry/Submission.lean#L36) · [Lean Pool #1571](https://github.com/LeanPool/lean-pool/blob/2f2ae08d111e87acc59331f70f0ba69a1afa01d4/LeanPool/ColumnGeometry/Submission.lean#L40)

```lean
theorem planeMaximum :
    IsGreatest {k : ℕ | ∃ C : Code, Module.finrank (ZMod 2) C = 8 ∧ AllowedWeights C ∧
      ∃ (a b d : Position) (S : Finset Position), S.card = k ∧
        ∀ x : C, x.val b = x.val a → x.val d = x.val a →
          ∀ j ∈ S, x.val j = x.val a} 6
```

### B11R · Four coordinate positions on an affine line in a binary code of length 48

In a binary linear code of length 48 and dimension eight with all nonzero weights in {20,24,28}, at most four coordinate positions lie on one affine line in the dual. The count includes multiplicities, and four is attainable. The proof also excludes projective binary codes of length 43 and dimension seven with nonzero weights in the same set.

[Mathematical argument](components/B11R/README.md) · [Challenge](components/B11R/LineChallenge.lean) · [Proof entry](components/B11R/LineSharp.lean) · [Comparison targets](components/B11R/comparator.json)

**`noProjective43`** · [Original line 32](https://github.com/Ranbaixin/three-weight-code-involutions/blob/6bf7ca0d2693bb620a53fc97b361f1eb0d81df24/results/sharp-line/LineChallenge.lean#L32) · [Lean Pool #1571](https://github.com/LeanPool/lean-pool/blob/2f2ae08d111e87acc59331f70f0ba69a1afa01d4/LeanPool/ColumnGeometry/Submission.lean#L47)

```lean
theorem noProjective43 (C : Submodule (ZMod 2) (Fin 43 → ZMod 2))
    (dim : Module.finrank (ZMod 2) C = 7)
    (nz : ∀ i : Fin 43, ∃ x : C, x.val i ≠ 0)
    (sep : ∀ i j : Fin 43, i ≠ j → ∃ x : C, x.val i ≠ x.val j)
    (w : ∀ x : C, x ≠ 0 → let k := (univ.filter (fun i => x.val i ≠ 0)).card; k = 20 ∨ k = 24 ∨ k = 28) : False
```

**`lineMaximum`** · [Original line 38](https://github.com/Ranbaixin/three-weight-code-involutions/blob/6bf7ca0d2693bb620a53fc97b361f1eb0d81df24/results/sharp-line/LineChallenge.lean#L38) · [Lean Pool #1571](https://github.com/LeanPool/lean-pool/blob/2f2ae08d111e87acc59331f70f0ba69a1afa01d4/LeanPool/ColumnGeometry/Submission.lean#L56)

```lean
theorem lineMaximum :
    IsGreatest {k : ℕ | ∃ C : Code, Module.finrank (ZMod 2) C = 8 ∧ AllowedWeights C ∧
      ∃ (a b : Position) (S : Finset Position), S.card = k ∧
        ∀ x : C, x.val b = x.val a →
          ∀ j ∈ S, x.val j = x.val a} 4
```

### C2-L · Compatible optimal flags of two binary codes at length 48

For a fixed binary code C of length 48 and dimension 8, and its all-one extension D, the generalized Hamming weights are 20, 30, 35, 38, 40, 42, 46, 48 and 20, 30, 35, 38, 40, 42, 44, 46, 48 respectively. Nested minimizing flags can be chosen to agree through dimension six.

[Mathematical argument](components/C2-L/README.md) · [Challenge](components/C2-L/Challenge.lean) · [Proof entry](components/C2-L/Solution.lean) · [Comparison targets](components/C2-L/comparator.json)

**`Flag48.two_flags`** · [Original line 79](https://github.com/Ranbaixin/three-weight-code-involutions/blob/5a26bf18f66075e6efeeed538b67d2afe33152e6/results/flag-hierarchy/Challenge.lean#L79) · [Lean Pool #1571](https://github.com/LeanPool/lean-pool/blob/2f2ae08d111e87acc59331f70f0ba69a1afa01d4/LeanPool/ColumnGeometry/Submission.lean#L65)

```lean
theorem two_flags :
    finrank (ZMod 2) C = 8 ∧ FullSupport C ∧ AllowedWeights C ∧
    finrank (ZMod 2) D = 9 ∧
    ∃ F G : ℕ → Code, Optimal C 8 false F ∧ Optimal D 9 true G ∧
      ∀ r ≤ 6, F r = G r
```

### B9S · Translated column triples in binary codes of length 48 and dimension eight

Let C be an eight-dimensional binary linear code of length 48. Every nonzero word has weight in {20, 24, 28}. Label each coordinate position i by evaluation g_i on C. For any u in the linear dual C*, including zero, let m count positions labelled u and let p count pairs i < j with g_i = g_j. Count triples of positions satisfying g_i + g_j + g_k = u in C*. There are 420 + 64m ordered triples, allowing repeated positions. If T_u counts those with i < j < k and none of the three labels equal to u, then 6 T_u = 420 - 80m - 6mp + 2m^3. Both counts retain coordinate multiplicities. OpenAI Codex assisted with the mathematical derivation, Lean proofs, verification and editing. DeepSeek Flash, MiMo V2.6 Flash and MiMo V2.6 Pro supported earlier exploration and checks across the wider project. Model output is not a proof premise.

[Mathematical argument](components/B9S/README.md) · [Challenge](components/B9S/TranslateChallenge.lean) · [Proof entry](components/B9S/TranslateSolution.lean) · [Comparison targets](components/B9S/comparator.json)

**`Triple48.totals`** · [Original line 39](https://github.com/Ranbaixin/three-weight-code-involutions/blob/a9e42d8936228455bd95b872dfe47c54418d71a0/results/triple-count/TranslateChallenge.lean#L39) · [Lean Pool #1571](https://github.com/LeanPool/lean-pool/blob/2f2ae08d111e87acc59331f70f0ba69a1afa01d4/LeanPool/ColumnGeometry/Submission.lean#L74)

```lean
theorem totals (C : Code) (u : C →+ ZMod 2) (d : Module.finrank (ZMod 2) C = 8)
    (hw : AllowedWeights C) :
    let m := ∑ i, if label C i = u then (1:ℤ) else 0
    let p := ∑ i, ∑ j, if i < j ∧ label C i + label C j = 0 then (1:ℤ) else 0
    let hit := fun i j k => if label C i + label C j + label C k = u then (1:ℤ) else 0
    (∑ i, ∑ j, ∑ k, hit i j k) = 420+64*m ∧
    6*(∑ i, ∑ j, ∑ k, if i<j ∧ j<k ∧ label C i ≠ u ∧ label C j ≠ u ∧ label C k ≠ u
       then hit i j k else 0) = 420-80*m-6*m*p+2*m^3
```

### B15 · The extension spectrum of six-position planes in binary codes of length 48

In an eight-dimensional binary length 48 code with nonzero weights in {20,24,28}, a plane of column mass six lies in at most five or exactly seven three-flats of mass eight. All seven possible counts occur in full-support examples. Both counts five and seven occur in one full-support example. The proof counts fibres, permits repeated and zero columns, and establishes multiplicity and incidence theorems for the full-support length 42 quotient with 64 messages.

[Mathematical argument](components/B15/README.md) · [Challenge](components/B15/ExtensionChallenge.lean) · [Proof entry](components/B15/PlaneSpectrum.lean) · [Comparison targets](components/B15/comparator.json)

**`FlatPlane.gap`** · [Original line 42](https://github.com/Ranbaixin/three-weight-code-involutions/blob/bf874f1c308772527960d20506abfce3b35f74b4/results/flat-extensions/ExtensionChallenge.lean#L42) · [Lean Pool #1532](https://github.com/LeanPool/lean-pool/blob/5436a7dbad71c502eb3912099bb7fe9bb79008ea/LeanPool/Distance42/Submission.lean#L44)

```lean
theorem gap (c : Fin 48 → W)
    (hw : ∀ x : W, x ≠ 0 → wt (fun j => eval8 (c j)) x = 20 ∨
      wt (fun j => eval8 (c j)) x = 24 ∨ wt (fun j => eval8 (c j)) x = 28)
    (t : ℕ) (ht : HasPlane c t) : t ≤ 5 ∨ t = 7
```

**`FlatPlane.both`** · [Original line 47](https://github.com/Ranbaixin/three-weight-code-involutions/blob/bf874f1c308772527960d20506abfce3b35f74b4/results/flat-extensions/ExtensionChallenge.lean#L47) · [Lean Pool #1532](https://github.com/LeanPool/lean-pool/blob/5436a7dbad71c502eb3912099bb7fe9bb79008ea/LeanPool/Distance42/Submission.lean#L53)

```lean
theorem both :
    ∃ c : Fin 48 → W, (∀ j, c j ≠ 0) ∧
      (∀ x : W, x ≠ 0 → wt (fun j => eval8 (c j)) x = 20 ∨
        wt (fun j => eval8 (c j)) x = 24 ∨ wt (fun j => eval8 (c j)) x = 28) ∧
      HasPlane c 7 ∧ HasPlane c 5
```

**`FlatGap.doubles`** · [Original line 85](https://github.com/Ranbaixin/three-weight-code-involutions/blob/bf874f1c308772527960d20506abfce3b35f74b4/results/flat-extensions/ExtensionChallenge.lean#L85) · [Lean Pool #1532](https://github.com/LeanPool/lean-pool/blob/5436a7dbad71c502eb3912099bb7fe9bb79008ea/LeanPool/Distance42/Submission.lean#L61)

```lean
theorem doubles [Fintype (V →ₗ[ZMod 2] ZMod 2)] :
    (∀ a, FlatMoments.multiplicity i a ≤ 2) ∧
    (univ.filter fun a => FlatMoments.multiplicity i a = 2).card = count i 28 ∧
    (count i 28 ≤ 5 ∨ count i 28 = 7)
```

**`FlatGap.fano`** · [Original line 90](https://github.com/Ranbaixin/three-weight-code-involutions/blob/bf874f1c308772527960d20506abfce3b35f74b4/results/flat-extensions/ExtensionChallenge.lean#L90) · [Lean Pool #1532](https://github.com/LeanPool/lean-pool/blob/5436a7dbad71c502eb3912099bb7fe9bb79008ea/LeanPool/Distance42/Submission.lean#L72)

```lean
theorem fano (t : count i 28 = 7) :
    ∃ W : Submodule (ZMod 2) V, Module.finrank (ZMod 2) W = 3 ∧
      ∀ x, weight i x = 24 ↔ x ∈ W ∧ x ≠ 0
```

**`FlatGap.all_matched`** · [Original line 94](https://github.com/Ranbaixin/three-weight-code-involutions/blob/bf874f1c308772527960d20506abfce3b35f74b4/results/flat-extensions/ExtensionChallenge.lean#L94) · [Lean Pool #1532](https://github.com/LeanPool/lean-pool/blob/5436a7dbad71c502eb3912099bb7fe9bb79008ea/LeanPool/Distance42/Submission.lean#L82)

```lean
theorem all_matched (t : count i 28 = 7) (a : V →ₗ[ZMod 2] ZMod 2)
    (ha : FlatMoments.multiplicity i a = 2) :
    partialCount i a 24 = 3 ∧ partialCount i a 28 = 1
```

**`FlatPlane.spectrum`** · [Original line 53](https://github.com/Ranbaixin/three-weight-code-involutions/blob/bf874f1c308772527960d20506abfce3b35f74b4/results/flat-extensions/ExtensionChallenge.lean#L53) · [Lean Pool #1532](https://github.com/LeanPool/lean-pool/blob/5436a7dbad71c502eb3912099bb7fe9bb79008ea/LeanPool/Distance42/Submission.lean#L92)

```lean
theorem spectrum (t : ℕ) :
    (∃ c : Fin 48 → W, (∀ j, c j ≠ 0) ∧
      (∀ x : W, x ≠ 0 → wt (fun j => eval8 (c j)) x = 20 ∨
        wt (fun j => eval8 (c j)) x = 24 ∨ wt (fun j => eval8 (c j)) x = 28) ∧
      HasPlane c t) ↔ t ≤ 5 ∨ t = 7
```
