# Find and cite a proof

[Software citations](CITING.md) · [Component index](INDEX.md) · [Companions](GUIDE.md)

Search by the complete Lean name. A short name can refer to different declarations.
The links point to files at the **released software commit**. Each component also
links to the original source tree and the configuration that selects the targets.
The specification may contain placeholders. Open **Proof** for the proved declaration
or its wrapper, then follow the imports for its dependencies.

The nine main collections contribute 312 comparison entries and the two method
libraries contribute 20. Some statements overlap or serve as intermediate steps.
The two finite calculation packages are listed in the [citation guide](CITING.md).

## [Fibonacci shifts and linear representations](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/fibonacci-shifts-v1.0.0)

BibTeX key `dt-fibonacci-shifts-v1.0.0`

### components/F1

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/39effc94c79cf8218fb2514ee0cf3827a934e4cc/results/fibonacci-msd) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F1/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`FibShift.exact_domain`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F1/Challenge.lean#L65)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F1/Solution.lean#L56)|
|`FibShift.exact_msd`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F1/Challenge.lean#L44)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F1/Solution.lean#L16)|
|`FibShift.fibonacci_regular`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F1/Challenge.lean#L60)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F1/Solution.lean#L43)|
|`FibShift.morphic_word`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F1/Challenge.lean#L75)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F1/Solution.lean#L114)|
|`FibShift.small_msd`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F1/Challenge.lean#L51)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F1/Solution.lean#L29)|

### components/F2

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/ede20e6a9c08dd05a027da039ea859802c85f6d4/results/fibonacci-nine) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F2/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`FibShift.ZeroExtension.minimal_dimension`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F2/HankelChallenge.lean#L62)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F2/Hankel.lean#L105)|

### components/F3

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/3ecc8af29d8cb07049d3b1058da9cb42ffe9fbab/results/fibonacci-ring) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F3/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`FibShift.LegalSeries.minimal_dimension`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F3/OverChallenge.lean#L96)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F3/LegalRank.lean#L101)|
|`FibShift.Over.minimal_legal`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F3/OverChallenge.lean#L73)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F3/OverRing.lean#L168)|
|`FibShift.Over.minimal_zero`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F3/OverChallenge.lean#L70)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F3/OverRing.lean#L155)|

### components/F4

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/4519c5a357499249b727accfb11424924063e07b/results/fib-distribution) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F4/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`FibShift.Distribution.bounds`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F4/DistributionChallenge.lean#L50)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F4/Distribution.lean#L145)|
|`FibShift.Distribution.endpoints`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F4/DistributionChallenge.lean#L53)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F4/Distribution.lean#L204)|
|`FibShift.Distribution.frequency`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F4/DistributionChallenge.lean#L64)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F4/Distribution.lean#L179)|
|`FibShift.Distribution.last_iff`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F4/DistributionChallenge.lean#L57)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F4/Distribution.lean#L165)|
|`FibShift.Distribution.tail`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F4/DistributionChallenge.lean#L60)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F4/Distribution.lean#L100)|
|`FibShift.Distribution.total`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F4/DistributionChallenge.lean#L68)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F4/Distribution.lean#L242)|

### components/F5

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/91e939f73808391b7521237fceb88a0fe1583f18/results/fibonacci-prefix) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F5/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`FibShift.Distribution.all_prefixes`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F5/AggregateChallenge.lean#L55)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F5/Aggregate.lean#L45)|
|`FibShift.Distribution.cutoff_weights`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F5/AggregateChallenge.lean#L68)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F5/Aggregate.lean#L100)|
|`FibShift.Distribution.outside`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F5/AggregateChallenge.lean#L65)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F5/Aggregate.lean#L31)|

### components/F6

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/333ed3351e4d861eb4aee74f33034c6c95802286/results/fib-threshold) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F6/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`FibShift.Over.legal_separated`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F6/ThresholdChallenge.lean#L76)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F6/Distinct.lean#L61)|
|`FibShift.Over.legal_two`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F6/ThresholdChallenge.lean#L83)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F6/SharpCount.lean#L107)|
|`FibShift.Over.one_iff`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F6/ThresholdChallenge.lean#L80)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F6/SharpCount.lean#L101)|
|`FibShift.Over.zero_low`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F6/ThresholdChallenge.lean#L86)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F6/SharpCount.lean#L39)|
|`FibShift.Over.zero_separated`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F6/ThresholdChallenge.lean#L72)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/18457710c3d816eea980468eaee05874131495d1/components/F6/Distinct.lean#L47)|

## [Binary codes of length 48 and their column geometry](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/binary-codes-48-v1.0.0)

BibTeX key `dt-binary-codes-48-v1.0.0`

### components/B11R

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/6bf7ca0d2693bb620a53fc97b361f1eb0d81df24/results/sharp-line) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B11R/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`lineMaximum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B11R/LineChallenge.lean#L38)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B11R/LineSharp.lean#L9)|
|`noProjective43`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B11R/LineChallenge.lean#L32)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B11R/Sharp43.lean#L24)|

### components/B15

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/bf874f1c308772527960d20506abfce3b35f74b4/results/flat-extensions) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B15/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`FlatGap.all_matched`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B15/ExtensionChallenge.lean#L94)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B15/PlaneSeven.lean#L86)|
|`FlatGap.doubles`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B15/ExtensionChallenge.lean#L85)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B15/FlatGap.lean#L42)|
|`FlatGap.fano`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B15/ExtensionChallenge.lean#L90)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B15/PlaneSeven.lean#L73)|
|`FlatPlane.both`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B15/ExtensionChallenge.lean#L47)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B15/PlaneSharp.lean#L142)|
|`FlatPlane.gap`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B15/ExtensionChallenge.lean#L42)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B15/PlaneReduction.lean#L148)|
|`FlatPlane.spectrum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B15/ExtensionChallenge.lean#L53)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B15/PlaneSpectrum.lean#L264)|

### components/B2

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/3934af210549baf2634fa865643a2f10c584e88f/results/p4) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B2/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`collisionExtrema`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B2/ExactChallenge.lean#L33)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B2/ExactSolution.lean#L8)|

