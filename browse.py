#!/usr/bin/env python3
"""Build one self-contained HTML file from selected, pinned Lean source releases.

Use a trusted index checkout and Python 3.11+. Run with -IB. This checks
source bytes and declaration locations. It never extracts or runs ZIP entries.
SPDX-License-Identifier: MIT
"""
import argparse
from base64 import b64encode
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from runpy import run_path
from types import SimpleNamespace
from zipfile import BadZipFile, ZipFile

HERE = Path(__file__).resolve().parent
CODES = tuple(f"Z{i:02d}" for i in range(1, 10)) + ("M01", "M02")
TEMPLATE = "browse.html.in"


def require(test, message):
    if not test:
        raise ValueError(message)


def catalogue():
    # -I omits the script directory from sys.path. Load only the two trusted
    # index programs by their exact paths, never from the archive directory.
    checker = HERE / "check.py"
    require(checker.is_file() and not checker.is_symlink(), "expected a regular check.py")
    check = SimpleNamespace(**run_path(str(checker)))
    releases, targets = check.catalogue()

    # Bind the text actually embedded in the page to the verified inventory.
    lines = check.local(HERE / "SHA256SUMS").splitlines(keepends=True)
    pinned = b"".join(line for line in lines if not line.endswith(b"  check.py\n"))
    require(check.digest(pinned) == check.INVENTORY, "wrong index inventory")
    pins = {}
    for line in pinned.decode().splitlines():
        digest, name = line.split("  ", 1)
        pins[name] = digest
    for name in ("browse.py", "locate.py", TEMPLATE, "LICENSE", "CREDITS.md"):
        require(name in pins, f"missing index entry: {name}")
    locate = SimpleNamespace(**run_path(str(HERE / "locate.py")))

    def text(name):
        return locate.checked(HERE / name, pins[name], 8 << 20).decode("utf-8")

    return check, locate, releases, targets, text


def sources(archive, prefix, components, files, docs):
    """Keep module paths scoped to one project and share byte-identical text."""
    for component in components:
        require(component not in files, f"duplicate component: {component}")
        files[component] = {}
    for name in sorted(archive.namelist()):
        if not name.endswith(".lean"):
            continue
        owners = [c for c in components if name.startswith(prefix + c + "/")]
        require(len(owners) == 1, "unassigned or ambiguous source file")
        key = owners[0]
        path = name.removeprefix(prefix + key + "/")
        require(re.fullmatch(r"[a-zA-Z0-9_./-]+", path)
                and not {"", ".", ".."}.intersection(path.split("/"))
                and path not in files[key], f"invalid source path in {key}")
        data = archive.read(name)
        digest = sha256(data).hexdigest()
        if digest not in docs:
            docs[digest] = data.decode("utf-8")
        files[key][path] = digest


def link(item, root, files, docs):
    """Resolve both anchors using the same declaration convention as locate.py."""
    for side in ("challenge", "proof"):
        src = item[side]
        name = src["member"]
        path = name.removeprefix(root)
        require(name.startswith(root) and path in files, "wrong source member")
        lines = docs[files[path]].splitlines()
        require(1 <= src["line"] <= len(lines), "source line out of range")
        words = lines[src["line"] - 1].strip().removeprefix("public ").split()
        require(len(words) >= 2 and words[0] == "theorem"
                and ("." + item["name"]).endswith("." + words[1]),
                "declaration anchor mismatch")
        src["path"] = path


