"""Exercise the format and arithmetic checks on local input. Python 3.10+."""
import argparse
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("verify42", Path(__file__).with_name("verify.py"))
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


def reject(reason, fn, *args):
    try:
        fn(*args)
    except ValueError as err:
        if str(err) == reason:
            print("rejected", reason)
            return
        raise
    raise RuntimeError("unexpected acceptance of " + reason)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tex", type=Path)
    parser.add_argument("--compare-48", type=Path)
    args = parser.parse_args()
    data = args.tex.read_bytes()
    other = args.compare_48.read_bytes() if args.compare_48 else None
    report = v.verify(data, other=other)
    original = report.pop("source_sha256")
    print("verified", original)
    shifted = (b"% layout\n" * 100 + data.replace(b"\r\n", b"\n")).replace(b"\n", b"\r\n")
    changed = v.verify(shifted, other=other)
    v.require(changed.pop("source_sha256") != original and changed == report, "shifted input")
    print("verified shifted lines and CRLF")
    reject("whole-file fingerprint", v.verify, shifted, original)
    reject("heavy header", v.verify, data + b"\n" + rb"$h$ & $t$ & Generator rows in order\\")
    reject("lifts marker", v.verify, data.replace(rb"\begin{verbatim}", b""))
    reject("certificate fingerprint", v.verify, data.replace(b"027aaca35d4", b"027aaca35d5"))

    # Run the arithmetic on modified table data to test it independently of the pins.
    cert = v.tables(data)

    def edit(key, old, new):
        rows = cert[key]
        v.require(sum(row.count(old) for row in rows) >= 1, "fixture")
        i = next(i for i, row in enumerate(rows) if old in row)
        return {**cert, key: rows[:i] + [rows[i].replace(old, new, 1)] + rows[i+1:]}

    reject("heavy weight", v.heavy_rows, edit("heavy", "32&", "33&")["heavy"])
    bad = edit("heavy", "027aaca35d4", "17f66d9f3b3")
    reject("independence", v.heavy_rows, bad["heavy"])
    reject("lift row", v.lift_table, edit("lifts", "0908", "0008"))
    reject("projection statistics", v.lift_table, edit("projection", "324", "323"))
    reject("rank-five support", v.rank_five, edit("five", " & 12 ", " & 13 ")["five"])
    projected, _ = v.lift_table(cert)
    reject("rank-five extension", v.mass, edit("five", "2880", "2848"), projected)
    reject("rank-six stabilizer", v.mass, edit("six", "1&16&8", "1&16&9"), projected)
    reject("printed mass totals", v.mass, edit("mass", "517769", "517768"), projected)
    reject("mass balance", v.mass, cert, projected[:-1])
    if other is not None:
        for i, label in [(14, "II"), (12, "III")]:
            lifts = list(cert["lifts"])
            lifts[i-1] = lifts[0]
            reject(f"matrix {label} != lift {i}", v.check_overlap, lifts, other)


if __name__ == "__main__":
    main()
