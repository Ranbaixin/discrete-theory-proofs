"""Count the admissible moves that introduce a zero column in the four S7 examples."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import argparse
import json

DIGEST = "521afe0962cb4ff66b4b992db45d0182b8a3dbc172d46c7c525c27bb46aee821"
EXPECTED = {"P": 3, "I": 1, "II": 2, "III": 0}
PARITIES = [bytes((u & x).bit_count() % 2 for x in range(256)) for u in range(1, 256)]
WEIGHTS = {20, 24, 28}


def check_case(columns):
    if len(columns) != 48 or not all(type(x) is int and 1 <= x <= 255 for x in columns):
        raise ValueError("expected 48 nonzero column labels")
    if any(sum(row[x] for x in columns) not in WEIGHTS for row in PARITIES):
        raise ValueError("unexpected original weight")
    checked = 0
    witnesses = []
    support = sorted(set(columns))
    for a, b, c in combinations(support, 3):
        d = a ^ b ^ c
        if d <= c or d not in support:
            continue
        checked += 1
        source = [a, b, c, d]
        # The translate through zero is the only possible destination here.
        destination = sorted(a ^ x for x in source)
        moved = columns.copy()
        for x in source:
            moved.remove(x)
        moved.extend(destination)
        counts = Counter(sum(row[x] for x in moved) for row in PARITIES)
        if set(counts) <= WEIGHTS:
            witnesses.append(dict(source=source, destination=destination,
                                  frequencies=[counts[w] for w in sorted(WEIGHTS)]))
    return dict(tested=checked, accepted=len(witnesses), witnesses=witnesses)


def evaluate(data):
    report = {k: check_case(data["columns"][k]) for k in EXPECTED}
    if sum(r["tested"] for r in report.values()) != 2271:
        raise ValueError("number of occupied planes")
    if {k: r["accepted"] for k, r in report.items()} != EXPECTED:
        raise ValueError("zero-column move counts")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", type=Path, help="S7 cases.json with the original line endings")
    data = parser.parse_args().cases.read_bytes()
    if sha256(data).hexdigest() != DIGEST:
        parser.error("unexpected SHA256 for S7 cases.json")
    print(json.dumps(evaluate(json.loads(data)), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