### components/B3

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/bebc54f8fbc8b26e5ab3e537dbdce712a244a63e/results/plane-six) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B3/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`planeMaximum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B3/PlaneChallenge.lean#L32)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B3/PlaneSolution.lean#L9)|

### components/B9S

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/a9e42d8936228455bd95b872dfe47c54418d71a0/results/triple-count) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B9S/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`Triple48.totals`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B9S/TranslateChallenge.lean#L39)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/B9S/TranslateSolution.lean#L14)|

### components/C2-L

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/5a26bf18f66075e6efeeed538b67d2afe33152e6/results/flag-hierarchy) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/C2-L/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`Flag48.two_flags`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/C2-L/Challenge.lean#L79)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/C2-L/Solution.lean#L18)|

### components/P1

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/07725e890628d3189b0e930a7cffec02674656d8) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/P1/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ThreeWeight.arbitrary_dimension_bound`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/P1/CompleteChallenge.lean#L40)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/P1/Arbitrary.lean#L82)|
|`ThreeWeight.maximum_arbitrary_columns`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/P1/CompleteChallenge.lean#L36)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/P1/Arbitrary.lean#L89)|
|`ThreeWeight.maximum_arbitrary_three`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/P1/CompleteChallenge.lean#L43)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/P1/Arbitrary.lean#L97)|

### components/P2m

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/1564bbd9686c0a7440ae3596ec4eedbd840dfe96/results/selfsharp48) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/P2m/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ThreeWeight.maximum_self_complementary_arbitrary`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/P2m/SharpChallenge.lean#L33)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/822fe6d5229d64ed12064119b7cece767b77251c/components/P2m/SelfSharp.lean#L22)|

## [Binary codes of lengths 31 and 32](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/short-binary-codes-v1.0.0)

BibTeX key `dt-short-binary-codes-v1.0.0`

### components/B18

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/b5b03fa2e36fa4416cd42e3bd2340ebb8b403c24/results/all32) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ThreeWeight.General.Group32.complement_automorphisms`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L178)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/Complete32.lean#L25)|
|`ThreeWeight.General.Group32.complement_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L186)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/Complete32.lean#L35)|
|`ThreeWeight.General.Group32.parent_automorphisms`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L174)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/Complete32.lean#L20)|
|`ThreeWeight.General.Group32.parent_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L182)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/Complete32.lean#L30)|
|`ThreeWeight.General.Group32.same_group`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L190)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/Complete32.lean#L42)|
|`ThreeWeight.General.Parent32.forced`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L148)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/All32.lean#L31)|
|`ThreeWeight.General.Parent32.optimal_parents`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L152)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/All32.lean#L37)|
|`ThreeWeight.General.Parent32.short_optimal`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L142)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/All32.lean#L16)|
|`ThreeWeight.General.Sharp32.class_size`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L131)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/ClassSize32.lean#L12)|
|`ThreeWeight.General.Sharp32.complement_iff`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L109)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/Complement32.lean#L95)|
|`ThreeWeight.General.Sharp32.equivalence_criterion`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L119)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/Four32.lean#L55)|
|`ThreeWeight.General.Sharp32.extended_spectrum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L106)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/Complement32.lean#L86)|
|`ThreeWeight.General.Sharp32.extension_spec`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L100)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/Complement32Basic.lean#L83)|
|`ThreeWeight.General.Sharp32.four_classes`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L124)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/Four32.lean#L114)|
|`ThreeWeight.General.Sharp32.optimal`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L51)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/Sharp32.lean#L185)|
|`ThreeWeight.General.Sharp32.selfComplementary`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L103)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/Complement32Count.lean#L115)|
|`ThreeWeight.General.Sharp32.spectrum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L97)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/Distribution32.lean#L43)|
|`ThreeWeight.General.Sharp32.two_parents`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L113)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/Four32.lean#L34)|
|`ThreeWeight.General.length32_pair_criterion`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L35)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/PairRigidity.lean#L147)|
|`ThreeWeight.General.square_bound`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/AllChallenge.lean#L29)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B18/PairRigidity.lean#L24)|

