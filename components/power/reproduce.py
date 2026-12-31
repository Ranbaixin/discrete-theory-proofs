"""Reproduce each finite certificate without changing the reference files."""
from hashlib import sha256
from pathlib import Path
import argparse
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

# Original inputs and outputs, preserved byte for byte.
ORIGINAL = {
    "exact_power.py": "9e0129ba9ee01dd68a7c1357a3366af1253153121163607307a897f982635f1c",
    "certificate.json": "ad255bbb09bd69d783b5147c44bade6c65a7b5630e60b1bbe6607e9c9f970519",
    "matrices.json": "9e4b74d38062f7697676197e3d479554ea12e54cc40d2bd3d5638a941e065ed3",
    "direct_power.py": "4f07f6e9b6a5e57aa51c92b6901275ffe0c1589725756f9b8f06d11fbfdbbaf9",
    "direct_power.json": "5eba9c80d52c31ed73f922cb76e6180f1e9d49a07d3ed64ca747e2d1e459b51c",
}


def check(program, expected, *options):
    command = [sys.executable, "-IB", str(ROOT/program), *options]
    output = subprocess.check_output(command, cwd=ROOT)
    if output.replace(b"\r\n", b"\n") != (ROOT/expected).read_bytes():
        raise SystemExit(f"Output mismatch for {expected}")
    print(f"OK  {' '.join((program, *options))} -> {expected}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true",
                        help="omit the additional small-period enumeration")
    args = parser.parse_args()
    for name, expected in ORIGINAL.items():
        if sha256((ROOT/name).read_bytes()).hexdigest() != expected:
            raise SystemExit(f"Reference hash mismatch for {name}")
    print("OK  five original SHA-256 digests", flush=True)
    check("exact_power.py", "certificate.json")
    check("exact_power.py", "matrices.json", "--matrices")
    check("verify_power.py", "verified.json")
    if not args.quick:
        check("direct_power.py", "direct_power.json")


if __name__ == "__main__":
    main()
