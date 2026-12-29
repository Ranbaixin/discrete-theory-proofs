# Compared declarations

Each block reproduces a signature from the independent challenge. Read the linked challenge for its definitions, imports, namespaces, local notation, variables and instances. The declarations are excerpts. Build the solution module to check the proofs.

Overlapping results, auxiliary declarations and specializations can occur in multiple targets. Counts here describe comparisons only.

### N1 · Dyadic oscillation of a sum of maximal prime powers

Each prime p <= x contributes to W(x) its largest power at most x divided by p. The sum of W(2^n)/2^n over 0 <= n < N is at most 31N/16. For N positive, more than N/32 terms are below 2. Each [M,32M] contains an exponent with ratio below 2. For all natural B,r there is a D such that every exponent interval [M,M+D] with M natural contains n with W(x) > Bx for all integers x in [2^n,2^(n+r)]. Thus W(x)/x on natural inputs is unbounded and does not tend to positive infinity.

[Mathematical argument](components/N1/README.md) · [Challenge](components/N1/OscillationChallenge.lean) · [Proof entry](components/N1/Oscillation.lean) · [Comparison targets](components/N1/comparator.json)

**`PrimePowerOsc.dyadic_mean`** · [Original line 20](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/56c35d8a8bb03e458a2beb24ba290d71daf318e6/results/prime-oscillation/OscillationChallenge.lean#L20)

```lean
theorem dyadic_mean (N : ℕ) :
    ∑ n ∈ range N, (W (2^n) : ℝ) / 2^n ≤ (31/16) * (N:ℝ)
```

**`PrimePowerOsc.density`** · [Original line 23](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/56c35d8a8bb03e458a2beb24ba290d71daf318e6/results/prime-oscillation/OscillationChallenge.lean#L23)

```lean
theorem density (N : ℕ) (hn : 0 < N) :
    N < 32 * #{n ∈ range N | W (2^n) < 2*2^n}
```

**`PrimePowerOsc.small`** · [Original line 26](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/56c35d8a8bb03e458a2beb24ba290d71daf318e6/results/prime-oscillation/OscillationChallenge.lean#L26)

```lean
theorem small (M : ℕ) : ∃ n : ℕ, M ≤ n ∧ n ≤ 32*M ∧ W (2^n) < 2 * 2^n
```

**`PrimePowerOsc.plateaux`** · [Original line 28](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/56c35d8a8bb03e458a2beb24ba290d71daf318e6/results/prime-oscillation/OscillationChallenge.lean#L28)

```lean
theorem plateaux (B r : ℕ) : ∃ D : ℕ, ∀ M : ℕ, ∃ n : ℕ, M ≤ n ∧ n ≤ M+D ∧
    ∀ x : ℕ, 2^n ≤ x → x ≤ 2^(n+r) → B*x < W x
```

**`PrimePowerOsc.no_escape`** · [Original line 31](https://github.com/Ranbaixin/tribonacci-shift-complexity/blob/56c35d8a8bb03e458a2beb24ba290d71daf318e6/results/prime-oscillation/OscillationChallenge.lean#L31)

```lean
theorem no_escape :
    ¬ Filter.Tendsto (fun x : ℕ => (W x : ℝ) / x) Filter.atTop Filter.atTop
```
