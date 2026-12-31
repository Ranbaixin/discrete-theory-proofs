"""Replay the 109 archived parameter pairs, or a short prefix, offline."""
import json
import runpy
import argparse
import gc
from pathlib import Path

if not __debug__:
    raise RuntimeError("Use standard Python with assertions enabled")
root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--count", choices=[1, 71, 103, 109], type=int, default=109)
limit = parser.parse_args().count
records = json.loads((root / "checked.json").read_bytes())
wanted = [(d, k) for k in range(11) for d in range(max(2, k+1), 2*k+5)]
wanted.extend(((12,11), (13,11), (18,11), (22,11), (13,12)))
wanted.extend(((15,12), (25,12), (32,8), (36,4), (28,11), (14,13)))
assert [(r["d"], r["k"]) for r in records["records"]] == wanted
finite = runpy.run_path(str(root / "cross.py"))["finite"]
totals = dict.fromkeys(("edges", "shorter_and_tied_tests", "states", "windows"), 0)
for i, ((d, k), result) in enumerate(zip(wanted, records["records"][:limit]), 1):
    new = finite(d, k)
    assert new == result, (d, k)
    for field in totals:
        totals[field] += new[field]
    if i in (71, 103, 109):
        name = {71:"manuscript_small", 103:"manuscript_large", 109:"trial"}[i]
        assert dict(totals, pairs=i) == records[name], name
    if i == limit or i % 10 == 0 or i >= 99 or i == 71:
        print("verified", i, "pairs", totals["windows"], "windows", totals["states"], "states", flush=True)
    gc.collect()
