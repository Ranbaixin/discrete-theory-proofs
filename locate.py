#!/usr/bin/env python3
"""Find a released Lean declaration and optionally read its source offline.

Use a trusted checkout with Python 3.11 or later. See FIND.md.
SPDX-License-Identifier: MIT
"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import sys
import zipfile

HERE = Path(__file__).resolve().parent
REPO = "https://github.com/Ranbaixin/discrete-theory-proofs"
PINS = {
    "locations.tsv": "c3e3f5512ce3d40f7d4aebafd3342c2b0e49006e3a1b909da49263265f8efdf3",
    "lean-pool.tsv": "ce8bbf90f18f6d267cc51fa289148c616f6d0ee39b58993948c019f1834b834d",
    "index.json": "1cf93787302aaafd32c7145b8c86b7e76a218306b323618004f0faf864733c01",
    "releases.json": "b8e034777b736466dfe5d6b2fee9b44d2583bada6d3cadef058a726c15190c6b",
    "software.csl.json": "52fc7800d252ef0ebb0cc7bbdbc30d9245e2ef685a221711894a16b84cbb4ae4",
}


def checked(path, expected, limit):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"expected a regular file: {path.name}")
    with path.open("rb") as f:
        data = f.read(limit + 1)
    if len(data) > limit or hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"wrong version or damaged file: {path.name}")
    return data


def records():
    text = {k: checked(HERE / k, pin, 1 << 20).decode("utf-8") for k, pin in PINS.items()}
    releases = json.loads(text["releases.json"])
    series = releases["series"] | releases["supplements"]
    main = json.loads(text["index.json"])["collections"]
    keys = {c["URL"]: c["id"] for c in json.loads(text["software.csl.json"])}
    references = {(r["project"], r["comparison"]): r["proof_reference"]
                  for r in csv.DictReader(io.StringIO(text["lean-pool.tsv"]), delimiter="\t")}
    for row in csv.DictReader(io.StringIO(text["locations.tsv"]), delimiter="\t"):
        code, key = row["group"], row["component"]
        pub = series[code]
        tag = pub["tag"]
        filename = tag + ".zip"
        asset = pub["assets"][filename]
        config = "palomar.json" if key == "B26" else "comparator.json"
        directory = "components/" + key
        base = REPO + "/blob/" + pub["commit"] + "/"
        component = main[code]["components"][key] if code in main else {}
        info = dict(collection=code, component=key, name=row["declaration"],
                    citation_key=keys[pub["release"]], tag=tag, release=pub["release"],
                    commit=pub["commit"], source_commit=row["original_proof"].split("/blob/")[1][:40],
                    config=base + directory + "/" + config, component_registry=component.get("registry"),
                    note=None,
                    zip=asset["url"], sha256=asset["sha256"], pool=None)
        for side in ("challenge", "proof"):
            src = row[side]
            path, line = src.removeprefix(base).rsplit("#L", 1)
            info[side] = dict(url=src, original=row["original_" + side],
                              member=tag + "/" + path, line=int(line))
        if row["project"]:
            info["pool"] = {k: row[k] for k in ("project", "comparison", "pr", "merge", "task", "answer")}
            info["pool"]["proof_reference"] = references[row["project"], row["comparison"]]
            port = next(p for p in component["ports"] if p["merge"] == row["merge"])
            if "port_source" in port:
                info["pool"]["port_source"] = port["port_source"]
                info["note"] = "The Lean Pool port uses an earlier source revision."
        if key == "B26":
            info["note"] = "Only collision has a direct upstream pair. Use palomar.json for all three."
        yield info


def matches(item, args):
    if args.collection and item["collection"] != args.collection:
        return False
    if args.component and item["component"] != args.component:
        return False
    pool = item["pool"] or {}
    if args.project and pool.get("project") != args.project:
        return False
    if args.query is None:
        return True
    names = [item["name"]]
    if pool:
        names.extend((pool["comparison"], pool["proof_reference"]))
    if args.exact:
        return args.query in names
    return any(args.query.casefold() in name.casefold() for name in names)


def excerpt(item, path, length):
    # Read the same bounded bytes that were checked. Never extract or run a ZIP entry.
    data = checked(path, item["sha256"], 8 << 20)
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        config = item["config"].rsplit("/", 1)[1]
        root = item["tag"] + "/components/" + item["component"] + "/"
        if item["name"] not in json.loads(archive.read(root + config))["theorem_names"]:
            raise ValueError("target absent from the selected comparison")
        for side in ("challenge", "proof"):
            src = item[side]
            start = src["line"] - 1
            lines = archive.read(src["member"]).decode("utf-8").splitlines()
            if not 0 <= start < len(lines):
                raise ValueError("source line out of range")
            words = lines[start].strip().removeprefix("public ").split()
            if (len(words) < 2 or words[0] != "theorem" or
                    not ("." + item["name"]).endswith("." + words[1])):
                raise ValueError("declaration anchor mismatch")
            src["excerpt"] = lines[start:start + length]
    item["zip_checked"] = True


def detail(item):
    print(item["collection"], item["component"], item["name"])
    for label, key in (("Cite software", "citation_key"), ("Release", "release"),
                       ("Release commit", "commit"), ("Original commit", "source_commit"),
                       ("Comparison", "config"), ("ZIP", "zip"), ("SHA256", "sha256")):
        print(label, item[key])
    if item.get("zip_checked"):
        print("ZIP digest, target and both line anchors checked. Lean was not run.")
    for side, label in (("challenge", "Specification (may omit proof)"), ("proof", "Proof entry")):
        src = item[side]
        print(label, src["url"])
        print("Original", src["original"])
        print("Member", src["member"], "line", src["line"])
        if "excerpt" in src:
            print("Source excerpt")
            for n, line in enumerate(src["excerpt"], src["line"]):
                print(f"{n:6}  {line}")
    if item["component_registry"]:
        print("Palomar entry for component", item["component_registry"])
    pool = item["pool"]
    if pool:
        print("Lean Pool", pool["project"], pool["comparison"], "PR #" + pool["pr"])
        print("Task", pool["task"])
        print("Answer", pool["answer"])
        print("Upstream proof reference", pool["proof_reference"])
    else:
        print("No direct Lean Pool pair listed in this edition.")
    if item["note"]:
        print(item["note"])
    if pool and "port_source" in pool:
        print("Port source", pool["port_source"])


def nonblank(text):
    if not text.strip():
        raise argparse.ArgumentTypeError("supply a nonempty filter value")
    return text


def main():
    parser = argparse.ArgumentParser(description="Find release and comparison names without a network.")
    parser.add_argument("query", nargs="?", help="substring of a Lean name (case insensitive)")
    parser.add_argument("--exact", action="store_true", help="require a full case-sensitive name")
    parser.add_argument("--component", type=nonblank, help="release component, e.g. F1 or S2/residuals")
    parser.add_argument("--collection", type=nonblank, help="collection code, e.g. Z03")
    parser.add_argument("--project", type=nonblank, help="Lean Pool project, e.g. FibonacciShifts")
    parser.add_argument("--json", action="store_true", help="return an array of complete records")
    parser.add_argument("--zip", type=Path, help="inspect a matching release ZIP for one result")
    parser.add_argument("--lines", type=int, help="source lines per excerpt, starting at the link (default 6)")
    args = parser.parse_args()
    if (args.exact and args.query is None) or (args.query is not None and not args.query.strip()):
        parser.error("supply a nonempty name")
    if args.lines is not None and (args.zip is None or args.lines < 1):
        parser.error("--lines needs --zip and a positive number")
    try:
        items = [item for item in records() if matches(item, args)]
        if args.zip:
            if len(items) != 1:
                parser.error(f"--zip needs one result, found {len(items)}. Narrow the search first.")
            excerpt(items[0], args.zip, args.lines or 6)
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as err:
        parser.error(str(err))
    if args.json:
        print(json.dumps(items, ensure_ascii=False, indent=2))
    elif len(items) == 1:
        detail(items[0])
    elif items:
        print("Collection\tComponent\tDeclaration\tLean Pool project\tComparison")
        for item in items:
            pair = item["pool"] or {}
            print(item["collection"], item["component"], item["name"],
                  pair.get("project", "-"), pair.get("comparison", "-"), sep="\t")
    else:
        print("No matching target in this edition.", file=sys.stderr)
    return 0 if items else 1


if __name__ == "__main__":
    sys.exit(main())
