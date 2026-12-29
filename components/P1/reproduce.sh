#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
lake exe cache get
lake build CompleteSolution
lake env leanchecker --verbose CompleteSolution
lake env lean CompleteChallenge.lean
out=$(lake env lean --stdin <<'LEAN'
import CompleteSolution
#print axioms ThreeWeight.maximum_arbitrary_columns
#print axioms ThreeWeight.arbitrary_dimension_bound
#print axioms ThreeWeight.maximum_arbitrary_three
LEAN
)
printf '%s\n' "$out"
python3 - "$out" <<'PY'
import sys, re
roots=['ThreeWeight.maximum_arbitrary_columns', 'ThreeWeight.arbitrary_dimension_bound', 'ThreeWeight.maximum_arbitrary_three']
for r in roots:
    match = re.search(re.escape("'"+r+"' depends on axioms: [")+r"([^\]]*)\]",sys.argv[1])
    if not match or set(match[1].split(", ")) - {"propext","Classical.choice","Quot.sound"}:
        raise SystemExit("missing or unexpected axiom audit for "+r)
PY
sha256sum -c SHA256SUMS
