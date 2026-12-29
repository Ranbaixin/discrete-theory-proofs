# Compared declarations

Each block reproduces a signature from the independent challenge. Read the linked challenge for its definitions, imports, namespaces, local notation, variables and instances. The declarations are excerpts. Build the solution module to check the proofs.

Overlapping results, auxiliary declarations and specializations can occur in multiple targets. Counts here describe comparisons only.

### B25 · Farthest cosets of punctured binary simplex codes

This Lean 4 library proves formulas for the covering radius and number of farthest cosets of binary linear codes of dimension r ≥ 15 and length N − k, where N = 2^r and 1 ≤ k ≤ r. The coordinate functionals must be nonzero and pairwise distinct. The radius is N/2 − k. For k < r there is one farthest coset. For k = r let T be the missing nonzero functionals and Q = N/4. The count is 1 + 5Q when T is linearly independent, 1 + 3Q² when T has rank r − 2 and sum zero, and 1 otherwise. Counts use fixed coordinates. Each coset contributes N words. A second theorem gives exactly these three attainable counts as the deletion set varies in any one r-dimensional binary space.

The earlier edition (70fca29421f5) and the source used here (545de9f6c39a) were already public on GitHub. Both present the same two results. This archive packages the latter project and adds verification and citation files.

[Mathematical argument](components/B25/README.md) · [Challenge](components/B25/Challenge.lean) · [Proof entry](components/B25/Solution.lean) · [Comparison targets](components/B25/comparator.json)

**`PuncturedSimplex.exact_counts`** · [Original line 35](https://github.com/Ranbaixin/three-weight-code-involutions/blob/545de9f6c39a363af142080f3f0cd23e7b8b3e45/results/simplex-cosets/Challenge.lean#L35)

```lean
theorem exact_counts (C : Submodule (ZMod 2) (I → ZMod 2))
    (nz : ∀ i : I, (LinearMap.proj i).comp C.subtype ≠ 0)
    (inj : Function.Injective (fun i : I => (LinearMap.proj i).comp C.subtype))
    (rank : Module.finrank (ZMod 2) C = r) (hr : 15 ≤ r)
    (hk : 1 ≤ k) (few : k ≤ r) (length : Fintype.card I = 2^r-k) :
    let N := 2^r
    let q := N/2-k
    let _ := Fintype.ofFinite C
    let _ := PuncturedSimplex.StatementIndex.allForms (V := C)
    let T := (univ : Finset (C →ₗ[ZMod 2] ZMod 2)) \
      insert 0 (univ.image fun i : I => (LinearMap.proj i).comp C.subtype)
    let h := Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (↑T : Set (C →ₗ[ZMod 2] ZMod 2)))
    let m := if k=r then
      if LinearIndependent (ZMod 2) (fun x : T => x.val) then 1+5*(N/4)
      else if h=r-2 ∧ (∑ x ∈ T, x)=0 then 1+3*(N/4)^2 else 1
      else 1
    let W := univ.filter fun y : I → ZMod 2 =>
      ∀ x ∈ C, q ≤ (univ.filter fun i => y i ≠ x i).card
    ((∀ y : I → ZMod 2, ∃ x ∈ C, (univ.filter fun i => y i ≠ x i).card ≤ q) ∧
      ∃ y : I → ZMod 2, ∀ x ∈ C, q ≤ (univ.filter fun i => y i ≠ x i).card) ∧
      (W.image fun y => {w | w-y ∈ C}).card = m ∧ W.card = N*m
```

**`PuncturedSimplex.check_spectrum`** · [Original line 70](https://github.com/Ranbaixin/three-weight-code-involutions/blob/545de9f6c39a363af142080f3f0cd23e7b8b3e45/results/simplex-cosets/Challenge.lean#L70)

```lean
theorem check_spectrum (r m : ℕ) (rank : Module.finrank (ZMod 2) V = r) (hr : 15 ≤ r) :
    (∃ T : Finset V, 0 ∉ T ∧ T.card = r-1 ∧
      from_words (Subtype.val : (univ \ insert 0 T : Finset V) → V) (2^r/2-r) = m) ↔
    m = 1 ∨ m = 1 + 5 * (2^r / 4) ∨ m = 1 + 3 * (2^r / 4)^2
```

## Proof entry points

- `PuncturedSimplex.exact_counts` · [Solution line 37](https://github.com/Ranbaixin/three-weight-code-involutions/blob/545de9f6c39a363af142080f3f0cd23e7b8b3e45/results/simplex-cosets/Solution.lean#L37)
- `PuncturedSimplex.check_spectrum` · [Solution line 79](https://github.com/Ranbaixin/three-weight-code-involutions/blob/545de9f6c39a363af142080f3f0cd23e7b8b3e45/results/simplex-cosets/Solution.lean#L79)

## Lean Pool crosswalk

Lean Pool carries a related port of the earlier source edition. The two comparison targets correspond to the results in this B25 archive. The port uses Lean 4.36.0. The archive continues to reproduce the B25 sources with Lean 4.35.0. No Lean Pool code is bundled here.

The port identifies the [earlier source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/70fca29421f52ee555c1182f27f834a3fc81eaaf) as its input. Compare its [project](https://github.com/LeanPool/lean-pool/tree/15d6890b16f2c6429f9c08bb1e0d1d7bf8d2dc8d/LeanPool/PuncturedSimplex) at the recorded merge and the [pull request](https://github.com/LeanPool/lean-pool/pull/1719). The links below point to that merge.

| B25 comparison root | Ported implementation | Lean Pool submission |
| --- | --- | --- |
| `PuncturedSimplex.exact_counts` | [implementation](https://github.com/LeanPool/lean-pool/blob/15d6890b16f2c6429f9c08bb1e0d1d7bf8d2dc8d/LeanPool/PuncturedSimplex/Solution.lean#L35) | [`LeanPool.PuncturedSimplex.Submission.problem_exact_counts`](https://github.com/LeanPool/lean-pool/blob/15d6890b16f2c6429f9c08bb1e0d1d7bf8d2dc8d/LeanPool/PuncturedSimplex/Submission.lean#L24) |
| `PuncturedSimplex.check_spectrum` | [implementation](https://github.com/LeanPool/lean-pool/blob/15d6890b16f2c6429f9c08bb1e0d1d7bf8d2dc8d/LeanPool/PuncturedSimplex/Solution.lean#L80) | [`LeanPool.PuncturedSimplex.Submission.problem_check_spectrum`](https://github.com/LeanPool/lean-pool/blob/15d6890b16f2c6429f9c08bb1e0d1d7bf8d2dc8d/LeanPool/PuncturedSimplex/Submission.lean#L49) |

B25 embeds the finite indexing of binary linear forms in the challenge and solution. The earlier edition and the port use the shared index. The helper named `from_words` in both original editions is `fromWords` in the port. The exercise for the first result makes a set element type explicit. These two rows identify the existing results. They do not count as additional theorems.