### components/B19

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/70b018a91c5991613918af09e6b358010a866490/results/short31) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ThreeWeight.General.Base31.forced`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L31)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/Force31.lean#L13)|
|`ThreeWeight.General.BinaryDual.design31`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L241)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/DualDesign.lean#L57)|
|`ThreeWeight.General.BinaryDual.design32`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L245)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/DualDesign.lean#L76)|
|`ThreeWeight.General.BinaryDual.dual31`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L231)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/DualDistance.lean#L121)|
|`ThreeWeight.General.BinaryDual.dual32`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L236)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/DualDistance.lean#L127)|
|`ThreeWeight.General.BinaryDual.hamming`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L253)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/DualRadius.lean#L22)|
|`ThreeWeight.General.BinaryDual.macWilliams`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L219)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/DualMacWilliams.lean#L171)|
|`ThreeWeight.General.BinaryDual.packing31`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L256)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/DualRadius.lean#L85)|
|`ThreeWeight.General.BinaryDual.packing32`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L261)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/DualRadius.lean#L121)|
|`ThreeWeight.General.BinaryDual.radius31`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L266)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/DualRadius.lean#L167)|
|`ThreeWeight.General.BinaryDual.radius32`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L273)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/DualRadius.lean#L196)|
|`ThreeWeight.General.BinaryDual.spectrum31`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L223)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/DualDistance.lean#L57)|
|`ThreeWeight.General.BinaryDual.spectrum32`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L227)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/DualDistance.lean#L80)|
|`ThreeWeight.General.CyclicMass.all_cyclic`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L145)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/CyclicCount.lean#L63)|
|`ThreeWeight.General.CyclicMass.per_class`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L142)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/CyclicCount.lean#L28)|
|`ThreeWeight.General.Distance31.cyclic_classes`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L123)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/Structure31.lean#L37)|
|`ThreeWeight.General.Distance31.deepest_iff`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L167)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/Radius31.lean#L84)|
|`ThreeWeight.General.Distance31.farthest_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L176)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/Radius31.lean#L172)|
|`ThreeWeight.General.Distance31.labelled_bijection`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L111)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/Distance31.lean#L134)|
|`ThreeWeight.General.Distance31.labelled_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L134)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/Structure31.lean#L52)|
|`ThreeWeight.General.Distance31.labelled_per_class`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L130)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/Structure31.lean#L47)|
|`ThreeWeight.General.Distance31.optimal`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L88)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/Distance31.lean#L40)|
|`ThreeWeight.General.Distance31.outer_distances`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L170)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/Structure31.lean#L63)|
|`ThreeWeight.General.Distance31.parent_iff`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L102)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/Structure31.lean#L22)|
|`ThreeWeight.General.Distance31.profile`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L97)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/Structure31.lean#L14)|
|`ThreeWeight.General.Distance31.radius`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L162)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/Radius31.lean#L150)|
|`ThreeWeight.General.Distance31.symmetry`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L117)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/Structure31.lean#L28)|
|`ThreeWeight.General.Distance31.unique_extension`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/ShortChallenge.lean#L107)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B19/Distance31.lean#L115)|

### components/B20R2

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/091ed00cb3a73479eff9cb6dc79dedcc3e699905/results/layers32) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ThreeWeight.Layers.Deep32.deepest`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L162)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L172)|
|`ThreeWeight.Layers.Deep32.deepest_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L167)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L178)|
|`ThreeWeight.Layers.Deep32.distribution`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L152)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L160)|
|`ThreeWeight.Layers.Deep32.quotient_counts`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L157)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L166)|
|`ThreeWeight.Layers.Design32.intersection_numbers`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L90)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L88)|
|`ThreeWeight.Layers.Design32.pair_design`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L80)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L76)|
|`ThreeWeight.Layers.Design32.point_design`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L76)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L71)|
|`ThreeWeight.Layers.Design32.span_minimum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L112)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L114)|
|`ThreeWeight.Layers.Design32.split12_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L97)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L96)|
|`ThreeWeight.Layers.Design32.split16_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L102)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L102)|
|`ThreeWeight.Layers.Design32.split20_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L107)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L108)|
|`ThreeWeight.Layers.Design32.triple_design`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L84)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L81)|
|`ThreeWeight.Layers.Hit32.complete`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L186)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L200)|
|`ThreeWeight.Layers.Hit32.joint_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L182)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L195)|
|`ThreeWeight.Layers.Hit32.spectrum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L190)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L205)|
|`ThreeWeight.Layers.Hit32.zero_criterion`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L194)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L210)|
|`ThreeWeight.Layers.Hyper32.all_hyperplanes`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L214)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L232)|
|`ThreeWeight.Layers.Hyper32.boundary`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L271)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L298)|
|`ThreeWeight.Layers.Hyper32.catalogue`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L254)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L280)|
|`ThreeWeight.Layers.Hyper32.classification`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L251)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L276)|
|`ThreeWeight.Layers.Hyper32.cover_bound`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L220)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L239)|
|`ThreeWeight.Layers.Hyper32.extendible`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L223)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L243)|
|`ThreeWeight.Layers.Hyper32.five_classes`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L232)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L255)|
|`ThreeWeight.Layers.Hyper32.labelled`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L261)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L288)|
|`ThreeWeight.Layers.Hyper32.nine_classes`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L245)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L269)|
|`ThreeWeight.Layers.Hyper32.no_constant`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L226)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L247)|
|`ThreeWeight.Layers.Hyper32.one_or_two`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L229)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L251)|
|`ThreeWeight.Layers.Mass32.nearest_counts`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L133)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L137)|
|`ThreeWeight.Layers.Odd32.all_odd`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L144)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L150)|
|`ThreeWeight.Layers.Peer32.degrees`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersChallenge.lean#L285)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B20R2/LayersSolution.lean#L314)|

### components/B21

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/71a6fc80472392de89286a99d0f87ee7c3a3ab7a/results/geometry32) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ThreeWeight.Geometry.arcs`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L113)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L108)|
|`ThreeWeight.Geometry.bipartite`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L84)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L79)|
|`ThreeWeight.Geometry.component_core`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L101)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L96)|
|`ThreeWeight.Geometry.connected`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L80)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L75)|
|`ThreeWeight.Geometry.coordinate_iff`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L146)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L147)|
|`ThreeWeight.Geometry.core_chart`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L88)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L83)|
|`ThreeWeight.Geometry.core_size`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L92)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L87)|
|`ThreeWeight.Geometry.core_weight`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L96)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L91)|
|`ThreeWeight.Geometry.core_within`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L105)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L100)|
|`ThreeWeight.Geometry.diameter_bound`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L117)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L112)|
|`ThreeWeight.Geometry.distance_profile`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L150)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L160)|
|`ThreeWeight.Geometry.inhabited_graph`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L67)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L62)|
|`ThreeWeight.Geometry.meet_far`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L133)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L134)|
|`ThreeWeight.Geometry.opposite_across`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L129)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L130)|
|`ThreeWeight.Geometry.opposite_iff`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L125)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L120)|
|`ThreeWeight.Geometry.opposite_vertex`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L121)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L116)|
|`ThreeWeight.Geometry.part_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L109)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L104)|
|`ThreeWeight.Geometry.reverse_edge`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L137)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L138)|
|`ThreeWeight.Geometry.second_split`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L155)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L167)|
|`ThreeWeight.Geometry.swap_criterion`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L71)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L66)|
|`ThreeWeight.Geometry.symmetry_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L142)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L143)|
|`ThreeWeight.Geometry.unequal_intersections`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L161)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L173)|
|`ThreeWeight.Geometry.within_components`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometryChallenge.lean#L76)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B21/GeometrySolution.lean#L71)|

