# A sharp dimension bound for binary codes of length 48 with weights 20, 24 and 28

For binary linear codes of length 48 with nonzero weights in {20,24,28}, the largest dimension is eight. An example realizes all three weights. Zero and repeated columns are allowed. No symmetry is required.



## What to check

The file CompleteChallenge.lean gives the definitions and independent statements. Only the challenge uses proof placeholders. The development rooted at CompleteSolution.lean proves the following declarations.

- ThreeWeight.maximum_arbitrary_columns
- ThreeWeight.arbitrary_dimension_bound
- ThreeWeight.maximum_arbitrary_three

Run `bash reproduce.sh` in this directory on a system with Git, elan, bash, Python 3 and GNU coreutils. The first dependency fetch needs network access. The script checks the files, builds the solution, replays its root, checks the challenge separately and audits axioms. For independent comparison with the Lean, con-ron and NanoDa kernels, use the [Palomar full workflow](https://github.com/PalomarRegistry/PalomarSubmission/tree/44e9b92236abf993fa0e97c7d01046bd661a8d61) with the included comparator.json. The shell script alone does not run those external kernels.

[Source development](https://github.com/Ranbaixin/three-weight-code-involutions/tree/07725e890628d3189b0e930a7cffec02674656d8). The standalone challenge, metadata and reproducibility files may differ from the source tree. Consult VALIDATION.json for the scope of the deterministic checks.

No priority claim is made.

## Production and review

OpenAI Codex assisted with mathematical development, Lean implementation, testing and writing. DeepSeek Flash and Xiaomi MiMo models supported earlier mathematical investigations and checks across the project. The present review used separate Codex sessions and local deterministic verification. No model response is a proof premise. No human peer review is claimed.
