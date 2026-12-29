# Compared declarations

Each block reproduces a signature from the independent challenge. Read the linked challenge for its definitions, imports, namespaces, local notation, variables and instances. The declarations are excerpts. Build the solution module to check the proofs.

Overlapping results, auxiliary declarations and specializations can occur in multiple targets. Counts here describe comparisons only.

### F1 · Common suffixes and the exact state complexity of Fibonacci shifts

For a shift s at least two of length k, the minimum number of states on most-significant-digit-first Zeckendorf inputs is k plus the least Fibonacci index in F(k+2)-1-s, using k for zero deficit. Shifts zero and one need two and three states. Two fixed ten-dimensional nonnegative integer matrices compute these minima from the digits of the shift, including leading zeros. Requiring rejection of every illegal input leaves the minima unchanged.

[Mathematical argument](components/F1/README.md) · [Challenge](components/F1/Challenge.lean) · [Proof entry](components/F1/Solution.lean) · [Comparison targets](components/F1/comparator.json)

**`FibShift.exact_msd`** · [Original line 44](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/39effc94c79cf8218fb2514ee0cf3827a934e4cc/results/fibonacci-msd/Challenge.lean#L44) · [Lean Pool #1525](https://github.com/LeanPool/lean-pool/blob/869c2f9382bc4f211ae677ae48fe31542261a837/LeanPool/FibonacciShifts/Submission.lean#L22) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L27)

```lean
theorem exact_msd (s : ℕ) (hs : 2 ≤ s) :
    let k := s.greatestFib - 1
    let d := fib (k+2) - 1 - s
    IsLeast {n : ℕ | ∃ A : Machine n, Generates A s}
      (k + d.zeckendorf.getLast?.getD k)
```

**`FibShift.small_msd`** · [Original line 51](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/39effc94c79cf8218fb2514ee0cf3827a934e4cc/results/fibonacci-msd/Challenge.lean#L51) · [Lean Pool #1525](https://github.com/LeanPool/lean-pool/blob/869c2f9382bc4f211ae677ae48fe31542261a837/LeanPool/FibonacciShifts/Submission.lean#L30) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L35)

```lean
theorem small_msd :
    IsLeast {n : ℕ | ∃ A : Machine n, Generates A 0} 2 ∧
    IsLeast {n : ℕ | ∃ A : Machine n, Generates A 1} 3
```

**`FibShift.fibonacci_regular`** · [Original line 60](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/39effc94c79cf8218fb2514ee0cf3827a934e4cc/results/fibonacci-msd/Challenge.lean#L60) · [Lean Pool #1525](https://github.com/LeanPool/lean-pool/blob/869c2f9382bc4f211ae677ae48fe31542261a837/LeanPool/FibonacciShifts/Submission.lean#L35) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L40)

```lean
theorem fibonacci_regular :
    ∃ (M : Bool → Fin 10 → Fin 10 → ℕ) (v t : Fin 10 → ℕ),
      ∀ w, OK w → IsLeast {n : ℕ | ∃ A : Machine n, Generates A (value w)}
        (∑ j, t j * act M v w j)
```

**`FibShift.exact_domain`** · [Original line 65](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/39effc94c79cf8218fb2514ee0cf3827a934e4cc/results/fibonacci-msd/Challenge.lean#L65) · [Lean Pool #1525](https://github.com/LeanPool/lean-pool/blob/869c2f9382bc4f211ae677ae48fe31542261a837/LeanPool/FibonacciShifts/Submission.lean#L41) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L46)

```lean
theorem exact_domain (s : ℕ) :
    ∃ n : ℕ, IsLeast {k : ℕ | ∃ A : Machine k, Generates A s} n ∧
      IsLeast {k : ℕ | ∃ A : Machine k, Generates A s ∧ ∀ w, ¬ OK w → run A w = none} n
```

**`FibShift.morphic_word`** · [Original line 75](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/39effc94c79cf8218fb2514ee0cf3827a934e4cc/results/fibonacci-msd/Challenge.lean#L75) · [Lean Pool #1525](https://github.com/LeanPool/lean-pool/blob/869c2f9382bc4f211ae677ae48fe31542261a837/LeanPool/FibonacciShifts/Submission.lean#L47) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L52)

```lean
theorem morphic_word (r : ℕ) :
    (fibPrefix r).length = fib (r+2) ∧
    ∀ i : ℕ, i < fib (r+2) →
      (fibPrefix r)[i]? = some (decide (i.zeckendorf.getLast? = some 2))
```

### F2 · The zero-extended state complexity of Fibonacci shifts has least linear dimension nine

A legal shift numeral is read most significant digit first, with arbitrary leading zeros and the empty word allowed. Its value in this series is the minimum state count of a partial output machine generating the shifted Fibonacci word on all legal position numerals. The series assigns zero to every shift numeral containing 11. Its least linear representation dimension over the nonnegative integers is nine. The lower bound uses a nine by nine Hankel submatrix with a verified right inverse modulo two.

[Mathematical argument](components/F2/README.md) · [Challenge](components/F2/HankelChallenge.lean) · [Proof entry](components/F2/Hankel.lean) · [Comparison targets](components/F2/comparator.json)

**`FibShift.ZeroExtension.minimal_dimension`** · [Original line 62](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/ede20e6a9c08dd05a027da039ea859802c85f6d4/results/fibonacci-nine/HankelChallenge.lean#L62) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L59)

```lean
theorem minimal_dimension : IsLeast Dimensions 9
```

### F3 · Linear dimensions six and nine for the state complexity of Fibonacci shifts

For a legal Zeckendorf shift word, take the least number of states of a partial output machine generating the shifted Fibonacci word on every legal position numeral. Input is most significant digit first, with arbitrary leading zeros and the empty word allowed. If invalid shift words are unconstrained, this function has least linear representation dimension six over the nonnegative integers. Over every nontrivial commutative ring, its natural-number values cast to the ring have least dimension six under that convention and nine if all invalid shift words must score zero.

[Mathematical argument](components/F3/README.md) · [Challenge](components/F3/OverChallenge.lean) · [Proof entry](components/F3/OverRing.lean) · [Comparison targets](components/F3/comparator.json)

**`FibShift.LegalSeries.minimal_dimension`** · [Original line 96](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/3ecc8af29d8cb07049d3b1058da9cb42ffe9fbab/results/fibonacci-ring/OverChallenge.lean#L96) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L63)

```lean
theorem minimal_dimension : IsLeast Dimensions 6
```

**`FibShift.Over.minimal_zero`** · [Original line 70](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/3ecc8af29d8cb07049d3b1058da9cb42ffe9fbab/results/fibonacci-ring/OverChallenge.lean#L70) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L67)

```lean
theorem minimal_zero (R : Type*) [CommRing R] [Nontrivial R] :
    IsLeast (ZeroDimensions R) 9
```

**`FibShift.Over.minimal_legal`** · [Original line 73](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/3ecc8af29d8cb07049d3b1058da9cb42ffe9fbab/results/fibonacci-ring/OverChallenge.lean#L73) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L72)

```lean
theorem minimal_legal (R : Type*) [CommRing R] [Nontrivial R] :
    IsLeast (LegalDimensions R) 6
```

### F4 · The distribution of state counts for shifts of the Fibonacci word

For k >= 2 and F(k+1) <= s < F(k+2), the least state count for shift s ranges from k+2 to 2k. Only the final shift attains 2k. For 2 <= j <= k, exactly F(k-j+2) shifts require at least k+j states. For 2 <= j < k, exactly F(k-j) require k+j states. The sum of the minima plus two is (k+2)F(k)+F(k+1). Partial machines read legal padded Zeckendorf position words most significant digit first.

[Mathematical argument](components/F4/README.md) · [Challenge](components/F4/DistributionChallenge.lean) · [Proof entry](components/F4/Distribution.lean) · [Comparison targets](components/F4/comparator.json)

**`FibShift.Distribution.bounds`** · [Original line 50](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4519c5a357499249b727accfb11424924063e07b/results/fib-distribution/DistributionChallenge.lean#L50) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L80)

```lean
theorem bounds (k s : ℕ) (hk : 2 ≤ k) (hs : s ∈ Ico (fib (k+1)) (fib (k+2))) :
    k+2 ≤ states s ∧ states s ≤ 2*k
```

**`FibShift.Distribution.endpoints`** · [Original line 53](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4519c5a357499249b727accfb11424924063e07b/results/fib-distribution/DistributionChallenge.lean#L53) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L85)

```lean
theorem endpoints (k : ℕ) (hk : 2 ≤ k) :
    (∃ s ∈ Ico (fib (k+1)) (fib (k+2)), states s = k+2) ∧
    states (fib (k+2)-1) = 2*k
```

**`FibShift.Distribution.last_iff`** · [Original line 57](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4519c5a357499249b727accfb11424924063e07b/results/fib-distribution/DistributionChallenge.lean#L57) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L91)

```lean
theorem last_iff (k s : ℕ) (hk : 2 ≤ k) (hs : s ∈ Ico (fib (k+1)) (fib (k+2))) :
    states s = 2*k ↔ s = fib (k+2)-1
```

**`FibShift.Distribution.tail`** · [Original line 60](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4519c5a357499249b727accfb11424924063e07b/results/fib-distribution/DistributionChallenge.lean#L60) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L96)

```lean
theorem tail (k j : ℕ) (hj : 2 ≤ j) (le : j ≤ k) :
    ((Ico (fib (k+1)) (fib (k+2))).filter (fun s => k+j ≤ states s)).card =
    fib (k-j+2)
```

**`FibShift.Distribution.frequency`** · [Original line 64](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4519c5a357499249b727accfb11424924063e07b/results/fib-distribution/DistributionChallenge.lean#L64) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L102)

```lean
theorem frequency (k j : ℕ) (hj : 2 ≤ j) (lt : j < k) :
    ((Ico (fib (k+1)) (fib (k+2))).filter (fun s => states s = k+j)).card =
    fib (k-j)
```

**`FibShift.Distribution.total`** · [Original line 68](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/4519c5a357499249b727accfb11424924063e07b/results/fib-distribution/DistributionChallenge.lean#L68) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L108)

```lean
theorem total (k : ℕ) (hk : 2 ≤ k) :
    (∑ s ∈ Ico (fib (k+1)) (fib (k+2)), states s) + 2 =
    (k+2)*fib k + fib (k+1)
```

### F5 · Exact counts and sums for Fibonacci shifts up to any cutoff

For each shift s from 2 through X, subtract its Zeckendorf length from the minimum number of states of a partial output machine reading legal padded positions most significant digit first. For every integer X >= 2 we give exact tail counts and the sum of these excesses, including when the final Fibonacci block is incomplete. Tails above the digit length K of X vanish. For K >= 3 a correction word of weight h occurs for some cutoff of length K exactly when 2h+2 <= K.

[Mathematical argument](components/F5/README.md) · [Challenge](components/F5/AggregateChallenge.lean) · [Proof entry](components/F5/Aggregate.lean) · [Comparison targets](components/F5/comparator.json)

**`FibShift.Distribution.all_prefixes`** · [Original line 55](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/91e939f73808391b7521237fceb88a0fe1583f18/results/fibonacci-prefix/AggregateChallenge.lean#L55) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L114)

```lean
theorem all_prefixes (X : ℕ) (l : 2 ≤ X) :
    let K := X.greatestFib - 1
    (X+1 = fib (K+2) ∧
      (∀ j, 2 ≤ j → j ≤ K → counts (X+1) j + 2 = fib (K-j+4)) ∧
      mass X + 2*K + 1 = 2*(X-1) + fib (K+3)) ∨
    (∃ z : Word, OK z ∧ z.length = K-2 ∧ X+2+value z = fib (K+2) ∧
      (∀ j, 2 ≤ j → j ≤ K → counts (X+1) j + 3 + value (z.drop (j-2)) = fib (K-j+4)) ∧
      mass X + 3*(K-2) + ev 3 z + 5 =
        2*(X-1) + fib (K+3) + 2*(z.filter id).length)
```

**`FibShift.Distribution.outside`** · [Original line 65](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/91e939f73808391b7521237fceb88a0fe1583f18/results/fibonacci-prefix/AggregateChallenge.lean#L65) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L126)

```lean
theorem outside (X j : ℕ) (l : 2 ≤ X) (hj : X.greatestFib-1 < j) :
    counts (X+1) j = 0
```

**`FibShift.Distribution.cutoff_weights`** · [Original line 68](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/91e939f73808391b7521237fceb88a0fe1583f18/results/fibonacci-prefix/AggregateChallenge.lean#L68) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L131)

```lean
theorem cutoff_weights (k h : ℕ) (hk : 3 ≤ k) :
    (∃ X ∈ Ico (fib (k+1)) (fib (k+2)), ∃ z : Word, OK z ∧ z.length = k-2 ∧
        X + 2 + value z = fib (k+2) ∧ (z.filter id).length = h) ↔ 2*h+2 ≤ k
```

### F6 · Linear dimensions of Fibonacci shift counts over commutative semirings

The series takes a legal shift to the minimum state count of its shifted Fibonacci generator. Over a nontrivial commutative semiring distinguishing successive natural numbers the minimum linear dimensions are six for unrestricted illegal shifts and nine for the zero extension. For any nontrivial commutative semiring, even without the separation assumption, the former minimum is one exactly when 3 = 4 in the semiring. When 4 = 5 the zero extension needs exactly two coordinates, and the unrestricted minimum is two if 3 differs from 4.

[Mathematical argument](components/F6/README.md) · [Challenge](components/F6/ThresholdChallenge.lean) · [Proof entry](components/F6/SharpCount.lean) · [Comparison targets](components/F6/comparator.json)

**`FibShift.Over.zero_separated`** · [Original line 72](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/333ed3351e4d861eb4aee74f33034c6c95802286/results/fib-threshold/ThresholdChallenge.lean#L72) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L137)

```lean
theorem zero_separated (R : Type u_2) [CommSemiring R]
    (sep : ∀ z : ℕ, ((z + 1 : ℕ) : R) ≠ (z : R)) :
    IsLeast (ZeroDimensions R) 9
```

**`FibShift.Over.legal_separated`** · [Original line 76](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/333ed3351e4d861eb4aee74f33034c6c95802286/results/fib-threshold/ThresholdChallenge.lean#L76) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L143)

```lean
theorem legal_separated (R : Type u_2) [CommSemiring R]
    (sep : ∀ z : ℕ, ((z + 1 : ℕ) : R) ≠ (z : R)) :
    IsLeast (LegalDimensions R) 6
```

**`FibShift.Over.one_iff`** · [Original line 80](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/333ed3351e4d861eb4aee74f33034c6c95802286/results/fib-threshold/ThresholdChallenge.lean#L80) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L149)

```lean
theorem one_iff (R : Type u_2) [CommSemiring R] [Nontrivial R] :
    IsLeast (LegalDimensions R) 1 ↔ (3 : R) = 4
```

**`FibShift.Over.legal_two`** · [Original line 83](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/333ed3351e4d861eb4aee74f33034c6c95802286/results/fib-threshold/ThresholdChallenge.lean#L83) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L154)

```lean
theorem legal_two (R : Type u_2) [CommSemiring R] [Nontrivial R]
    (e : (4 : R) = 5) (ne : (3 : R) ≠ 4) : IsLeast (LegalDimensions R) 2
```

**`FibShift.Over.zero_low`** · [Original line 86](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/333ed3351e4d861eb4aee74f33034c6c95802286/results/fib-threshold/ThresholdChallenge.lean#L86) · [Lean Pool #1573](https://github.com/LeanPool/lean-pool/blob/127fee5c487c184b862ed580104ebc8e5e6c7d14/LeanPool/FibonacciShifts/Submission.lean#L160)

```lean
theorem zero_low (R : Type u_2) [CommSemiring R] [Nontrivial R]
    (e : (4 : R) = 5) : IsLeast (ZeroDimensions R) 2
```
