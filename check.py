"""Verify an extracted edition, then run only the selected local checks."""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
COMPONENTS = ROOT / "components"


def verify_tree():
    manifest = ROOT / "SHA256SUMS"
    if manifest.is_symlink():
        raise ValueError("symlink")
    expected = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        key, name = line.split("  ", 1)
        if not re.fullmatch("[a-f0-9]{64}", key) or name in expected:
            raise ValueError("invalid or duplicate entry")
        expected[name] = key
    found = {}
    for item in ROOT.rglob("*"):
        if item.relative_to(ROOT).parts[0] == ".git":
            continue
        if item.is_symlink():
            raise ValueError("symlink")
        if item.is_file() and item != manifest:
            found[item.relative_to(ROOT).as_posix()] = sha256(item.read_bytes()).hexdigest()
    mismatch = sorted(k for k in expected.keys() | found.keys() if expected.get(k) != found.get(k))
    if mismatch or not found:
        raise ValueError(f"inventory differs: {mismatch}")
    print("Verified", len(found), "files against SHA256SUMS.", flush=True)


def run(component, script, *args, compare=None):
    folder = COMPONENTS / component
    cmd = [sys.executable, "-IB", str(folder / script), *args]
    result = subprocess.run(cmd, cwd=folder, check=True, stdout=subprocess.PIPE)
    data = result.stdout.replace(b"\r\n", b"\n")
    if compare and data != (folder / compare).read_bytes():
        raise ValueError(f"{component}/{compare} differs")
    print("OK", component + "/" + script, sha256(data).hexdigest(), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--quick", action="store_true", help="short self-contained checks")
    group.add_argument("--full", action="store_true", help="all self-contained checks")
    parser.add_argument("--inputs", type=Path, help="additional public data, kept outside this tree")
    opt = parser.parse_args()
    if not __debug__:
        parser.error("assertions must be enabled")
    verify_tree()
    if opt.quick or opt.full:
        run("fibonacci", "fibonacci.py", "--self-test")
        run("mixed", "controls.py")
        if opt.full:
            run("power", "reproduce.py")
            run("spectrum", "check.py", compare="check.txt")
            for script, output in (("verify", "certificate"), ("cross", "cross"), ("full", "full"),
                                   ("probes", "probes"), ("sharp", "sharp")):
                run("mixed", script+".py", compare=output+".json")
            run("dyadic", "Finite/replay.py")
        else:
            run("dyadic", "Finite/replay.py", "--count", "1")
    if opt.inputs:
        data = opt.inputs.resolve(strict=True)
        run("planes48", "zero_moves.py", data / "cases.json", compare="zero_moves.json")
        args = [data / "lengths.tex", "--compare-48", data / "companion.tex"]
        run("codes42", "verify.py", *args)
        run("codes42", "controls.py", *args)
        run("tribonacci", "tribonacci_tables.py", "--self-test", data / "v3.tex")
    else:
        print("Skipped the three external-input components. See README.md.")


if __name__ == "__main__":
    main()
