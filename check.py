"""Check the local index and optionally its content archives with Python 3.11+.

Use a trusted copy. No ZIP member is extracted or executed.
"""
import argparse
import csv
from hashlib import sha256
from io import BytesIO, StringIO
import json
from pathlib import Path
import sys
from zipfile import BadZipFile, ZipFile

HERE = Path(__file__).resolve().parent
# Digest of SHA256SUMS with the line for this script removed.
INVENTORY = "79d5af57fad82cc04d8da8aed440914b5f35e8f9a149fa5778abb63e0bd41fc6"
CODES = tuple(f"Z{k:02d}" for k in range(1, 10)) + ("M01", "M02", "U01", "U02")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def local(path):
    require(path.is_file() and not path.is_symlink(), f"missing or linked file: {path.name}")
    with path.open("rb") as stream:
        data = stream.read((8 << 20) + 1)
    require(len(data) <= 8 << 20, f"file too large: {path.name}")
    return data


def manifest(files):
    return "".join(f"{digest(files[n])}  {n}\n" for n in sorted(files)).encode()


def catalogue():
    listing = local(HERE / "SHA256SUMS")
    lines = listing.splitlines(keepends=True)
    others = b"".join(line for line in lines if not line.endswith(b"  check.py\n"))
    require(digest(others) == INVENTORY, "wrong index inventory")
    names = [line.split("  ", 1)[1] for line in others.decode().splitlines()]
    files = {name: local(HERE / name) for name in names + ["check.py"]}
    require(manifest(files) == listing, "index contents differ from SHA256SUMS")
    doc = json.loads(files["releases.json"])
    releases = doc["series"] | doc["supplements"]
    require(set(releases) == set(CODES), "wrong release list")
    expected = {}
    for info in releases.values():
        name = info["tag"] + ".zip"
        assets = info["assets"]
        line = f"{assets[name]['sha256']}  {name}\n".encode()
        require(digest(line) == assets["SHA256SUMS"]["sha256"], f"checksum record for {name}")
        expected[name] = line
    require(b"".join(expected[n] for n in sorted(expected)) == files["DOWNLOADS.sha256"],
            "wrong ZIP list")

    rows = csv.DictReader(StringIO(files["locations.tsv"].decode()), delimiter="\t")
    groups = {code: {} for code in CODES}
    for row in rows:
        targets = groups[row["group"]].setdefault(row["component"], set())
        require(row["declaration"] not in targets, "duplicate target")
        targets.add(row["declaration"])
    return releases, groups


def check_zip(path, code, release, targets):
    tag = release["tag"]
    data = local(path)
    require(digest(data) == release["assets"][path.name]["sha256"], f"wrong ZIP: {path.name}")
    prefix = tag + "/"
    with ZipFile(BytesIO(data)) as z:
        files = {n.removeprefix(prefix): z.read(n) for n in z.namelist() if n.startswith(prefix)}
        count = len(z.namelist())
    require(len(files) == count, f"unexpected ZIP names in {code}")
    listing = files.pop("SHA256SUMS")
    require(manifest(files) == listing, f"wrong contents in {code}")

    primary = code.startswith("Z")
    info = json.loads(files["CATALOG.json" if primary else "CONTENTS.json"])
    require(info["tag"] == tag and info["series" if primary else "edition"] == code, code)
    groups = {}
    if primary:
        for name, comp in info["components"].items():
            groups[name] = (comp["config"], [x["name"] for x in comp["targets"]])
    else:
        for project in info.get("projects", []):
            name = project["directory"].removeprefix("components/")
            require(name not in groups, f"duplicate project in {code}")
            groups[name] = ("comparator.json", list(project["declarations"]))
    require(groups.keys() == targets.keys(), f"project list differs for {code}")
    for name, (config, declared) in groups.items():
        spec = json.loads(files[f"components/{name}/{config}"])
        compared = spec["theorem_names"]
        require(len(compared) == len(declared) == len(targets[name])
                and set(compared) == set(declared) == targets[name],
                f"target list differs for {code}/{name}")
    total = sum(map(len, targets.values()))
    require(total == info.get("target_count", 0), f"target count differs for {code}")
    return count, len(groups), total


def main():
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    cli.add_argument("--archives", action="append", type=Path, metavar="DIR",
                     help="also check all thirteen named ZIPs in DIR, or just the list in --only")
    cli.add_argument("--only", action="extend", nargs="+", choices=CODES, metavar="ID",
                     help="check the selected collections, e.g. --only Z03 Z01")
    opt = cli.parse_args()
    if opt.archives:
        if len(opt.archives) != 1:
            cli.error("use one archive directory")
        opt.archives = opt.archives[0]
    chosen = opt.only or CODES
    if opt.only and not opt.archives:
        cli.error("--only requires --archives")
    if len(set(chosen)) != len(chosen):
        cli.error("duplicate --only ID")
    releases, targets = catalogue()
    print("Index verified. Content archives are separate.")
    totals = [0, 0, 0]
    for code in chosen:
        item = releases[code]
        name = item["tag"] + ".zip"
        if opt.archives is None:
            print(code, name, item["release"])
        else:
            row = check_zip(opt.archives / name, code, item, targets[code])
            totals = [x + y for x, y in zip(totals, row)]
            print(code, name, "OK")
    if opt.archives is not None:
        files, projects, declarations = totals
        project_label = "Lean project" if projects == 1 else "Lean projects"
        target_label = "comparison target" if declarations == 1 else "comparison targets"
        print(f"Checked {len(chosen)}/{len(CODES)} archives, {files} files, "
              f"{projects} {project_label}, {declarations} {target_label}.")
    print("No Lean compilation, kernel replay or registration check was performed.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, BadZipFile) as err:
        sys.exit(f"check failed: {err}")