def collect(directory, chosen):
    check, locate, releases, targets, text = catalogue()
    items = [r for r in locate.records() if r["collection"] in chosen]
    groups, files, docs = {}, {}, {}
    for code in chosen:
        release, components = releases[code], targets[code]
        tag = release["tag"]
        path = directory / (tag + ".zip")
        expected = release["assets"][path.name]["sha256"]
        # Check the full manifest, metadata and comparator lists. Recheck the
        # exact in-memory bytes used below before opening them as a ZIP.
        check.check_zip(path, code, release, components)
        raw = locate.checked(path, expected, 8 << 20)
        prefix = tag + "/components/"
        with ZipFile(BytesIO(raw)) as archive:
            index = "CATALOG.json" if code.startswith("Z") else "CONTENTS.json"
            meta = json.loads(archive.read(tag + "/" + index))
            groups[code] = dict(title=meta["title"],
                                license=archive.read(tag + "/LICENSE").decode("utf-8"),
                                credits=archive.read(tag + "/CREDITS.md").decode("utf-8"))
            sources(archive, prefix, components, files, docs)
            pending = {(c, name) for c, names in components.items() for name in names}
            for item in items:
                if item["collection"] != code:
                    continue
                c, name = item["component"], item["name"]
                require((c, name) in pending and item["sha256"] == expected
                        and item["commit"] == release["commit"] and item["tag"] == tag,
                        f"inconsistent record in {code}")
                pending.remove((c, name))
                root = prefix + c + "/"
                config = item["config"].rsplit("/", 1)[1]
                require(name in json.loads(archive.read(root + config))["theorem_names"],
                        f"target absent from comparison in {c}")
                link(item, root, files[c], docs)
            require(not pending, f"missing records in {code}")
    data = dict(items=items, groups=groups, files=files, docs=docs,
                license=text("LICENSE"), credits=text("CREDITS.md"))
    return text(TEMPLATE), data


def render(template, data):
    # HTML parsers normalize CR and CRLF before enforcing inline CSP hashes.
    page = template.replace("\r\n", "\n").replace("\r", "\n")
    marks = ("@DATA@", "@STYLE_HASH@", "@SCRIPT_HASH@")
    require(all(page.count(mark) == 1 for mark in marks), "wrong template markers")
    require(re.search(r'<script type="application/json" id="data">\s*@DATA@\s*</script>', page),
            "wrong data element")
    hashes = {}
    for tag, mark, count in (("style", marks[1], 1), ("script", marks[2], 2)):
        starts = re.findall(rf"<{tag}(?=[\s>/])", page, re.IGNORECASE)
        blocks = re.findall(f"<{tag}>(.*?)</{tag}>", page, re.DOTALL)
        require(len(starts) == count and len(blocks) == 1 and blocks[0].strip()
                and not any(token in blocks[0] for token in marks), f"wrong {tag} element")
        digest = sha256(blocks[0].encode("utf-8")).digest()
        hashes[mark] = b64encode(digest).decode("ascii")
    for mark, value in hashes.items():
        page = page.replace(mark, value)
    # A JSON string containing a closing script tag must stay inside the data
    # element. Substitute last so source text can never become a template token.
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    for char in "<>&\u2028\u2029":
        payload = payload.replace(char, f"\\u{ord(char):04x}")
    return page.replace(marks[0], payload).encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--archives", required=True, type=Path, action="append", metavar="DIR",
                        help="directory containing the named release ZIPs")
    parser.add_argument("--only", action="extend", nargs="+", choices=CODES, metavar="ID",
                        help="limit to selected collections, e.g. --only Z03 Z01")
    parser.add_argument("--output", required=True, type=Path, action="append", metavar="PATH.html",
                        help="new HTML file, never overwritten")
    args = parser.parse_args()
    if len(args.archives) != 1 or len(args.output) != 1:
        parser.error("specify --archives and --output exactly once")
    chosen = args.only or CODES
    if len(set(chosen)) != len(chosen):
        parser.error("duplicate --only ID")
    try:
        template, data = collect(args.archives[0], chosen)
        page = render(template, data)
        with args.output[0].open("xb") as stream:
            stream.write(page)
    except FileExistsError:
        parser.error("output already exists")
    except (ValueError, KeyError, OSError, BadZipFile) as err:
        parser.error(str(err))
    paths = sum(map(len, data["files"].values()))

    def count(n, label):
        return f"{n} {label}" + ("" if n == 1 else "s")

    print(f"Built {count(len(data['groups']), 'collection')}, {count(len(data['files']), 'project')}, "
          f"{count(len(data['items']), 'comparison target')} and {count(paths, 'Lean file path')}.")
    print("Only source files and index records were checked. Lean was not run.")


if __name__ == "__main__":
    main()