### components/B22

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/a698599030e59dee7168becbcb9f56ae8c2a66da/results/missed32) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ThreeWeight.Missed.classification`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L81)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L86)|
|`ThreeWeight.Missed.enumerator`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L118)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L129)|
|`ThreeWeight.Missed.farthest`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L129)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L148)|
|`ThreeWeight.Missed.farthest_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L134)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L153)|
|`ThreeWeight.Missed.gap_iff`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L85)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L96)|
|`ThreeWeight.Missed.last_pair`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L138)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L159)|
|`ThreeWeight.Missed.layer_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L146)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L167)|
|`ThreeWeight.Missed.mass`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L97)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L108)|
|`ThreeWeight.Missed.mass_by_triple`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L107)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L118)|
|`ThreeWeight.Missed.mass_by_type`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L101)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L112)|
|`ThreeWeight.Missed.penultimate`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L142)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L163)|
|`ThreeWeight.Missed.positions`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L89)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L100)|
|`ThreeWeight.Missed.radius`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L125)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L136)|
|`ThreeWeight.Missed.triple_test`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L93)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L104)|
|`ThreeWeight.Missed.weights`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedChallenge.lean#L113)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B22/MissedSolution.lean#L124)|

### components/B23

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/db890ac47b84a4d1ed8899e8f895e06d86dad8e1/results/rebuild32) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ThreeWeight.Recovery.all_leaders`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L198)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L255)|
|`ThreeWeight.Recovery.ambiguous_mass`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L176)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L229)|
|`ThreeWeight.Recovery.character_test`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L104)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L142)|
|`ThreeWeight.Recovery.classification`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L143)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L181)|
|`ThreeWeight.Recovery.criterion`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L116)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L154)|
|`ThreeWeight.Recovery.deep_counts`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L189)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L244)|
|`ThreeWeight.Recovery.deep_iff`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L184)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L239)|
|`ThreeWeight.Recovery.dimension`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L139)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L177)|
|`ThreeWeight.Recovery.inequivalent`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L160)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L204)|
|`ThreeWeight.Recovery.leaders`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L194)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L251)|
|`ThreeWeight.Recovery.multiplicity`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L164)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L208)|
|`ThreeWeight.Recovery.odd_failure`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L109)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L147)|
|`ThreeWeight.Recovery.parent_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L168)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L221)|
|`ThreeWeight.Recovery.realization`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L156)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L197)|
|`ThreeWeight.Recovery.recognition`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L120)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L158)|
|`ThreeWeight.Recovery.scalar_test`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L148)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L186)|
|`ThreeWeight.Recovery.span`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L135)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L173)|
|`ThreeWeight.Recovery.span_cover`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L180)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L233)|
|`ThreeWeight.Recovery.spectrum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L152)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L190)|
|`ThreeWeight.Recovery.strict_cutoff`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L125)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L163)|
|`ThreeWeight.Recovery.strict_distance`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L130)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L168)|
|`ThreeWeight.Recovery.unique_mass`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L172)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L225)|
|`ThreeWeight.Recovery.zero_case`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoveryChallenge.lean#L202)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B23/RecoverySolution.lean#L261)|

### components/B24

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/25b8b64c79877e19a6fe0eb375bc4f3728d39cf3/results/rank32) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ThreeWeight.Ranks.drop_two`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksChallenge.lean#L92)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksSolution.lean#L92)|
|`ThreeWeight.Ranks.extremal31`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksChallenge.lean#L133)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksSolution.lean#L133)|
|`ThreeWeight.Ranks.gap_at_five`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksChallenge.lean#L102)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksSolution.lean#L102)|
|`ThreeWeight.Ranks.generate`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksChallenge.lean#L85)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksSolution.lean#L85)|
|`ThreeWeight.Ranks.interval31`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksChallenge.lean#L98)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksSolution.lean#L98)|
|`ThreeWeight.Ranks.light_multiplicity`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksChallenge.lean#L63)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksSolution.lean#L63)|
|`ThreeWeight.Ranks.projection`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksChallenge.lean#L59)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksSolution.lean#L59)|
|`ThreeWeight.Ranks.quotient`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksChallenge.lean#L77)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksSolution.lean#L77)|
|`ThreeWeight.Ranks.restrict_rank`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksChallenge.lean#L106)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksSolution.lean#L106)|
|`ThreeWeight.Ranks.spectrum31`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksChallenge.lean#L126)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksSolution.lean#L126)|
|`ThreeWeight.Ranks.spectrum32`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksChallenge.lean#L114)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksSolution.lean#L114)|
|`ThreeWeight.Ranks.threshold32`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksChallenge.lean#L121)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksSolution.lean#L121)|
|`ThreeWeight.Ranks.two_moments`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksChallenge.lean#L70)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B24/RanksSolution.lean#L70)|

### components/B26

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/dbfbb517be3f051eccdff2f452f9ed54a82f1bb0/results/edge32) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B26/palomar.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ThreeWeight.Edge32Comparison.collision`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B26/Challenge.lean#L60)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B26/Solution.lean#L61)|
|`ThreeWeight.Edge32Comparison.maximal_of_spectrum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B26/Challenge.lean#L74)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B26/Solution.lean#L75)|
|`ThreeWeight.Edge32Comparison.sharp`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B26/Challenge.lean#L68)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/3f6b1fef0c61dcb946f52b30f83f9bcf97644594/components/B26/Solution.lean#L69)|

## [Cubic Boolean functions and bounds for binary codes](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/boolean-and-code-bounds-v1.0.0)

BibTeX key `dt-boolean-and-code-bounds-v1.0.0`

### components/B1

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/20f65804df4f29a3df11abf5afcaf6beea2726ee/results/exact48) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B1/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ThreeWeight.Unrestricted.Four.exact_classification`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B1/ExactChallenge.lean#L59)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B1/ExactFour.lean#L43)|

### components/B12

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/5b32b9dbdf925235100af43c76c2f71bd57337f9/results/pair-spectrum) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B12/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ThreeWeight.General.Pairs.maximum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B12/FamilyChallenge.lean#L28)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B12/ExactRange.lean#L9)|
|`ThreeWeight.General.Pairs.spectrum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B12/FamilyChallenge.lean#L31)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B12/ExactRange.lean#L16)|

### components/B16

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/9751004c469015f77bfb67bb945adad39dc65884/results/distance42) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`FlatGap.distance_spectrum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/DistanceChallenge.lean#L47)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/Distance42.lean#L156)|
|`FlatGap.four_attained`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/DistanceChallenge.lean#L32)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/FourSharp.lean#L51)|
|`FlatGap.four_attained_six`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/DistanceChallenge.lean#L36)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/SixSharp.lean#L54)|
|`FlatGap.high_weight_four`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/DistanceChallenge.lean#L27)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/FourBound.lean#L163)|
|`FlatGap.rigidity`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/DistanceChallenge.lean#L40)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B16/Distance42.lean#L134)|

