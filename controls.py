#!/usr/bin/env python3
"""Check paired controls for nine specified Discrete Theory v1.0.0 components."""
import argparse
import difflib
import hashlib
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys


# Pair the exact published input with a positive control in memory.
# Each edit records its expected number of occurrences in that input.
FIXES = {
    "B16": ("Negative.txt", [
        ("count i 28 ≤ 3", "count i 28 ≤ 4", 1),
        ("count i 28 = 5", "count i 28 = 4", 2),
        ("count i 20 = 50", "count i 20 = 49", 1),
        ("t ≤ 5 ∨ t = 6", "t ≤ 5 ∨ t = 7", 1),
    ]),
    "B8R2": ("Negative.txt", [("C ≤ 9", "C ≤ 10", 1)]),
    "B9S": ("Negative.txt", [("421+64*m", "420+64*m", 1), ("let p :=", "let _p :=", 1)]),
    "C2-L": ("negative.in", [("∀ r ≤ 7", "∀ r ≤ 6", 1)]),
    "F1": ("negative.in", [("hs : 1 ≤ s", "hs : 2 ≤ s", 1)]),
    "F2": ("Negative.txt", [("IsLeast Dimensions 8", "IsLeast Dimensions 9", 1)]),
    "T6": ("Negative.txt", [("d+1 ≤ n", "d ≤ n", 1)]),
    "T7-U": ("negative.in", [("hk : 1 ≤ k", "hk : 2 ≤ k", 1)]),
    "T7R": ("Negative.txt", [("m^2 ≤ n", "(m-1)^2 ≤ n", 1)]),
}

# SHA256 of all expected stdout bytes from lean -j1 --stdin, and line:column
# pairs in order. No wildcard for filenames, theorem names or other output.
MISMATCH = {
    "B16": ("74e91abd2bb73f4fbcc6412e8a66e0d5243379276f2c2206570f0910b52a48cc",
            "10:2,15:2,20:2,28:2,33:2"),
    "B8R2": ("448b40b08db21bec34e6d38dc65228928f9ba9ffb2abc7a971a1a99f2a7ab84c",
            "5:37"),
    "B9S": ("2150cffb48fa6f9236e4a7716763b0351bb78bd103010b634f5e505d6577c587",
            "9:45"),
    "C2-L": ("0f78bfd1f2372897de6d2fe2bd83159adff45f2eaa6117a0612ca8f1b09aee7f",
            "10:28"),
    "F1": ("c95632b2235c67fa18a90badbafcc7c5ccb12b4d7f0c1552ad8a590d10282173",
            "11:56"),
    "F2": ("3c7d528342eca350db5c441224dee25e807c83bd6619ee5f620c86f2b42486a1",
            "4:2"),
    "T6": ("7264bc58628c4d1b5cd50141ffbaf61e617902f7d088963f1773e2d8acadba87",
            "8:2"),
    "T7-U": ("b65bbcaaefe8d5572e077c7f5d9a6aec304081f1d1b82cb3b5f35d17b877d7cd",
            "10:21"),
    "T7R": ("5e5f5adda7fd13c82480bb89c853ca63bc2bb32443df3023476bfb185840d4c3",
            "3:133"),
}
READER = "ac683cc8053325e35a0cb411161dc32f0be4d67fa6165d5338d00989f983721b"
VERSION = ("Lean (version 4.35.0, x86_64-unknown-linux-gnu, commit "
           "eb6cafb7290e8bd5f2937522d8d804f58f02bafc, Release)")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def counterpart(label, data):
    positive = data.decode("utf-8")
    for old, new, count in FIXES[label][1]:
        require(positive.count(old) == count and old != new, "unexpected source edit")
        positive = positive.replace(old, new)
    return positive.encode("utf-8")


def parse(label, proc, negative):
    require(not proc.stderr, "unexpected stderr")
    if not negative:
        require(proc.returncode == 0 and not proc.stdout, "positive control did not pass cleanly")
        return
    require(proc.returncode == 1, "expected compiler exit 1 on the unchanged example")
    expected, positions = MISMATCH[label]
    text = proc.stdout.decode("utf-8")
    seen = re.findall(r"^<stdin>:([0-9]+:[0-9]+): error: (?:Application t|T)ype mismatch", text, re.M)
    require(seen == positions.split(","), f"unexpected mismatch locations {seen!r}")
    require(sha(proc.stdout) == expected, "the full diagnostic text differs")


def compiler(closure):
    env = os.environ.get("LEAN_PATH", "").split(os.pathsep)
    require(all(env), "run --check from the project directory under lake env")
    prefix = Path(subprocess.check_output(["lean", "--print-prefix"], text=True).strip()).resolve()
    lean = prefix / "bin/lean"
    require(subprocess.check_output([lean, "--version"], text=True).strip() == VERSION,
            "expected the pinned Linux x86-64 Lean 4.35.0 build")
    paths = [Path(p).resolve() for p in env]
    if prefix / "lib/lean" not in paths:
        paths.append(prefix / "lib/lean")
    lib = Path.cwd() / ".lake/build/lib/lean"
    require(lib in paths and lib.resolve() == lib, "missing or linked build path")
    for name in closure:
        obj = name.replace(".", "/") + ".olean"
        hits = [base / obj for base in paths if (base / obj).is_file()]
        require(hits == [lib / obj] and hits[0].resolve() == hits[0] and hits[0].stat().st_size,
                f"missing or shadowed module {name}")
    return lean


def run(label, closure, good, bad):
    lean = compiler(closure)
    for data, negative in [(good, False), (bad, True)]:
        proc = subprocess.run([lean, "-j1", "--stdin"], input=data, capture_output=True)
        try:
            parse(label, proc, negative)
        except ValueError:
            sys.stderr.buffer.write(proc.stdout + proc.stderr)
            raise
        if negative:
            print(proc.stdout.decode("utf-8"), end="")
        else:
            print("Positive input accepted with no output.")


def main():
    p = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    p.add_argument("--check", action="store_true", help="also send both inputs to Lean")
    args = p.parse_args()
    require(sys.flags.isolated, "use python3 -IB")
    reader = Path(__file__).with_name("replay.py")
    require(not reader.is_symlink() and reader.is_file() and sha(reader.read_bytes()) == READER,
            "place the pinned replay.py next to this script")
    api = runpy.run_path(str(reader))
    root = Path.cwd()
    files = api["read_sources"](root)
    group, label, entry, _, closure, _ = api["plan"](files)
    require(label in FIXES, f"no controls here for {group}/{label}. Supported: {', '.join(FIXES)}")
    filename = FIXES[label][0]
    bad = files[filename]
    good = counterpart(label, bad)
    print(f"{group}/{label} | lake build {entry} | {filename}")
    lines = difflib.unified_diff(bad.decode().splitlines(), good.decode().splitlines(),
                                 fromfile=filename, tofile="positive input", lineterm="", n=0)
    print("\n".join(lines), flush=True)
    if not args.check:
        print("Preview only. Lean did not run.")
        return
    run(label, closure, good, bad)
    require(api["read_sources"](root) == files, "source changed during checks")
    print(f"{group}/{label} | Exact negative output matched at {MISMATCH[label][1]}.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Check stopped: {exc}")
