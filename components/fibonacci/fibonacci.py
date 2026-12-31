"""Finite replay of the Fibonacci shift count and its two sample blocks."""
import argparse
from copy import deepcopy
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

BLOCKS = "da4dfb05d41feb3003262b17da7b521fd86ac76841007c031e5f6010ef8f5c16"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def value(w):
    """The rightmost digit has weight F_2. Read words here in display order."""
    require(set(w) <= {"0", "1"} and "11" not in w, "illegal shift")
    a, b, s = 1, 2, 0
    for bit in reversed(w):
        s += (bit == "1") * a
        a, b = b, a+b
    return s


def count(s):
    """Evaluate F1 by greedy expansion of the deficit."""
    if s in (0, 1):
        return 2+s
    fib = [0, 1, 1]
    while fib[-1] <= s:
        fib.append(fib[-2] + fib[-1])
    k = len(fib)-3
    d = fib[k+2]-1-s
    least = k
    for i in range(k, 1, -1):
        if fib[i] <= d:
            least = i
            d -= fib[i]
    require(d == 0, "unexpanded deficit")
    return k + least


def six(w):
    z, c, d, t, r, y = 1, 0, 0, 0, 0, 0
    for bit in w:
        if bit == "0":
            z, c, d, t, r, y = z, d, c, t+c+d, 2*d, r+c
        else:
            z, c, d, t, r, y = 0, z+c+d, 0, t+c+d+z, z+2*c+d+y, z
    return 2*z + t + r + y


def nine(w):
    z, l, e, o, r, x, y, u, v = 1, 0, 0, 0, 0, 0, 0, 0, 0
    for bit in w:
        if bit == "0":
            z, l, e, o, r, x, y, u, v = (
                z, 0, o, e+r+l, 0, x+o+e+u+r+2*l, 3*e+v+r+2*l, 0, 0)
        else:
            z, l, e, o, r, x, y, u, v = 0, z, 0, 0, o+e, 0, 0, x+o+e, y+o+2*e
    return 2*z + 3*l + 2*e + x + y + u + v


def minors(table):
    """Bareiss elimination on these blocks, whose leading minors are nonzero."""
    a = deepcopy(table)
    previous = 1
    for k in range(len(a)):
        pivot = a[k][k]
        require(pivot != 0, "zero leading minor")
        yield pivot
        tail = range(k+1, len(a))
        for i in tail:
            for j in tail:
                num = pivot*a[i][j] - a[i][k]*a[k][j]
                a[i][j], rem = divmod(num, previous)
                require(rem == 0, "inexact elimination")
        previous = pivot


def block(n, obj):
    words = obj["prefix"], obj["suffix"]
    for side in words:
        require(len(side) == n == len(set(side)), "word count")
        for w in side:
            value(w)
    a, inv = obj["table"], obj["inverse"]
    for mat in (a, inv):
        require(len(mat) == n and all(len(row) == n for row in mat), "shape")
        require(all(type(x) is int for row in mat for x in row), "entry type")
    for i, p in enumerate(words[0]):
        for j, q in enumerate(words[1]):
            w = p + q
            if n == 6:
                expected = count(value(w))  # Requires legality on all 36 entries.
            else:
                expected = 0 if "11" in w else count(value(w))
            require(a[i][j] == expected == (six if n == 6 else nine)(w), "entry")
            require(sum(a[i][k]*inv[k][j] for k in range(n)) == int(i == j),
                    "right inverse")
    lead = list(minors(a))
    require(abs(lead[-1]) == 1, "determinant")
    return lead


def exhaustive():
    legal = illegal = 0
    distinct = set()
    for size in range(13):
        for bits in product("01", repeat=size):
            w = "".join(bits)
            if "11" in w:
                illegal += 1
                require(nine(w) == 0, "zero extension")
            else:
                legal += 1
                s = value(w)
                distinct.add(s)
                require(count(s) == six(w) == nine(w), "legal input")
    require(distinct == set(range(377)), "shift range")
    require(six("11") == 5 and nine("11") == 0, "extension distinction")
    print(f"{legal} legal words, {illegal} illegal words, shifts 0 through 376")
    print("Input 11 gives 5 with six coordinates and 0 with nine.")


def controls(samples):
    rejected = 0
    for n in (6, 9):
        for name in ("table", "inverse", "prefix", "suffix"):
            obj = deepcopy(samples[str(n)])
            if name in ("table", "inverse"):
                obj[name][0][0] += 1
            else:
                obj[name][0] = "11"
            try:
                block(n, obj)
            except ValueError:
                rejected += 1
            else:
                raise RuntimeError(f"missed error in {n} {name}")
    print(f"{rejected} damaged blocks rejected.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="also test altered data in memory")
    args = parser.parse_args()
    data = Path(__file__).with_name("blocks.json").read_bytes()
    require(sha256(data).hexdigest() == BLOCKS, "blocks.json hash")
    samples = json.loads(data)
    exhaustive()
    for n in (6, 9):
        print(f"H{n} leading minors", *block(n, samples[str(n)]))
    if args.self_test:
        controls(samples)
