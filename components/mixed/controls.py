"""Cross-check the two sets of finite results and the evaluator's domain."""
import json
from math import gcd
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Enable assertions.")

root = Path(__file__).resolve().parent
evaluator = run_path(str(root / "mixed_exact.py"))
exact = evaluator["exact"]
literal = run_path(str(root / "cross.py"))["full_machine"]


def load(filename):
    return json.loads((root / filename).read_text(encoding="utf-8"))


def check_domains():
    invalid = ((1, 3, 2), (2, 1, 3), (2, 3, -1), (6, 2, 1), (6, 3, 1))
    for triple in invalid:
        try:
            exact(*triple)
        except AssertionError:
            continue
        raise AssertionError(f"unexpectedly accepted {triple}")
    # Direct minimization also works in the two non-coprime cases.
    assert literal(6, 2, 1) == (14, 12**2 * 13)
    assert literal(6, 3, 1) == (28, 18**2 * 19)
    assert [exact(2, 3, s) for s in range(1, 5)] == [32, 102, 282, 625]
    assert [exact(3, 2, s) for s in range(2)] == [4, 14]


def check_tables():
    full, cross = load("full.json"), load("cross.json")
    first, second = {}, {}
    for k, m, s, p, gen, count, *_ in full["rows"]:
        assert (k, m, s) not in first and gcd(k, m) == 1
        assert p == m * k**s and gen == m + s
        if m >= 2:
            assert count == exact(k, m, s)
        first[k, m, s] = count
    for k, m, s, count in cross["rows"]:
        assert (k, m, s) not in second and count == exact(k, m, s)
        second[k, m, s] = count
    common = first.keys() & second.keys()
    assert len(first) == full["cases"] == 95
    assert len(second) == cross["full_machine_cases"] == 72
    assert len(common) == 45 and all(first[t] == second[t] for t in common)
    print(f"full={len(first)} cross={len(second)} common={len(common)} "
          f"distinct={len(first.keys() | second.keys())}")


if __name__ == "__main__":
    check_domains()
    check_tables()
    print("Five rejected inputs and two non-coprime counts verified.")