### components/B17

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/251a294fe87b3eaf2bb4e3abfbe304702c2e404d/results/heavy42) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B17/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`HeavySpectrum.projected`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B17/HeavyChallenge.lean#L38)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B17/HeavySpectrum.lean#L60)|
|`HeavySpectrum.spectrum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B17/HeavyChallenge.lean#L30)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B17/HeavySpectrum.lean#L50)|
|`HeavySpectrum.unique`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B17/HeavyChallenge.lean#L43)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B17/HeavySpectrum.lean#L73)|

### components/B6R

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/eb1a92e5d3e83e8ee8245fb05d8d3264d148740d/results/twist48) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B6R/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`SliceStatement.Unrestricted.Twist.bias`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B6R/TwistChallenge.lean#L109)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B6R/TwistSolution.lean#L114)|
|`SliceStatement.Unrestricted.Twist.profiles_at`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B6R/TwistChallenge.lean#L93)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B6R/TwistSolution.lean#L96)|
|`SliceStatement.Unrestricted.Twist.six_split`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B6R/TwistChallenge.lean#L88)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B6R/TwistSolution.lean#L89)|
|`SliceStatement.Unrestricted.Twist.triples`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B6R/TwistChallenge.lean#L101)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B6R/TwistSolution.lean#L105)|

### components/B8R2

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/b3d9404e59256f296b92d05609049e7417ad46c5/results/central-moments) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B8R2/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ThreeWeight.General.cubic_divisibility`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B8R2/CentralChallenge.lean#L21)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B8R2/Cubic.lean#L32)|
|`ThreeWeight.General.dimension_obstruction`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B8R2/CentralChallenge.lean#L16)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B8R2/Universal.lean#L107)|
|`ThreeWeight.General.length32`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B8R2/CentralChallenge.lean#L25)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B8R2/Universal.lean#L126)|
|`ThreeWeight.General.length40`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B8R2/CentralChallenge.lean#L29)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B8R2/Universal.lean#L138)|
|`ThreeWeight.General.length96`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B8R2/CentralChallenge.lean#L33)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B8R2/Cubic.lean#L90)|
|`ThreeWeight.General.ruledOut`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B8R2/CentralChallenge.lean#L37)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/e3b35f2316e7ea919aad54205e6bfb605fb8705d/components/B8R2/Vacuity.lean#L7)|

## [State counts for d-bonacci and Tribonacci shifts](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/dbonacci-shifts-v1.0.0)

BibTeX key `dt-dbonacci-shifts-v1.0.0`

### components/T16

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/9ea6455fc12758402cbd674c97f15051b246ad48/results/phase-probes) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T16/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`Multinacci.Probes.exactly_two`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T16/ProbeChallenge.lean#L66)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T16/ProbeCount.lean#L56)|
|`Multinacci.Probes.one_probe`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T16/ProbeChallenge.lean#L58)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T16/OneProbe.lean#L91)|
|`Multinacci.Probes.unique_small`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T16/ProbeChallenge.lean#L63)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T16/ProbeCount.lean#L47)|
|`Multinacci.Probes.width`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T16/ProbeChallenge.lean#L74)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T16/ProbeCount.lean#L89)|

### components/T2

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/1d1e342657ac8c63e853f5c5dca45243c05b5412/results/multinacci) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T2/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`Multinacci.fibonacci`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T2/MultiChallenge.lean#L58)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T2/MultiGrowth.lean#L105)|
|`Multinacci.logarithmic`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T2/MultiChallenge.lean#L52)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T2/MultiGrowth.lean#L101)|
|`Multinacci.lower`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T2/MultiChallenge.lean#L55)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T2/MultiGrowth.lean#L90)|

### components/T21

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/2fccc19a4596fc4ec72d0cefc23daa53bcc01ca3/results/shift-checkpoints) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T21/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`Multinacci.CanonicalPoint.tribonacci_weight_bound`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T21/BoundsChallenge.lean#L77)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T21/Weight.lean#L37)|
|`Multinacci.CanonicalPoint.weight_bound`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T21/BoundsChallenge.lean#L71)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T21/Weight.lean#L25)|
|`Multinacci.Dyadic.exact_one`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T21/BoundsChallenge.lean#L57)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T21/SmallExact.lean#L26)|
|`Multinacci.Dyadic.exact_two`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T21/BoundsChallenge.lean#L60)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T21/SmallExact.lean#L32)|

