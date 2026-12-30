"""Check a released component against a frozen public Palomar record. Offline, Python 3.11+."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import zipfile

HERE = Path(__file__).resolve().parent
TABLE = "8678b954e4290aa87446ff6a322fba7c3bf4918e18508c481241add6b4587781"
INDEX = "1cf93787302aaafd32c7145b8c86b7e76a218306b323618004f0faf864733c01"
BASE = "https://data.palomar-registry.org/"
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def need(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path, expected, limit=1 << 20):
    need(not path.is_symlink() and path.is_file(), "expected regular file " + str(path))
    with path.open("rb") as f:
        data = f.read(limit + 1)
    need(len(data) <= limit and sha(data) == expected, "size or SHA256 mismatch for " + str(path))
    return data


def select(key):
    table = read(HERE / "registrations.tsv", TABLE).decode()
    pins = {r["component"]: r for r in csv.DictReader(io.StringIO(table), delimiter="\t")}
    need(key in pins, "no frozen registration for this component in this edition")
    row = pins[key]
    groups = json.loads(read(HERE / "index.json", INDEX))["collections"]
    (group, release), = ((g, d) for g, d in groups.items() if key in d["components"])
    component = release["components"][key]
    rid = row["registration"]
    need(component["registry"] == f"https://palomar-registry.org/entry.html?id={rid}&version=1",
         "registry link mismatch")
    stem = rid + "-v1"
    route = f"evidence/{stem}/{row['evidence_tree_sha256']}/"
    links = {"entry.json": BASE + "entries/" + stem + ".json",
             "mechanical-report.json": BASE + route + "mechanical-report.json",
             "review.json": BASE + route + "review.json"}
    tag = release["tag"]
    result = dict(component=key, collection=group, registration=rid, version=1,
                  targets=component["targets"], review_warning_count=int(row["warnings"]),
                  source=component["source"], registered_commit=component["revision"],
                  record_files=links, release=release["release"], tag=tag,
                  zip_asset=release["assets"][tag + ".zip"], checked=False)
    return row, result


def check_record(row, info, folder):
    record = json.loads(read(folder / "entry.json", row["entry_sha256"]))
    src, ver, rev = record["source"], record["verification"], record["review"]
    rid, commit = info["registration"], info["registered_commit"]
    need((record["id"], record["version"], record["status"]) == (rid, 1, "registered")
         and src["commit"] == commit and src["tree_url"] == info["source"], "record identity")
    need(ver["evidence_tree_sha256"] == row["evidence_tree_sha256"] and
         BASE + ver["evidence_path"] + "review.json" == info["record_files"]["review.json"],
         "evidence location")
    mechanical = json.loads(read(folder / "mechanical-report.json", ver["mechanical_report_sha256"]))
    review = json.loads(read(folder / "review.json", rev["report"]["sha256"]))
    for report in (mechanical, review):
        need(report["source"]["commit"] == commit and
             report["source"]["repository"] == src["repository"], "report source")
    warnings = [finding["message"] for item in review["checks"] for finding in item["findings"]]
    need(review["submission_id"] == record["submission"]["submission_id"] and
         review["mechanical_report"] == ver["workflow_url"] == mechanical["workflow_url"] and
         review["outcome"] == rev["outcome"] and not review["requested_changes"] and
         warnings == rev["warnings"] and len(warnings) == info["review_warning_count"], "review linkage")
    accepted = sorted(a["name"] for a in mechanical["kernel_attempts"]
                      if a["status"] == "accepted" and a["exit_code"] == 0)
    need(accepted == ["con-ron", "nanoda"] and mechanical["status"] == "pass"
         and not mechanical["errors"] and not mechanical["warnings"], "mechanical report")
    # Palomar uses a protected challenge module. The original comparator has its own hash.
    protected = mechanical["protected_config"].encode()
    need(sha(protected) == ver["protected_config_sha256"] == mechanical["protected_config_sha256"],
         "protected comparator")
    original = mechanical["comparator"]
    protected_cfg = json.loads(protected)
    need(re.fullmatch(r"PalomarCanonical[0-9a-f]{24}\.Challenge", protected_cfg["challenge_module"])
         and protected_cfg["external_kernels"] == {}
         and protected_cfg["solution_module"] == original["solution_module"] == mechanical["solution"]["module"]
         and original["challenge_module"] == mechanical["challenge"]["module"], "comparison modules")
    names = info["targets"]
    for cfg in (record["formalization"], original, protected_cfg):
        need(cfg["theorem_names"] == names and not cfg["definition_names"] and
             set(cfg["permitted_axioms"]) == AXIOMS, "comparison targets or axiom policy")
    need(len(set(names)) == len(names) == int(row["targets"]), "target count")
    info.update(registered_at=record["registered_at"], reported_kernels=accepted,
                review_outcome=review["outcome"])
    return record, mechanical


def check_zip(row, info, entry, report, archive, source):
    raw = read(archive, info["zip_asset"]["sha256"], 8 << 20)
    prefix = info["tag"] + "/components/" + info["component"] + "/"
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        need(len(set(z.namelist())) == len(z.namelist()), "duplicate ZIP path")
        files = {n[len(prefix):]: z.read(n) for n in z.namelist() if n.startswith(prefix)}
    lean = sorted(n for n in files if n.endswith(".lean"))
    inventory = "".join(sha(files[n]) + "  " + n + "\n" for n in lean).encode()
    need(len(lean) == int(row["lean_files"]) and sha(inventory) == row["lean_sources_sha256"],
         "Lean project inventory")
    sub = entry["source"].get("project_path")
    path = sub + "/" if sub else ""
    parts = ("challenge", "solution", "lake_manifest", "lakefile", "comparator",
             "formalization", "license")
    inspected = set(lean)
    need(report["license"] == entry["source"]["license"] and report["license"]["path"] == "LICENSE",
         "repository license")
    for part in parts:
        field = report[part]
        # The published license digest describes the repository root, even for subprojects.
        base = "" if part == "license" else path
        name = field["path"].removeprefix(base)
        need(field["path"] == base + name and name in files and
             sha(files[name]) == field["sha256"], "reported file mismatch for " + part)
        inspected.add(name)
    spec = entry["formalization"]
    for role in ("challenge", "solution"):
        need(report[role]["path"] == spec[role + "_path"] and
             report[role]["sha256"] == entry["verification"][role + "_sha256"], role + " digest")
    cfg = json.loads(files["comparator.json"])
    need(report["comparator"]["path"] == spec["comparator_config_path"] == path + "comparator.json"
         and all(report["comparator"][k] == v for k, v in cfg.items()), "source comparator")
    need(files["lean-toolchain"].decode().strip() == spec["lean_toolchain"] == report["lean_toolchain"],
         "Lean version")
    inspected.add("lean-toolchain")
    locked = json.loads(files["lake-manifest.json"])["packages"]
    pins = [(d["name"], d["revision"]) for d in spec["project_dependencies"]]
    reported = [{k: p[k] for k in ("name", "repository", "revision")} for p in report["project_dependencies"]]
    need(reported == spec["project_dependencies"] and len({name for name, _ in pins}) == 9 and
         sorted(pins) == sorted((p["name"], p["rev"]) for p in locked),
         "dependency revisions")
    if source is not None:
        # Check only the named inputs in a separate source snapshot. Never run Git or Lean.
        repo = source.resolve(strict=True)
        for name in sorted(inspected):
            dest = repo / path / name
            need(dest.resolve() == dest and dest.is_relative_to(repo), "outside source tree or symlink")
            read(dest, sha(files[name]))
        if path:
            read(repo / "LICENSE", sha(files["LICENSE"]))
    info.update(lean_files=len(lean), component_inputs=len(inspected), dependency_pins=len(pins),
                source_directory_checked=source is not None, checked=True)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("component", help="exact component ID, e.g. F1")
    cli.add_argument("--records", type=Path, help="directory with the three downloaded public JSON files")
    cli.add_argument("--zip", type=Path, help="official release ZIP")
    cli.add_argument("--source", type=Path, help="optional repository root at the registered commit")
    args = cli.parse_args()
    if bool(args.records) != bool(args.zip) or (args.source and not args.zip):
        cli.error("supply --records and --zip together, optionally with --source")
    row, info = select(args.component)
    if args.records:
        entry, report = check_record(row, info, args.records)
        check_zip(row, info, entry, report, args.zip, args.source)
    print(json.dumps(info, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, RuntimeError) as exc:
        sys.exit("registry check failed: " + str(exc))
