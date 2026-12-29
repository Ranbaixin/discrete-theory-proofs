#!/usr/bin/env python3
"""Plan a release check offline, or replay a trusted build inside its Lake environment.

For the official Discrete Theory v1.0.0 component ZIPs, on Linux with Python 3.11+
and Lean 4.35.0. See REPLAY.md for preparation, assumptions and limits.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys

# series, component, solution, number of local modules, number of targets,
# replay method and SHA256 of the exact component file inventory
ROWS = """
M01 S1/cycle-flag CycleFlag 2 1 modules 5e7eeb2a40c72d2da18149829cc5afa3d918acc5938af6dad14bd748977c2b8b
M01 S1/guarded-layers PointSolution 8 4 modules bae44a8d97ecf60daf85ac0396121085125d37d8df3ea6dc63a8e9cd59e5c4e9
M01 S2/residuals Solution 2 1 modules df14a54be4bc1a4adbbd533b61bc8eb3cd7c553698e475d3ec931404397286b4
M01 S2/shift-bounds Solution 14 9 modules 160b841eafcd9aeea511e60a32537d53c7fa67d2190e143ac37f64a1bf1c2233
M02 S12 Solution 8 3 modules 743d300adce87fcb61d1e924d36a121ef4638f3e60b2090192d11c88a4634128
M02 S15 Clique32Exact 4 2 modules d518ad68e96f8b27cf39cfefad8ca2a96132cbf371d71e30c409cc3eeea2ff06
Z01 B11R LineSharp 23 2 modules 82429f319bdb727e7820b58f1703a8d99a65878ce47c41e7fd99236b6510630e
Z01 B15 PlaneSpectrum 10 6 modules 4650f2b7ef8c731eb0733a0b83dbd9fbc788c271edc31c7fb44de5baf5847a7f
Z01 B2 ExactSolution 12 1 fresh 33fd488b1a6d29524c241bb2c980e35f311a297b766977bdfd7656c43624179f
Z01 B3 PlaneSolution 13 1 fresh ee0591170863f31dd1dd54e436d63359b64e4fae96d92319aa8444f3917015c4
Z01 B9S TranslateSolution 6 1 modules 222ec17e3472718c04216a00ab35cc1bce19bb5046d0be2f596d3f486f8cc948
Z01 C2-L Solution 11 1 modules 82d7f5d4a97f274e8e678d6c0bc2438b37c51b9119f8984e58b42fb499aa45b3
Z01 P1 CompleteSolution 112 3 fresh 9611499c9a46025186205ba48bccee769abc8c9f257382bb22c8eaedf257ff06
Z01 P2m SharpSolution 115 1 fresh d70b82f2a036c8bd21914adf452d86045c2b986e239320b43e595e85a6a22ba7
Z02 B18 Complete32 69 20 modules 928845bb6837bd93aef26b940603fce5baf8206e2ca012c7726a10742ea2547b
Z02 B19 ShortSolution 101 28 modules 329d24d9e9eb096b5ba3a63e8df6b1cef1b0c7fe530737fa6555e72bd3454c1a
Z02 B20R2 LayersSolution 139 30 modules 5dece985dd25edfd714856925ca07718bdc83898879b9dd71069f8e955f931ec
Z02 B21 GeometrySolution 207 23 modules b4447cea44f564dff97536fe8d7e40c43ec389e96968470d11793a610b490c4d
Z02 B22 MissedSolution 141 15 modules a10e15b3b5825a09501b93232b447688d2d563595d28c2af63756c0cf55b1020
Z02 B23 RecoverySolution 219 23 modules fd422b0aaf193bc9315b52d7ff6940ed6e44e908a21506c69f24181ea1e19fb2
Z02 B24 RanksSolution 134 13 modules 3af70e797f0ca159a3150d31201ae2c70b0c498068011118e5bf38ab3b0578db
Z02 B26 Solution 102 3 modules 1fb4301ad044a483e603506dce4e98e259666c09f176135e2c8b4ccd51e9aec7
Z03 F1 Solution 15 5 modules e890bddbb101d61be4b433e7306e4575041bc7d8d32f1af147731cec63951cfc
Z03 F2 Hankel 17 1 modules 4fb9493e9a59f84e1055c8ac3aa19acae082bb4cf47e97812921d9e8c9c497f2
Z03 F3 OverRing 21 3 modules 02c9f9cf1b75cfa193136b966ef606b2e6aacd0b41528bd7e150cc6214f374dc
Z03 F4 Distribution 16 6 modules fba72832c71a6b86b9c2f002a3491ee5732bdbab44294ecc823f6fb393a769f6
Z03 F5 Aggregate 21 3 modules c0d8c77111effe553d463695b315c4670d6f23ac261d964b95ab68cb91332ed0
Z03 F6 SharpCount 27 5 modules b66d74e8ee4b48fc30855653ed9132567f2f9c556fa7948b49be3adf0bcdc326
Z04 T16 ProbeCount 18 4 modules 6d874cfc148204e76892a0878c0333fb3f2e65d36066bf4909723de00618b63a
Z04 T2 MultiSolution 5 3 fresh 88314854af8ae01d9d31ff769bbf64fa66f69f4f4df15af60535b5d3e011b27a
Z04 T21 BoundsSolution 13 4 modules 0cf9975e0da160374b37a7774bc7e75215503c2884473465f808255c397ba9a6
Z04 T3R Solution 9 6 fresh 5bf197b4d180bf779c34a8ff34624377fde2bbdeda3b7e047d8645ae18dc48a9
Z04 T4 Canonical 3 1 fresh 938ff15383d1b7b168e4c5fe33f27467d4889774921a831927aeb6e8c1842bfc
Z04 T5R CutoffSolution 5 2 fresh 7305c77c40dcd65f7a9cdb457b107857cc16c35c0bba145f215d5cc227e3c724
Z04 T6 PointSolution 7 4 modules 96d368ccc4404ef5a57da76accbf3859d7f8513f2ff58ef555873560036b8259
Z04 TRI33 Solution 36 3 fresh 2e23efe4657b70cf60aa51003c2eb53fbcba0b19616dfa0698b0ee49183d4d13
Z05 T10R Quartic 15 4 modules ab1e469eee23bfc71147467db434431cab12189116dc43d93467c26dee1ee779
Z05 T11 ExactPower 45 2 modules c1febd8e3ec31c9f1136c9c907ec7a6ca8079bdfa4adb028c65fdc5599ab237e
Z05 T13 Palette 10 4 modules bbf97f322208e1c4b83ff8d96b95897bd518624416360e3791e503022e8beb19
Z05 T14R Profiles 12 5 modules 0666f52c7946abb70684c8b32cd40176825736ffc39aa3fdb444b72dfcca44b5
Z05 T15 TwoStarts 13 5 modules c6b178a89cc32dd44195564a5676812f98e036947ec266aee71271757d42c3b4
Z05 T17 Boundaries 29 5 modules aa311822344a141a8cd5c5e77e1c17c3871587c5400d9af447ada1a9758fd7e6
Z05 T18R WidthTheorems 10 5 modules b5cf61f2b73b3079dc3d4fee679ecd1cb5598c6d698b2de988ea477f14939a2f
Z05 T19R3 LayerOrbit 16 3 modules 36de8ae85e138d7d2698891d43ae3fe3fe56447c672aefc1920e259cfc838eb3
Z05 T20 LayerAlgorithm 24 4 modules 9a1e3dea827ec0dcaee0ec27f6ef17a4b7c8f58ea350b040859ec1a334767f2a
Z05 T22 LayerSolution 28 7 modules 4e71edecc64f50eb2e8f8922f4517268bbe977dec1a532aeb50f4170363971d5
Z05 T7-U Solution 4 1 modules 9f4971aa71e8c84e4ef278de5d62c675622661100b11c856ef1c32f698d84cce
Z05 T7R FactorEqualityLower 1 3 modules 109e4279f7341758732376de251477c127649e9c32a8fec018517fde28d6c0d4
Z05 T8 LowerSolution 8 2 modules 5f2d1e8e7fd7d60ea814ddfcdf13f2377821f0d9ae963da3d6634f52f4ca0a75
Z05 T9 FactorOrder 13 3 modules 3b9c2e8f521a4213ea3663b314e7b7ad9dfce17db948aa531b09d7c1832f182c
Z06 B13 AllMinima 7 7 modules c13625079a762e2c99c72fd68042a986fe3f341cbd3e437fe6e2badd80e7f580
Z06 B14 Arity 7 3 modules 2700afbbc7676882c4484dde749255de4e7040e36fc5fa2d86a6fc28ecce1ca2
Z07 N1 Oscillation 8 5 modules 4f22971d2b19012b381108b4fecfdef9f3a6b247dcaac172abf9c765d78d53ad
Z08 B1 ExactSolution 86 1 fresh 7bf9d4b7ed814b725da03ee5d004f3b41a78d7d9109f50233490bcb81169d9c6
Z08 B12 ExactRange 12 2 modules 11c4a2630b664af5cc0a66d1ea3f5daaceaa6abf913fd94c45de71683d248bb9
Z08 B16 Distance42 20 5 modules 50181f32aa4ce6ad1fdf7d554244a31428a3d714695fa7e043f8e4048b89188e
Z08 B17 HeavySpectrum 11 3 modules 7523d37f4eef6ca410e356d162afe0afd1ef165760839442ca252162042c70ed
Z08 B6R TwistSolution 42 4 modules 3592bceb4c09a27ef5238944e47a8fb72e966ad4b6f98873de5a1d024468c369
Z08 B8R2 CentralSolution 6 6 modules 503dd434e47e063aa5a047d884f5382db78fbdaac5d891ce5cfab6cc6a9ad117
Z09 B25 Solution 44 2 modules ef698fbb10c7edc56cb6bf3d0f2ceed09286de0a97e58652198644ee28467b32
"""
TOOLCHAIN = "leanprover/lean4:v4.35.0"
LEAN_COMMIT = "eb6cafb7290e8bd5f2937522d8d804f58f02bafc"
STANDARD = {"propext", "Classical.choice", "Quot.sound"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inventory(files):
    rows = [hashlib.sha256(files[path]).hexdigest() + "  " + path + "\n"
            for path in sorted(files)]
    return hashlib.sha256("".join(rows).encode()).hexdigest()


def read_sources(root):
    """Accept a component from the release ZIP with its own Lake output directory."""
    require(root.is_dir() and not root.is_symlink(), "need a component directory")
    files = {}
    for item in root.iterdir():
        require(not item.is_symlink(), f"unexpected link: {item.name}")
        if item.name == ".lake":
            require(item.is_dir(), "invalid .lake")
            continue
        entries = list(item.iterdir()) if item.is_dir() else [item]
        require(entries and (not item.is_dir() or item.name == "Instances"),
                f"unexpected directory: {item.name}")
        for path in entries:
            info = path.lstat()
            require(stat.S_ISREG(info.st_mode) and info.st_size <= 4_000_000,
                    f"unexpected file: {path.name}")
            rel = path.relative_to(root).as_posix()
            require(re.fullmatch(r"[a-zA-Z0-9_./-]+", rel), f"unexpected path: {rel!r}")
            files[rel] = path.read_bytes()
    return files


def modules(files, root):
    """Resolve only the import syntax used in these pinned releases."""
    sources = {k[:-5].replace("/", "."): v.decode() for k, v in files.items()
               if k.endswith(".lean")}
    seen = set()
    order = []

    def visit(name):
        if name in seen:
            return
        seen.add(name)
        for line in sources[name].splitlines():
            match = re.match(r"^(?:public )?import (?:all )?(\S+)\s*$", line)
            if match:
                dep = match[1]
                if dep in sources:
                    visit(dep)
                else:
                    require(dep.split(".")[0] in {"Init", "Std", "Mathlib"}, dep)
        order.append(name)

    visit(root)
    return order


def plan(files):
    key = inventory(files)
    match = [row.split() for row in ROWS.splitlines() if row.endswith(" " + key)]
    require(len(match) == 1, "no exact match. Use the unmodified component from the attached ZIP")
    group, label, entry, count, targets, method, _ = match[0]
    spec = json.loads(files["comparator.json"])
    names = spec["theorem_names"]
    closure = modules(files, entry)
    require(files["lean-toolchain"].decode().strip() == TOOLCHAIN, "unexpected Lean version")
    require(spec["solution_module"] == entry and spec["challenge_module"] not in closure,
            "wrong entry or challenge on the proof side")
    require(len(closure) == int(count) and len(set(names)) == len(names) == int(targets)
            and set(spec["permitted_axioms"]) == STANDARD, "different comparison scope")
    return group, label, entry, method, closure, names


def command(args, **kwargs):
    out = subprocess.run(args, text=True, stdout=subprocess.PIPE, **kwargs)
    if out.returncode:
        print(out.stdout, file=sys.stderr)
        out.check_returncode()
    return out.stdout.strip()


def audit(text, names):
    pending = set(names)
    for line in text.splitlines():
        match = re.fullmatch(r"'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])", line)
        require(match and match[1] in pending, f"unexpected audit line: {line!r}")
        axioms = set(match[2].split(", ")) if match[2] else set()
        require(axioms <= STANDARD, f"unexpected axiom for {match[1]}")
        pending.remove(match[1])
    require(not pending, f"missing audit results: {sorted(pending)}")


def replay(root, entry, method, closure, names):
    require(Path.cwd() == root.resolve(), "run --check from the component with lake env")
    lib = Path.cwd() / ".lake/build/lib/lean"
    paths = os.environ.get("LEAN_PATH", "").split(os.pathsep)
    require(all(paths), "empty or missing LEAN_PATH")
    entries = [Path(p).resolve() for p in paths]
    require(lib in entries and lib.resolve() == lib, "missing Lake build path")
    prefix = Path(command(["lean", "--print-prefix"])).resolve()
    lean = prefix / "bin/lean"
    checker = prefix / "bin/leanchecker"
    version = command([lean, "--version"])
    require("version 4.35.0," in version and LEAN_COMMIT in version, "wrong Lean toolchain")
    print(version, flush=True)
    if prefix / "lib/lean" not in entries:
        entries.append(prefix / "lib/lean")
    for name in closure:
        obj = name.replace(".", "/") + ".olean"
        hits = [base / obj for base in entries if (base / obj).is_file()]
        require(hits == [lib / obj] and hits[0].resolve() == hits[0] and hits[0].stat().st_size,
                f"missing or shadowed module: {name}")
    if method == "fresh":
        result = command([checker, "--fresh", "--verbose", entry])
        require(result == f"replaying {entry} with --fresh", f"unexpected replay log: {result}")
        print(result, flush=True)
    else:
        require(method == "modules", "unknown replay method")
        for name in closure:
            result = command([checker, "--verbose", name])
            require(result == f"replaying {name}", f"unexpected replay log: {result}")
            print(result, flush=True)
    # Ask about the named declarations as exported by the solution alone.
    source = f"import {entry}\n" + "".join(f"#print axioms {name}\n" for name in names)
    text = command([lean, "--stdin"], input=source)
    print(text, flush=True)
    audit(text, names)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", default=Path("."))
    parser.add_argument("--check", action="store_true", help="use an existing trusted build")
    args = parser.parse_args()
    require(sys.flags.isolated, "invoke Python with -IB")
    files = read_sources(args.directory)
    group, label, entry, method, closure, names = plan(files)
    print(f"{group} {label} | {entry} | local modules={len(closure)} | "
          f"targets={len(names)} | {method}")
    if not args.check:
        print("Source inventory matched. No build or replay performed.")
        print("Modules:", " ".join(closure))
        print("Targets:", " ".join(names))
        print("Build from the component directory:", "lake build", entry)
        return
    replay(args.directory, entry, method, closure, names)
    require(read_sources(args.directory) == files, "source changed during replay")
    print(f"Replay and axiom checks passed for {label}. Targets checked: {len(names)}.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Check stopped: {exc}")