### components/T3R

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/5282d57149639e2db2e5039d5873de0f95c7e12f/results/six-shifts) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T3R/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`Tribonacci.Shift33.exact_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T3R/Challenge.lean#L60)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T3R/Instances/Shift33.lean#L123)|
|`Tribonacci.Shift34.exact_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T3R/Challenge.lean#L61)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T3R/Instances/Shift34.lean#L125)|
|`Tribonacci.Shift43.exact_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T3R/Challenge.lean#L62)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T3R/Instances/Shift43.lean#L143)|
|`Tribonacci.Shift45.exact_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T3R/Challenge.lean#L63)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T3R/Instances/Shift45.lean#L147)|
|`Tribonacci.Shift80.exact_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T3R/Challenge.lean#L64)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T3R/Instances/Shift80.lean#L217)|
|`Tribonacci.Shift82.exact_count`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T3R/Challenge.lean#L65)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T3R/Instances/Shift82.lean#L221)|

### components/T4

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/135682b6be15213a688de9c9942d98e2bc820b4e/results/canonical) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T4/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`Tribonacci.Canonical.lower`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T4/Challenge.lean#L58)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T4/Canonical.lean#L214)|

### components/T5R

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/a2ecd828cee1056b0a303c5a78b7cdd9d0d0f26b/results/late) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T5R/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`Multinacci.Late.cutoff`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T5R/CutoffChallenge.lean#L55)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T5R/Late.lean#L121)|
|`Multinacci.Late.precise`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T5R/CutoffChallenge.lean#L63)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T5R/Precise.lean#L6)|

### components/T6

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/655e9385823f5ac940350f0828510bb4e4028d7c/results/positive-canonical) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T6/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`Multinacci.CanonicalPoint.complete`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T6/PointChallenge.lean#L55)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T6/Phase.lean#L221)|
|`Multinacci.CanonicalPoint.full_bound`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T6/PointChallenge.lean#L68)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T6/Phase.lean#L254)|
|`Multinacci.CanonicalPoint.inclusive`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T6/PointChallenge.lean#L74)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T6/Phase.lean#L262)|
|`Multinacci.CanonicalPoint.same_budget`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T6/PointChallenge.lean#L63)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/T6/Phase.lean#L243)|

### components/TRI33

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/5bd53a7a0236dd1152188a89e456fd9d1bf91b8f) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/TRI33/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`Tribonacci.exact_first_33`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/TRI33/Challenge.lean#L71)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/TRI33/Solution.lean#L50)|
|`Tribonacci.numeral_weights`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/TRI33/Challenge.lean#L66)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/TRI33/Solution.lean#L42)|
|`Tribonacci.strict_drop`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/TRI33/Challenge.lean#L75)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/a8ffea27ee48d30758e3bc326c5364d7a28a9afe/components/TRI33/Solution.lean#L92)|

## [Factor comparisons and periodic layers](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/factor-comparisons-v1.0.0)

BibTeX key `dt-factor-comparisons-v1.0.0`

### components/T10R

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/96a5cb6ff763f8a93332e5f1712c3e413e3fc9a1/results/power-marker) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T10R/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`FactorBound.Live.totalize`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T10R/MarkerChallenge.lean#L69)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T10R/Live.lean#L66)|
|`FactorBound.PowerTests.generator_minimum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T10R/MarkerChallenge.lean#L44)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T10R/Generator.lean#L66)|
|`FactorBound.PowerTests.quartic`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T10R/MarkerChallenge.lean#L49)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T10R/Quartic.lean#L63)|
|`FactorBound.PowerTests.upper`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T10R/MarkerChallenge.lean#L55)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T10R/Upper.lean#L52)|

### components/T11

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/e06be6d88465821465c95f816ecce19289cd8513/results/marker-exact) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T11/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`MarkerExact.attain`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T11/ChallengeDraft.lean#L68)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T11/ExactPower.lean#L49)|
|`MarkerExact.lower`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T11/ChallengeDraft.lean#L61)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T11/ExactPower.lean#L39)|

### components/T13

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/834818f726cb638a1648ba3bae0c3016ae3e0ad4/results/factor-palette) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T13/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`FactorBound.Many.palette`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T13/PaletteChallenge.lean#L70)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T13/Palette.lean#L9)|
|`FactorBound.Many.partitions`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T13/PaletteChallenge.lean#L43)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T13/Partitions.lean#L36)|
|`FactorBound.Many.rows`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T13/PaletteChallenge.lean#L59)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T13/PermRows.lean#L10)|
|`FactorBound.many_factorials`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T13/PaletteChallenge.lean#L85)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T13/RowsBound.lean#L9)|

### components/T14R

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/dc10de79c4f2e589aca7cfc2709cca9898e381b9/results/factor-tables) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T14R/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`DiscreteTheory.Rows.all_shifts`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T14R/ProfileChallenge.lean#L53)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T14R/Pulses.lean#L114)|
|`DiscreteTheory.Rows.cyclic_pulses`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T14R/ProfileChallenge.lean#L50)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T14R/Pulses.lean#L59)|
|`DiscreteTheory.Rows.extremal_overlap`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T14R/ProfileChallenge.lean#L24)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T14R/Extremes.lean#L28)|
|`DiscreteTheory.Rows.isolated_bound`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T14R/ProfileChallenge.lean#L37)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T14R/Dictionary.lean#L33)|
|`DiscreteTheory.Rows.response_bound`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T14R/ProfileChallenge.lean#L68)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T14R/Profiles.lean#L15)|

### components/T15

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/31485ba5e62dae3602db21609ec5a418151ad12c/results/factor-masks) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T15/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`DiscreteTheory.Rows.fixed_start`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T15/SharpChallenge.lean#L38)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T15/SingleHit.lean#L48)|
|`DiscreteTheory.Rows.optimal_at`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T15/SharpChallenge.lean#L52)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T15/AtStart.lean#L38)|
|`DiscreteTheory.Rows.optimal_mask`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T15/SharpChallenge.lean#L30)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T15/Masks.lean#L40)|
|`DiscreteTheory.Rows.optimal_two`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T15/SharpChallenge.lean#L67)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T15/TwoStarts.lean#L66)|
|`DiscreteTheory.Rows.weak_mask`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T15/SharpChallenge.lean#L34)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T15/SingleHit.lean#L13)|

### components/T17

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/a3d2bb79866b1608be26adcc9d057c3e555aa4d4/results/marker-widths) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T17/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`MarkerWindows.full_size`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T17/BoundaryChallenge.lean#L77)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T17/Census.lean#L63)|
|`MarkerWindows.late_size`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T17/BoundaryChallenge.lean#L80)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T17/LateCount.lean#L39)|
|`MarkerWindows.lower`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T17/BoundaryChallenge.lean#L83)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T17/Boundaries.lean#L10)|
|`MarkerWindows.tight`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T17/BoundaryChallenge.lean#L87)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T17/Boundaries.lean#L18)|
|`MarkerWindows.zero_size`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T17/BoundaryChallenge.lean#L74)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T17/Census.lean#L40)|

