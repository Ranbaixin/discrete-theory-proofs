#!/usr/bin/env python3
"""Prepare a separate challenge/solution comparison for one Discrete Theory ZIP component."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import runpy
import sys


REPLAY = "ac683cc8053325e35a0cb411161dc32f0be4d67fa6165d5338d00989f983721b"
STATEMENTS = "aa94d31ae246f7446cf292653e7e157fab71d5656438f53b3e49ad5c5c8500d5"
KERNELS = {
    "con-ron": ["con-ron", "--verified", "--jobs=1"],
    "nanoda": ["nanoda_bin"],
}


def require(test, message):
    if not test:
        raise ValueError(message)


def pinned(path, digest):
    require(path.is_file() and not path.is_symlink(), f"expected a file: {path.name}")
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == digest, f"wrong copy of {path.name}")
    return data


def scope():
    reader = Path(__file__).with_name("replay.py")
    pinned(reader, REPLAY)
    table = pinned(reader.with_name("statements.tsv"), STATEMENTS)
    api = runpy.run_path(str(reader))
    files = api["read_sources"](Path.cwd())
    group, label, entry, _, _, names = api["plan"](files)
    config = json.loads(files["comparator.json"])
    # Only B26 has a second release configuration for the registry.
    if label == "B26":
        require(json.loads(files["palomar.json"]) ==
                {k: v for k, v in config.items() if k != "external_kernels"}, "B26 scope")
    allowed = {"challenge_module", "solution_module", "theorem_names", "permitted_axioms",
               "definition_names", "external_kernels"}
    require(config.keys() <= allowed and config.get("definition_names", []) == [],
            "unexpected comparison settings")
    require(config.get("external_kernels", KERNELS) == KERNELS, "unexpected kernel commands")
    config["external_kernels"] = KERNELS
    rows = [r for r in csv.DictReader(table.decode("utf-8").splitlines(), delimiter="\t")
            if (r["group"], r["component"]) == (group, label)]
    by_name = {r["declaration"]: r for r in rows}
    require(len(rows) == len(names) and by_name.keys() == set(names), "target mismatch")
    require(all(r["challenge_module"] == config["challenge_module"] and
                r["solution_module"] == entry for r in rows), "module mismatch")
    return group, label, config, by_name


def check_audit(data, rows):
    """Compare a previously saved transcript with the per-declaration records."""
    pending = set(rows)
    for line in data.decode("utf-8").splitlines():
        match = re.fullmatch(
            r"'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]+)\])", line)
        require(match and match[1] in pending, "extra, malformed or repeated audit line")
        name = match[1]
        found = sorted(match[2].split(", ")) if match[2] else []
        expected = rows[name]["axioms"]
        require(found == ([] if expected == "none" else expected.split(",")),
                f"axiom list changed at {name}")
        pending.remove(name)
    require(not pending, f"missing audit results: {sorted(pending)}")


def main():
    p = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    out = p.add_mutually_exclusive_group()
    out.add_argument("--config", action="store_true", help="emit the comparison JSON")
    out.add_argument("--queries", action="store_true", help="emit Lean axiom queries")
    out.add_argument("--audit", metavar="FILE", type=Path, help="check saved query output")
    args = p.parse_args()
    require(sys.flags.isolated, "use python3 -IB")
    group, label, config, rows = scope()
    solution = config["solution_module"]
    names = config["theorem_names"]
    if args.config:
        print(json.dumps(config, indent=2))
    elif args.queries:
        print("import", solution)
        for name in names:
            print("#print axioms", name)
    elif args.audit is not None:
        check_audit(args.audit.read_bytes(), rows)
        print(f"{group}/{label} | {len(names)} axiom lists match the recorded sets.")
    else:
        print(f"{group}/{label} | {config['challenge_module']} vs {solution} | {len(names)} targets")
        for name in names:
            r = rows[name]
            print(name, r["challenge_file"], r["proof_file"], r["axioms"], sep="\t")
        print("Preview only. See COMPARE.md to run Lake and check the two exports.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, csv.Error) as exc:
        sys.exit(f"Stopped: {exc}")
