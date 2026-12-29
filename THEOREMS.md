# Compared declarations

Each block reproduces a signature from the independent challenge. Read the linked challenge for its definitions, imports, namespaces, local notation, variables and instances. The declarations are excerpts. Build the solution module to check the proofs.

Overlapping results, auxiliary declarations and specializations can occur in multiple targets. Counts here describe comparisons only.

## Z08a · Cubic signs and their sections

### B1 · Four affine classes of cubic signs with 164 positive values in nine variables

On the nine-dimensional binary space, signs with total sum -184 and quadratic multiplicative first differences fall into exactly four classes under invertible affine changes of input. The four representatives are distinguished by their Walsh spectra. For a sign g the weight-164 Boolean function is (1+g)/2.

[Mathematical argument](components/B1/README.md) · [Challenge](components/B1/ExactChallenge.lean) · [Proof entry](components/B1/ExactSolution.lean) · [Comparison targets](components/B1/comparator.json)

**`ThreeWeight.Unrestricted.Four.exact_classification`** · [Original line 59](https://github.com/Ranbaixin/three-weight-code-involutions/blob/20f65804df4f29a3df11abf5afcaf6beea2726ee/results/exact48/ExactChallenge.lean#L59) · [Lean Pool #1588](https://github.com/LeanPool/lean-pool/blob/18332da1194ce2958cb384e031b58880a9305fa4/LeanPool/BinaryThreeWeight/Submission.lean#L65)

```lean
theorem exact_classification :
    catalog.card=4 ∧
    (∀ i ∈ catalog, admissible (representative i)) ∧
    ∀ g : V → ℤ, admissible g → ∃! i, i ∈ catalog ∧ represents g i
```

### B6R · Six-dimensional sections of cubic signs of sum -184

A sign has values +1 and -1. Cubic and quadratic mean degree at most three and two, respectively, in the binary exponent. Write D_v g(x) = g(x+v)g(x). A nine-bit cubic sign g of sum -184 has an affine six-dimensional section of sum -36. Its parameter space splits as a direct sum U + W of two three-dimensional subspaces. There are distinguished points a in U and b in W. The sign at (r,s) is positive exactly when exactly one of r = a and s = b holds. It is negative at (a,b). For each nonzero direction v with autocorrelation 256 and radical of D_v g of size 128, after translating g there exist independent linear forms A,B vanishing on v for which D_v g is negative precisely at A=B=0. A third form L satisfies L(v)=1. In the other three fibres of (A,B), there exist six-dimensional sections parallel to the common kernel of A,B,L whose sums are (-36,-36,-20) or (-36,-28,-28) up to permutation. For three six-bit cubic signs f,g,h with pointwise products fg and fh quadratic, if their sums are in nondecreasing order and total -92, the ordered sum triple is (-36,-36,-20) or (-36,-28,-28). Pointwise multiplication of a six-bit cubic sign by a quadratic sign preserves its integer sign sum modulo 8.

[Mathematical argument](components/B6R/README.md) · [Challenge](components/B6R/TwistChallenge.lean) · [Proof entry](components/B6R/TwistSolution.lean) · [Comparison targets](components/B6R/comparator.json)

**`SliceStatement.Unrestricted.Twist.six_split`** · [Original line 88](https://github.com/Ranbaixin/three-weight-code-involutions/blob/eb1a92e5d3e83e8ee8245fb05d8d3264d148740d/results/twist48/TwistChallenge.lean#L88) · [Lean Pool #1588](https://github.com/LeanPool/lean-pool/blob/18332da1194ce2958cb384e031b58880a9305fa4/LeanPool/BinaryThreeWeight/Submission.lean#L76)

```lean
theorem six_split (g : V → ℤ) (s : IsSign g) (q : ∀ v, IsQuad (diff g v))
    (total : ∑ i, g i = -184) :
    ∃ (L : Six →ₗ[ZMod 2] V) (x : V), Function.Injective L ∧
      SmallCubic (cut g L x) ∧ SmallCubic.Shape (cut g L x)
```

**`SliceStatement.Unrestricted.Twist.profiles_at`** · [Original line 93](https://github.com/Ranbaixin/three-weight-code-involutions/blob/eb1a92e5d3e83e8ee8245fb05d8d3264d148740d/results/twist48/TwistChallenge.lean#L93) · [Lean Pool #1588](https://github.com/LeanPool/lean-pool/blob/18332da1194ce2958cb384e031b58880a9305fa4/LeanPool/BinaryThreeWeight/Submission.lean#L84)

```lean
theorem profiles_at {g : V → ℤ} (s : IsSign g) (q : ∀ v, IsQuad (diff g v))
    (total : ∑ i, g i = -184) {u : V} (m : Marked g u 128) :
    ∃ (w x y z : V) (a b l : Frequency) (e : Six ≃ₗ[ZMod 2] ↥(flat a b l)),
      let f := fun v => g (w+v)
      let L := (flat a b l).subtype.comp e.toLinearMap
      Plane f u a b ∧ l u = 1 ∧ (a x=1 ∧ b x=0) ∧ (a y=0 ∧ b y=1) ∧
      (a z=1 ∧ b z=1) ∧ profile (weightSum f L x) (weightSum f L y) (weightSum f L z)
```

**`SliceStatement.Unrestricted.Twist.triples`** · [Original line 101](https://github.com/Ranbaixin/three-weight-code-involutions/blob/eb1a92e5d3e83e8ee8245fb05d8d3264d148740d/results/twist48/TwistChallenge.lean#L101) · [Lean Pool #1588](https://github.com/LeanPool/lean-pool/blob/18332da1194ce2958cb384e031b58880a9305fa4/LeanPool/BinaryThreeWeight/Submission.lean#L95)

```lean
theorem triples {f g h : Six → ℤ} (sf : IsSign f) (sg : IsSign g) (sh : IsSign h)
    (cf : ∀ u, IsQuad (diff f u)) (cg : ∀ u, IsQuad (diff g u)) (ch : ∀ u, IsQuad (diff h u))
    (fg : IsQuad (fun x => f x*g x)) (fh : IsQuad (fun x => f x*h x))
    (ord : (∑ x, f x) ≤ ∑ x, g x) (ord' : (∑ x, g x) ≤ ∑ x, h x)
    (total : (∑ x, f x) + (∑ x, g x) + (∑ x, h x) = -92) :
    (∑ x, f x) = -36 ∧ (((∑ x, g x) = -36 ∧ (∑ x, h x) = -20) ∨
      ((∑ x, g x) = -28 ∧ (∑ x, h x) = -28))
```

**`SliceStatement.Unrestricted.Twist.bias`** · [Original line 109](https://github.com/Ranbaixin/three-weight-code-involutions/blob/eb1a92e5d3e83e8ee8245fb05d8d3264d148740d/results/twist48/TwistChallenge.lean#L109) · [Lean Pool #1588](https://github.com/LeanPool/lean-pool/blob/18332da1194ce2958cb384e031b58880a9305fa4/LeanPool/BinaryThreeWeight/Submission.lean#L107)

```lean
theorem bias {f q : Six → ℤ}
    (s : IsSign f) (h : ∀ u, IsQuad (diff f u)) (t : IsSign q) (k : IsQuad q) :
    (8 : ℤ) ∣ (∑ x, f x * q x) - ∑ x, f x
```

## Z08b · Heavy words and frequency spectra at length 42

### B16 · Weight 28 in binary codes of length 42 and minimum distance at least 20

Consider binary linear codes of length 42 and minimum distance at least 20. A word of weight at least 32 forces at most four words of weight 28, with equality examples in dimensions five and six. In dimension six the possible counts are zero through five and seven. A count of at least six forces full support and exactly 49, 7 and 7 words of weights 20, 24 and 28. No divisibility, support, projectivity or symmetry hypothesis is imposed.

[Mathematical argument](components/B16/README.md) · [Challenge](components/B16/DistanceChallenge.lean) · [Proof entry](components/B16/Distance42.lean) · [Comparison targets](components/B16/comparator.json)

**`FlatGap.high_weight_four`** · [Original line 27](https://github.com/Ranbaixin/three-weight-code-involutions/blob/9751004c469015f77bfb67bb945adad39dc65884/results/distance42/DistanceChallenge.lean#L27) · [Lean Pool #1532](https://github.com/LeanPool/lean-pool/blob/5436a7dbad71c502eb3912099bb7fe9bb79008ea/LeanPool/Distance42/Submission.lean#L101)

```lean
theorem high_weight_four {V : Type} [AddCommGroup V] [Module (ZMod 2) V] [Fintype V]
    (i : Fin 42 → (V →ₗ[ZMod 2] ZMod 2))
    (hw : ∀ x, x ≠ 0 → 20 ≤ weight i x) (u : V) (hu : 32 ≤ weight i u) :
    count i 28 ≤ 4
```

**`FlatGap.four_attained`** · [Original line 32](https://github.com/Ranbaixin/three-weight-code-involutions/blob/9751004c469015f77bfb67bb945adad39dc65884/results/distance42/DistanceChallenge.lean#L32) · [Lean Pool #1532](https://github.com/LeanPool/lean-pool/blob/5436a7dbad71c502eb3912099bb7fe9bb79008ea/LeanPool/Distance42/Submission.lean#L108)

```lean
theorem four_attained :
    ∃ i : Fin 42 → ((Fin 5 → ZMod 2) →ₗ[ZMod 2] ZMod 2),
      (∀ x, x ≠ 0 → 20 ≤ weight i x) ∧ (∃ u, weight i u = 32) ∧ count i 28 = 4
```

**`FlatGap.four_attained_six`** · [Original line 36](https://github.com/Ranbaixin/three-weight-code-involutions/blob/9751004c469015f77bfb67bb945adad39dc65884/results/distance42/DistanceChallenge.lean#L36) · [Lean Pool #1532](https://github.com/LeanPool/lean-pool/blob/5436a7dbad71c502eb3912099bb7fe9bb79008ea/LeanPool/Distance42/Submission.lean#L114)

```lean
theorem four_attained_six :
    ∃ i : Fin 42 → ((Fin 6 → ZMod 2) →ₗ[ZMod 2] ZMod 2),
      (∀ x, x ≠ 0 → 20 ≤ weight i x) ∧ (∃ u, weight i u = 32) ∧ count i 28 = 4
```

**`FlatGap.rigidity`** · [Original line 40](https://github.com/Ranbaixin/three-weight-code-involutions/blob/9751004c469015f77bfb67bb945adad39dc65884/results/distance42/DistanceChallenge.lean#L40) · [Lean Pool #1532](https://github.com/LeanPool/lean-pool/blob/5436a7dbad71c502eb3912099bb7fe9bb79008ea/LeanPool/Distance42/Submission.lean#L120)

```lean
theorem rigidity {V : Type} [AddCommGroup V] [Module (ZMod 2) V] [Fintype V]
    (i : Fin 42 → (V →ₗ[ZMod 2] ZMod 2))
    (hd : Fintype.card V = 64) (hw : ∀ x, x ≠ 0 → 20 ≤ weight i x)
    (ht : 6 ≤ count i 28) :
    (∀ j, i j ≠ 0) ∧ count i 20 = 49 ∧ count i 24 = 7 ∧ count i 28 = 7 ∧
    (∀ x, x ≠ 0 → weight i x = 20 ∨ weight i x = 24 ∨ weight i x = 28)
```

**`FlatGap.distance_spectrum`** · [Original line 47](https://github.com/Ranbaixin/three-weight-code-involutions/blob/9751004c469015f77bfb67bb945adad39dc65884/results/distance42/DistanceChallenge.lean#L47) · [Lean Pool #1532](https://github.com/LeanPool/lean-pool/blob/5436a7dbad71c502eb3912099bb7fe9bb79008ea/LeanPool/Distance42/Submission.lean#L130)

```lean
theorem distance_spectrum (t : ℕ) :
    (∃ i : Fin 42 → ((Fin 6 → ZMod 2) →ₗ[ZMod 2] ZMod 2),
      (∀ x, x ≠ 0 → 20 ≤ weight i x) ∧ count i 28 = t) ↔ t ≤ 5 ∨ t = 7
```

### B17 · The joint spectrum of a heavy word and the positive weight-28 frequency in length 42

In a binary linear code of length 42 with minimum distance at least 20, suppose there are t > 0 words of weight 28 and a word of weight h at least 32. The latter is unique. The attainable triples (h,t,k), where k is the dimension, are exactly h = 32 with 1 <= t <= 4 and t+1 <= k <= 6, or t = 1 with 2 <= k <= 5 for h = 33 or 34, 2 <= k <= 4 for h = 35, or 2 <= k <= 6 for h = 36. Zero and repeated columns are allowed.

[Mathematical argument](components/B17/README.md) · [Challenge](components/B17/HeavyChallenge.lean) · [Proof entry](components/B17/HeavySpectrum.lean) · [Comparison targets](components/B17/comparator.json)

**`HeavySpectrum.spectrum`** · [Original line 30](https://github.com/Ranbaixin/three-weight-code-involutions/blob/251a294fe87b3eaf2bb4e3abfbe304702c2e404d/results/heavy42/HeavyChallenge.lean#L30) · [Lean Pool #1532](https://github.com/LeanPool/lean-pool/blob/5436a7dbad71c502eb3912099bb7fe9bb79008ea/LeanPool/Distance42/Submission.lean#L136)

```lean
theorem spectrum (k t h : ℕ) (ht : 0 < t) (hh : 32 ≤ h) :
    (∃ i : Fin 42 → ((Fin k → ZMod 2) →ₗ[ZMod 2] ZMod 2),
      (∀ x, x ≠ 0 → 20 ≤ weight i x) ∧ (∃ u, weight i u = h) ∧ count i 28 = t) ↔
    (h = 32 ∧ 1 ≤ t ∧ t ≤ 4 ∧ t + 1 ≤ k ∧ k ≤ 6) ∨
    ((h = 33 ∨ h = 34) ∧ t = 1 ∧ 2 ≤ k ∧ k ≤ 5) ∨
    (h = 35 ∧ t = 1 ∧ 2 ≤ k ∧ k ≤ 4) ∨
    (h = 36 ∧ t = 1 ∧ 2 ≤ k ∧ k ≤ 6)
```

**`HeavySpectrum.projected`** · [Original line 38](https://github.com/Ranbaixin/three-weight-code-involutions/blob/251a294fe87b3eaf2bb4e3abfbe304702c2e404d/results/heavy42/HeavyChallenge.lean#L38) · [Lean Pool #1532](https://github.com/LeanPool/lean-pool/blob/5436a7dbad71c502eb3912099bb7fe9bb79008ea/LeanPool/Distance42/Submission.lean#L147)

```lean
theorem projected (k t : ℕ) (ht : 0 < t) :
    (∃ i : Fin 42 → ((Fin k → ZMod 2) →ₗ[ZMod 2] ZMod 2),
      (∀ x, x ≠ 0 → 20 ≤ weight i x) ∧ (∃ u, 32 ≤ weight i u) ∧ count i 28 = t) ↔
    t ≤ 4 ∧ t + 1 ≤ k ∧ k ≤ 6
```

**`HeavySpectrum.unique`** · [Original line 43](https://github.com/Ranbaixin/three-weight-code-involutions/blob/251a294fe87b3eaf2bb4e3abfbe304702c2e404d/results/heavy42/HeavyChallenge.lean#L43) · [Lean Pool #1532](https://github.com/LeanPool/lean-pool/blob/5436a7dbad71c502eb3912099bb7fe9bb79008ea/LeanPool/Distance42/Submission.lean#L155)

```lean
theorem unique {V : Type} [AddCommGroup V] [Module (ZMod 2) V] [Fintype V]
    (i : Fin 42 → (V →ₗ[ZMod 2] ZMod 2)) (hw : ∀ x, x ≠ 0 → 20 ≤ weight i x)
    (ht : 0 < count i 28) (u v : V) (hu : 32 ≤ weight i u) (hv : 32 ≤ weight i v) :
    u = v
```

## Z08c · General moments and sharp dimension families

### B8R2 · Dimension and divisibility obstructions for binary central weight sets

All six results concern binary linear codes. Let C be a subspace of the binary vector space of length n and let k be its dimension over the two-element field. Put N = 2^k and F(x) = n - 2 wt(x), where wt is Hamming weight. Suppose one integer b satisfies F(x) = 0 or F(x)^2 = 2b for every nonzero x in C. Then N(2n^2 - (b+1)^2) <= n^4 - 2bn^2. Under the same hypothesis, if n is even then 2N divides n^3 - 2bn.

[Mathematical argument](components/B8R2/README.md) · [Challenge](components/B8R2/CentralChallenge.lean) · [Proof entry](components/B8R2/CentralSolution.lean) · [Comparison targets](components/B8R2/comparator.json)

**`ThreeWeight.General.dimension_obstruction`** · [Original line 16](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b3d9404e59256f296b92d05609049e7417ad46c5/results/central-moments/CentralChallenge.lean#L16) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L361) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L1033)

```lean
theorem dimension_obstruction (b : ℤ)
    (hw : ∀ x : C, x ≠ 0 → (n:ℤ)-2*(wt x.val : ℤ) = 0 ∨ ((n:ℤ)-2*(wt x.val : ℤ))^2 = 2*b) :
    (2:ℤ) ^ Module.finrank (ZMod 2) C * (2*(n:ℤ)^2-(b+1)^2) ≤
      (n:ℤ)^4 - 2*b*(n:ℤ)^2
```

**`ThreeWeight.General.cubic_divisibility`** · [Original line 21](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b3d9404e59256f296b92d05609049e7417ad46c5/results/central-moments/CentralChallenge.lean#L21) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L369) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L1041)

```lean
theorem cubic_divisibility (b : ℤ) (even : Even (n:ℤ))
    (hw : ∀ x : C, x ≠ 0 → (n:ℤ)-2*(wt x.val : ℤ) = 0 ∨ ((n:ℤ)-2*(wt x.val : ℤ))^2 = 2*b) :
    (2:ℤ) * 2^Module.finrank (ZMod 2) C ∣ (n:ℤ)^3 - 2*b*n
```

**`ThreeWeight.General.length32`** · [Original line 25](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b3d9404e59256f296b92d05609049e7417ad46c5/results/central-moments/CentralChallenge.lean#L25) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L376) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L1048)

```lean
theorem length32 (C : Space 32)
    (hw : ∀ x : C, x ≠ 0 → wt x.val = 12 ∨ wt x.val = 16 ∨ wt x.val = 20) :
    Module.finrank (ZMod 2) C ≤ 10
```

**`ThreeWeight.General.length40`** · [Original line 29](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b3d9404e59256f296b92d05609049e7417ad46c5/results/central-moments/CentralChallenge.lean#L29) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L382) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L1054)

```lean
theorem length40 (C : Space 40)
    (hw : ∀ x : C, x ≠ 0 → wt x.val = 16 ∨ wt x.val = 20 ∨ wt x.val = 24) :
    Module.finrank (ZMod 2) C ≤ 10
```

**`ThreeWeight.General.length96`** · [Original line 33](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b3d9404e59256f296b92d05609049e7417ad46c5/results/central-moments/CentralChallenge.lean#L33) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L388) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L1060)

```lean
theorem length96 (C : Space 96)
    (hw : ∀ x : C, x ≠ 0 → wt x.val = 40 ∨ wt x.val = 48 ∨ wt x.val = 56) :
    Module.finrank (ZMod 2) C ≤ 12
```

**`ThreeWeight.General.ruledOut`** · [Original line 37](https://github.com/Ranbaixin/three-weight-code-involutions/blob/b3d9404e59256f296b92d05609049e7417ad46c5/results/central-moments/CentralChallenge.lean#L37) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L394) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L1066)

```lean
theorem ruledOut (n k t : ℕ)
    (par : (n,k,t) ∈ ([(120, 12, 24), (160, 13, 16), (168, 13, 24), (192, 12, 24), (192, 14, 16), (216, 13, 24), (24, 12, 8), (32, 11, 8), (64, 14, 16), (72, 12, 24), (96, 13, 16)] : List (ℕ × ℕ × ℕ)))
    (C : Space n) (dim : k ≤ Module.finrank (ZMod 2) C)
    (hw : ∀ x : C, x ≠ 0 → wt x.val = (n-t)/2 ∨ wt x.val = n/2 ∨ wt x.val = (n+t)/2) :
    False
```

### B12 · Sharp dimensions of binary codes of length t(t-1) with three allowed weights

Let t = 2^u for u at least three and n = t(t-1). Binary linear codes of length n whose nonzero weights lie in {(n-t)/2, n/2, (n+t)/2} have maximum dimension 3u, even with zero or repeated columns. Under the additional requirements of projectivity and occurrence of all three weights, dimension k is attainable exactly for 2u < k <= 3u.

[Mathematical argument](components/B12/README.md) · [Challenge](components/B12/FamilyChallenge.lean) · [Proof entry](components/B12/ExactRange.lean) · [Comparison targets](components/B12/comparator.json)

**`ThreeWeight.General.Pairs.maximum`** · [Original line 28](https://github.com/Ranbaixin/three-weight-code-involutions/blob/5b32b9dbdf925235100af43c76c2f71bd57337f9/results/pair-spectrum/FamilyChallenge.lean#L28) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L405) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L1077)

```lean
theorem maximum (u t n : ℕ) (hu : 3 ≤ u) (ht : t = 2^u) (hn : n = t*(t-1)) :
    IsGreatest {k | ∃ C : Space n, Module.finrank (ZMod 2) C = k ∧ profile t n C} (3*u)
```

**`ThreeWeight.General.Pairs.spectrum`** · [Original line 31](https://github.com/Ranbaixin/three-weight-code-involutions/blob/5b32b9dbdf925235100af43c76c2f71bd57337f9/results/pair-spectrum/FamilyChallenge.lean#L31) · [Lean Pool #1584](https://github.com/LeanPool/lean-pool/blob/b65a360b185d0abe4fce112b5b5e31ebc5ca9733/LeanPool/ShortBinaryCodes/Submission.lean#L410) · [Lean Pool #1728](https://github.com/LeanPool/lean-pool/blob/a879220b5004d95aebe041948b493dca9e623472/LeanPool/ShortBinaryCodes/Submission.lean#L1083)

```lean
theorem spectrum (u t n : ℕ) (hu : 3 ≤ u) (ht : t = 2^u) (hn : n = t*(t-1))
    (k : ℕ) :
    (∃ C : Space n, Module.finrank (ZMod 2) C = k ∧ profile t n C ∧
      distinct C ∧ allThree t n C) ↔ 2*u < k ∧ k ≤ 3*u
```