### components/T18R

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/176f0ee3dc47337d934a1363215ab21042bfef7d/results/edge-periods) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T18R/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ExactWidth.cyclic_test`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T18R/WidthChallenge.lean#L80)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T18R/WidthTheorems.lean#L41)|
|`ExactWidth.onset_bound`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T18R/WidthChallenge.lean#L60)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T18R/WidthTheorems.lean#L19)|
|`ExactWidth.period_120`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T18R/WidthChallenge.lean#L85)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T18R/WidthTheorems.lean#L46)|
|`ExactWidth.tight`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T18R/WidthChallenge.lean#L68)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T18R/WidthTheorems.lean#L27)|
|`ExactWidth.uniform_shift`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T18R/WidthChallenge.lean#L54)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T18R/WidthTheorems.lean#L13)|

### components/T19R3

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/9d36bdc1b813ad7b08b1f2df49d51a4378a655d6/results/layer-cycles) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T19R3/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`NP13.Paper.original`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T19R3/LayerChallenge.lean#L49)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T19R3/Paper.lean#L25)|
|`NP13.classify`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T19R3/LayerChallenge.lean#L33)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T19R3/LayerOrbit.lean#L28)|
|`NP13.exact_permutation`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T19R3/LayerChallenge.lean#L39)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T19R3/ExactLandau.lean#L100)|

### components/T20

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/f8373ce5d03797aa3504b903ff6aa6bb87b5d551/results/layer-solver) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T20/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`NP13.analyse`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T20/AlgorithmChallenge.lean#L101)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T20/LayerAlgorithm.lean#L11)|
|`NP13.at_certificate_iff`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T20/AlgorithmChallenge.lean#L113)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T20/OrbitCertificate.lean#L68)|
|`NP13.measure_spec`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T20/AlgorithmChallenge.lean#L96)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T20/LayerOracle.lean#L53)|
|`NP13.query_bound`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T20/AlgorithmChallenge.lean#L109)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T20/LayerAlgorithm.lean#L21)|

### components/T22

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/752829cd9c26cd2d26ca797dbad7e5b0ee9ed19b/results/layer-checkpoints) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`NP13.layer_subexp_of_blocks`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/LayerChallenge.lean#L61)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/CostBlocks.lean#L66)|
|`NP13.permuted_bound`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/LayerChallenge.lean#L77)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/PermGrowth.lean#L25)|
|`NP13.permuted_period`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/LayerChallenge.lean#L73)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/PermGrowth.lean#L13)|
|`NP13.permuted_subexponential`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/LayerChallenge.lean#L80)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/PermGrowth.lean#L31)|
|`NP13.subexponential`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/LayerChallenge.lean#L57)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/Subexp.lean#L19)|
|`NP13.weight_dilate`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/LayerChallenge.lean#L52)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/CostMul.lean#L85)|
|`NP13.weight_of_blocks`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/LayerChallenge.lean#L55)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T22/CostBlocks.lean#L53)|

### components/T7-U

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/d2c9dfe7c0ddcf791a863e443396fc201974911c/results/factor-profile) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T7-U/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`FactorBound.factor_upper`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T7-U/Challenge.lean#L30)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T7-U/Solution.lean#L10)|

### components/T7R

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/34052ea4e96e071fc086a94aa5dbf58d905f59ea/results/factor) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T7R/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`FactorEquality.p_state_input`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T7R/Challenge.lean#L38)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T7R/FactorEqualityLower.lean#L66)|
|`FactorEquality.quadratic_lower`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T7R/Challenge.lean#L41)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T7R/FactorEqualityLower.lean#L144)|
|`FactorEquality.worst_case_lower`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T7R/Challenge.lean#L43)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T7R/FactorEqualityLower.lean#L171)|

### components/T8

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/a1b3b43518e3854410e6395f62e6b143078d0b93/results/factor-lower) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T8/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`FactorBound.binary_lower`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T8/LowerChallenge.lean#L45)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T8/BinarySolution.lean#L48)|
|`FactorBound.factorial_lower`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T8/LowerChallenge.lean#L35)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T8/FactorialSolution.lean#L32)|

### components/T9

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/54d9b85026a03c31fe3311bbf34faae5fda00fd1/results/factor-order) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T9/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`FactorBound.Unanimity.lcm_lower`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T9/OrderChallenge.lean#L39)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T9/WheelBound.lean#L83)|
|`FactorBound.Unanimity.phase_lower`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T9/OrderChallenge.lean#L46)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T9/PhaseBound.lean#L99)|
|`FactorBound.above_landau`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T9/OrderChallenge.lean#L57)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/0ff426471a3b53d3d51711ce8bd4a38f14ac179f/components/T9/FactorOrder.lean#L11)|

## [Colour-preserving switches and interpolation](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/colour-switches-v1.0.0)

BibTeX key `dt-colour-switches-v1.0.0`

### components/B13

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/13e2b7fdbfef9f06c5801627ee7016cc14a3825e/results/switch-motion) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`DiscreteTheory.Motion.classification`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/GraphChallenge.lean#L65)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/AllMinima.lean#L103)|
|`DiscreteTheory.Motion.criterion`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/GraphChallenge.lean#L20)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/Switch.lean#L41)|
|`DiscreteTheory.Motion.exact_test`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/GraphChallenge.lean#L72)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/AllMinima.lean#L141)|
|`DiscreteTheory.Motion.lower`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/GraphChallenge.lean#L60)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/WalkBound.lean#L59)|
|`DiscreteTheory.Motion.minimizers`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/GraphChallenge.lean#L35)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/CosetMotion.lean#L73)|
|`DiscreteTheory.Motion.minimum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/GraphChallenge.lean#L31)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/CosetMotion.lean#L62)|
|`DiscreteTheory.Motion.quarter_switch`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/GraphChallenge.lean#L43)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B13/SwitchBound.lean#L45)|

### components/B14

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/0bf846eaf0b831ebd86f49e3dc311b6c182b1764/results/switch-arity) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B14/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`DiscreteTheory.Motion.cutoff`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B14/ArityChallenge.lean#L38)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B14/Arity.lean#L64)|
|`DiscreteTheory.Motion.independent_test`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B14/ArityChallenge.lean#L32)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B14/Directions.lean#L111)|
|`DiscreteTheory.Motion.linear_on_pairs`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B14/ArityChallenge.lean#L26)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/7c69f7b1a12d69d39dbd3cfb96a45ac4af8fe00b/components/B14/Arity.lean#L15)|

## [Dyadic oscillation of a sum of prime powers](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/prime-power-sums-v1.0.0)

BibTeX key `dt-prime-power-sums-v1.0.0`

