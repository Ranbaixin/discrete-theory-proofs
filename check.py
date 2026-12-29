#!/usr/bin/env python3
"""Check the files and cross-references of a Discrete Theory source distribution offline."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def safe(name):
    check(isinstance(name, str) and name and not name.startswith("/") and
          not any(s in ("", ".", "..", ".git") for s in name.split("/")) and
          not re.search(r"[:\\\x00-\x1f]", name), "invalid path")
    file = ROOT / name
    check(file.resolve() == file and file.is_file(), "missing or indirect file: " + name)
    return file


def hashes():
    raw = safe("SHA256SUMS").read_bytes()
    results = {}
    for line in raw.decode("utf-8").splitlines():
        h, name = line.split("  ", 1)
        check(re.fullmatch("[a-f0-9]{64}", h) and name not in results and name != "SHA256SUMS",
              "bad inventory entry")
        check(hashlib.sha256(safe(name).read_bytes()).hexdigest() == h, "digest mismatch: " + name)
        results[name] = h
    required = {"CATALOG.json", "README.md", "THEOREMS.md", "CITATION.cff",
                "LICENSE", "CREDITS.md", "check.py"}
    check(required <= results.keys(), "incomplete software inventory")
    return results, hashlib.sha256(raw).hexdigest()


def verify():
    files, root = hashes()
    meta = json.loads(safe("CATALOG.json").read_bytes())
    check(meta["format"] == 1 and meta["components"], "wrong catalogue format")
    count = 0
    for label, component in meta["components"].items():
        check(re.fullmatch("[A-Za-z0-9-]+", label), "component name")
        prefix = f"components/{label}/"

        def read(name):
            check(prefix + name in files, "absent from inventory: " + name)
            return safe(prefix + name).read_bytes()

        check(read("lean-toolchain").decode().strip() == meta["toolchain"], label + " toolchain")
        deps = json.loads(read("lake-manifest.json"))["packages"]
        check([d["rev"] for d in deps if d["name"] == "mathlib"] == [meta["mathlib"]], label + " mathlib")
        check(all(d["type"] == "git" and re.fullmatch("[a-f0-9]{40}", d["rev"]) for d in deps),
              label + " dependency")
        read("LICENSE")
        read("formalization.yaml")
        config = json.loads(read(component["config"]))
        check(set(config["permitted_axioms"]) <= ALLOWED, label + " unexpected axiom allowance")
        read(config["challenge_module"].replace(".", "/") + ".lean")
        read(config["solution_module"].replace(".", "/") + ".lean")
        names = [row["name"] for row in component["targets"]]
        check(names == config["theorem_names"] and len(names) == len(set(names)) and names,
              label + " comparison targets")
        for row in component["targets"]:
            check(set(row["axioms"]) <= set(config["permitted_axioms"]), row["name"] + " axiom list")
            for key in ("challenge", "solution"):
                file, line = row[key].rsplit("#L", 1)
                lines = read(file).decode().splitlines()
                check(1 <= int(line) <= len(lines), row["name"] + " invalid line")
                if key == "solution":
                    check(files[prefix + file] == row["solution_sha256"], row["name"] + " solution")
            count += 1
    check(count == meta["target_count"], "target count")
    print(f"{meta['series']} {meta['version']} | {len(files)} listed files | "
          f"{len(meta['components'])} components | {count} comparison targets")
    print("SHA256SUMS", root)
    print("The listed files and catalogue agree. No proof checker was run.")
    return meta


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commands", metavar="ID", help="also show the Lean commands for one component")
    args = parser.parse_args()
    meta = verify()
    if args.commands is None:
        return
    label = args.commands
    if label not in meta["components"]:
        parser.error("choose one of " + ", ".join(meta["components"]))
    print("From the root of a fresh copy, in a shell with the pinned toolchain:")
    print(f"cd components/{label}")
    if label == "TRI33":
        print("lake exe cache get\nlake build Solution\nlake env leanchecker --verbose Solution")
    elif label == "B25":
        print("sha256sum --strict -c SHA256SUMS\nlake exe cache get\nlake env python3 -I reproduce.py")
    elif label == "B26":
        print("lake exe cache get\npython3 -IB tables.py\nbash compare.sh core ../check-core .lake/packages")
    else:
        print("bash reproduce.sh")


if __name__ == "__main__":
    main()
