"""Locate the exact printed Tribonacci inputs of S8 without relying on pagination.

Run python3 -IB tribonacci_tables.py SOURCE.tex on a local file. Only the
selected blocks are compared. No TeX, network calls or plugins are used.
"""

import argparse
import hashlib
import json
from pathlib import Path

REFERENCE = "d328facd597b54b810f1355b72fbb33d85945ed67f55eef54c03c73677e13f8e"
LIMIT = 2 * 1024 * 1024

# Label, number of rows, SHA-256 of the first line and of the LF-joined
# block, with the delimiters between lines and no final line ending.
BLOCKS = (
    ("middle", 6,
     "428004c3ae45499b2f76e3c8c50d7516ff2964d491e5b218037de106a88f3360",
     "e084d1dc458ee3b1eb3d4ceae847f2826a069684f12169b721b181663bb7a0f0"),
    ("residues", 2,
     "e773245b9dc49cae15c3a4e677050832beca661119fbdf8e0bf3e9846095a441",
     "21494db1bb38603e032e50fb1bd1fb95c564380f2b9f9c3f61a9ab2feffa6e20"),
    ("curvature", 1,
     "cf6f506ffe586cf133fda07f2faa65b32ac013fc263305d1a97650790b98bf59",
     "cf6f506ffe586cf133fda07f2faa65b32ac013fc263305d1a97650790b98bf59"),
    ("axis", 2,
     "331d3dea31aa4b8fb4fe802a6bc75fee3b03c33fbc9c11cd7dfb6d857797cccf",
     "6fea36cb812e12dc22b902124ed0d7ec753a3945810e4670ad4f109af9118139"),
    ("discs", 6,
     "15e371824a8181a40014ac1bb07158afa108477a5aecec7e1cabfa1811efc2a7",
     "8cfe39ad1e304b88e46155e6ca812d9cce5ed64c64515737cc5951526363e74d"),
    ("presentation", 30,
     "4dee3d0d4c33621ddde980d0343a241700c6ff6523014c28ee6645c7bd70b3c3",
     "6221b0301e6e1867145733a9f4848f88c92db7b50b7eb4b5bdd5f212c5815ca4"),
    ("polynomial", 1,
     "a5eb34da7b2585150a453737bb5f95b18452abe842aa140b6551b83287f8335c",
     "a5eb34da7b2585150a453737bb5f95b18452abe842aa140b6551b83287f8335c"),
    ("edges", 1,
     "9da77808d3d45acfd8195be27b87dccb38c0c282aa7a7b2451a207d968ba3e37",
     "9da77808d3d45acfd8195be27b87dccb38c0c282aa7a7b2451a207d968ba3e37"),
    ("support", 1,
     "50902b7374cbcd0f4235b038bddec99eb3c008794e3b19b0257f11d1510b1145",
     "50902b7374cbcd0f4235b038bddec99eb3c008794e3b19b0257f11d1510b1145"),
    ("minors", 6,
     "485aafb39baccc695408849c0faf86cefacaaa0e3517fac00d1524b2644e5bf2",
     "b5276141ebe917522d8b479e07b4a17990019a09bb2f9f6f9d726fa44ad7d87b"),
)

def digest(data):
    return hashlib.sha256(data).hexdigest()


def locate(data):
    if not data or len(data) > LIMIT or b"\0" in data:
        raise ValueError("expected a nonempty TeX file of at most 2 MiB")
    lines = data.replace(b"\r\n", b"\n").split(b"\n")
    by_hash = {}
    for number, line in enumerate(lines):
        by_hash.setdefault(digest(line), []).append(number)
    positions = {}
    end = 0
    for label, count, first, whole in BLOCKS:
        starts = by_hash.get(first, [])
        if len(starts) != 1:
            raise ValueError(f"{label} needs one exact start line")
        start = starts[0]
        if start < end:
            raise ValueError(f"{label} out of order")
        end = start + count
        block = lines[start:end]
        if len(block) != count or digest(b"\n".join(block)) != whole:
            raise ValueError(f"{label} differs from the reference")
        if any(len(by_hash[digest(line)]) != 1 for line in block):
            raise ValueError(f"{label} has a repeated line")
        positions[label] = [start + 1, end]
    return {"lines": positions, "rows": sum(b[1] for b in BLOCKS),
            "exact_reference_file": digest(data) == REFERENCE}


def test(data):
    if digest(data) != REFERENCE:
        raise ValueError("self-test needs the exact published v3 source")
    expected = locate(data)
    if expected["rows"] != 56 or len(expected["lines"]) != 10:
        raise RuntimeError("reference inventory changed")
    rows = data.splitlines()
    relocated = locate(b"\r\n" + b"\r\n".join(rows))
    if relocated["exact_reference_file"] or any(
        relocated["lines"][key] != [i + 1, j + 1]
        for key, (i, j) in expected["lines"].items()
    ):
        raise RuntimeError("relocation check failed")

    def reject(candidate):
        try:
            locate(b"\n".join(candidate))
        except ValueError:
            return
        raise RuntimeError("damaged input accepted")

    mutations = 0
    for start, end in expected["lines"].values():
        for n in range(start - 1, end):
            row = bytearray(rows[n])
            i = next(k for k, value in enumerate(row) if 48 <= value <= 57)
            row[i] = 49 if row[i] == 48 else 48
            reject(rows[:n] + [bytes(row)] + rows[n + 1:])
            mutations += 1
        reject(rows[:start - 1] + rows[end:])
        reject(rows + rows[start - 1:end])
    reject(rows[::-1])
    a, b = expected["lines"]["middle"]
    reject(rows[:a - 1] + rows[b:] + rows[a - 1:b])
    return {"digit_changes_rejected": mutations, "block_omissions_rejected": 10,
            "duplicate_blocks_rejected": 10, "reorderings_rejected": 2,
            "relocation_with_crlf": True}


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("tex", type=Path)
    args.add_argument("--self-test", action="store_true")
    options = args.parse_args()
    try:
        if not options.tex.is_file():
            raise ValueError("expected a regular file")
        with options.tex.open("rb") as source:
            data = source.read(LIMIT + 1)
        result = (test if options.self_test else locate)(data)
    except OSError:
        args.error("input could not be read")
    except ValueError as error:
        args.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