### components/N1

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/56c35d8a8bb03e458a2beb24ba290d71daf318e6/results/prime-oscillation) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/2b21be26795fec76961d9c2a6695cd943f63af80/components/N1/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`PrimePowerOsc.density`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/2b21be26795fec76961d9c2a6695cd943f63af80/components/N1/OscillationChallenge.lean#L23)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/2b21be26795fec76961d9c2a6695cd943f63af80/components/N1/Mean.lean#L41)|
|`PrimePowerOsc.dyadic_mean`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/2b21be26795fec76961d9c2a6695cd943f63af80/components/N1/OscillationChallenge.lean#L20)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/2b21be26795fec76961d9c2a6695cd943f63af80/components/N1/Oscillation.lean#L18)|
|`PrimePowerOsc.no_escape`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/2b21be26795fec76961d9c2a6695cd943f63af80/components/N1/OscillationChallenge.lean#L31)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/2b21be26795fec76961d9c2a6695cd943f63af80/components/N1/Oscillation.lean#L38)|
|`PrimePowerOsc.plateaux`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/2b21be26795fec76961d9c2a6695cd943f63af80/components/N1/OscillationChallenge.lean#L28)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/2b21be26795fec76961d9c2a6695cd943f63af80/components/N1/Oscillation.lean#L26)|
|`PrimePowerOsc.small`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/2b21be26795fec76961d9c2a6695cd943f63af80/components/N1/OscillationChallenge.lean#L26)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/2b21be26795fec76961d9c2a6695cd943f63af80/components/N1/Oscillation.lean#L23)|

## [Farthest cosets of punctured simplex codes](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/simplex-cosets-v1.0.0)

BibTeX key `dt-simplex-cosets-v1.0.0`

### components/B25

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/545de9f6c39a363af142080f3f0cd23e7b8b3e45/results/simplex-cosets) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/f75d763aa32b7e258293acdec8ade9ccba7551f0/components/B25/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`PuncturedSimplex.check_spectrum`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/f75d763aa32b7e258293acdec8ade9ccba7551f0/components/B25/Challenge.lean#L70)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/f75d763aa32b7e258293acdec8ade9ccba7551f0/components/B25/Solution.lean#L79)|
|`PuncturedSimplex.exact_counts`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/f75d763aa32b7e258293acdec8ade9ccba7551f0/components/B25/Challenge.lean#L35)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/f75d763aa32b7e258293acdec8ade9ccba7551f0/components/B25/Solution.lean#L37)|

## [Suffix tests, shift bounds and periodic subspaces](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/shift-methods-v1.0.0)

BibTeX key `dt-shift-methods-v1.0.0`

### components/S1/guarded-layers

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/4178ef9eae0beb69f9e52476352e61e7fea92537/guarded-layers) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S1/guarded-layers/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`Multinacci.CanonicalPoint.cut_bound`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S1/guarded-layers/PointChallenge.lean#L63)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S1/guarded-layers/Endpoint.lean#L67)|
|`Multinacci.CanonicalPoint.positive_endpoint`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S1/guarded-layers/PointChallenge.lean#L73)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S1/guarded-layers/Endpoint.lean#L147)|
|`Multinacci.CanonicalPoint.zero_positions`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S1/guarded-layers/PointChallenge.lean#L55)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S1/guarded-layers/Endpoint.lean#L56)|
|`Multinacci.CanonicalPoint.zero_shift`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S1/guarded-layers/PointChallenge.lean#L68)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S1/guarded-layers/Endpoint.lean#L88)|

### components/S1/cycle-flag

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/4178ef9eae0beb69f9e52476352e61e7fea92537/cycle-flag) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S1/cycle-flag/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`NP13.cycle_flag`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S1/cycle-flag/FlagChallenge.lean#L11)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S1/cycle-flag/CycleFlag.lean#L10)|

### components/S2/residuals

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/residuals) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/residuals/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`PartialObservation.one_sink`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/residuals/Challenge.lean#L15)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/residuals/DeadResidual.lean#L15)|

### components/S2/shift-bounds

[Original source](https://github.com/Ranbaixin/tribonacci-shift-complexity/tree/2e0c6a9a977f60bf8f5b7eaef31becd370f662d7/shift-bounds) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`Multinacci.cap`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/Challenge.lean#L26)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/MultinacciCap.lean#L5)|
|`Multinacci.step`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/Challenge.lean#L24)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/MultinacciCap.lean#L3)|
|`OffsetGeneral.cap`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/Challenge.lean#L36)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/OffsetGeneral.lean#L6)|
|`OffsetGeneral.step`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/Challenge.lean#L33)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/OffsetGeneral.lean#L3)|
|`Tribonacci.Growth.cap`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/Challenge.lean#L18)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/TribonacciCap.lean#L5)|
|`Tribonacci.Growth.step`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/Challenge.lean#L16)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/TribonacciCap.lean#L3)|
|`ceilOffset`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/OffsetGoal.lean#L4)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/Offset.lean#L1)|
|`sharpSubtraction`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/Challenge.lean#L41)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/Bridge.lean#L8)|
|`triThreshold`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/Challenge.lean#L44)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/6b8d11cba52e9a83849bdd54793ea51329e0618d/components/S2/shift-bounds/Bridge.lean#L13)|

## [Column-pair bounds and a five-row classification table](https://github.com/Ranbaixin/discrete-theory-proofs/releases/tag/code-methods-v1.0.0)

BibTeX key `dt-code-methods-v1.0.0`

### components/S12

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/65cef70985da4de3a410b1ee483a101c30137399) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/components/S12/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`Tests48.fourLabels`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/components/S12/Challenge.lean#L12)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/components/S12/Solution.lean#L16)|
|`Tests48.oneLabel`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/components/S12/Challenge.lean#L8)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/components/S12/Solution.lean#L11)|
|`Tests48.punctureTable`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/components/S12/Challenge.lean#L16)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/components/S12/Solution.lean#L21)|

### components/S15

[Original source](https://github.com/Ranbaixin/three-weight-code-involutions/tree/1413dd346d0a31f045bc0fcfebb2364e8a7bd49c) · [Comparison](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/components/S15/comparator.json)

|Lean declaration|Specification|Proof|
|---|---|---|
|`ThreeWeight.General.Clique32.constraints_iff`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/components/S15/Challenge.lean#L22)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/components/S15/Clique32Exact.lean#L20)|
|`ThreeWeight.General.Clique32.twelve_distinct`|[Statement](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/components/S15/Challenge.lean#L25)|[Proof](https://github.com/Ranbaixin/discrete-theory-proofs/blob/c505b5f315522b38205e4b6f85925a1fb4f08ee2/components/S15/Clique32Exact.lean#L29)|
