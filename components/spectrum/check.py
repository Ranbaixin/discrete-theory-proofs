"""Finite checks for Dimension spectra and MacWilliams feasibility.

Run with Python 3.10 or later, without -O. No input files or dependencies.
OpenAI Codex developed this companion alongside the mathematical manuscript.
"""

from collections import Counter
from hashlib import sha256
from math import comb

if not __debug__:
    raise SystemExit("Run without -O so that the checks are active.")


def quotient(a, b):
    q, r = divmod(a, b)
    assert r == 0
    return q


def weights(t):
    n = t * (t - 1)
    return (0, (n - t) // 2, n // 2, (n + t) // 2)


def frequencies(t, k):
    size = 1 << k
    a = quotient((t - 1) * (size // t - t), 2)
    b = size // t + t * (t - 2)
    c = a + t - 1
    return (1, a, b, c)


def remainder(a, b):
    """Division of binary polynomials coded by bit masks."""
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def field(u):
    """First irreducible monic modulus of degree u, by trial division."""
    t = 1 << u
    poly = next(f for f in range(t + 1, 2 * t, 2)
                if all(remainder(f, g) for g in range(2, 2 << (u // 2))))
    table = []
    for x in range(t):
        row = []
        for y in range(t):
            product = 0
            for bit in range(u):
                if (y >> bit) & 1:
                    product ^= x << bit
            row.append(remainder(product, poly))
        if x:
            assert sorted(row) == list(range(t))
        table.append(row)
    return poly, table


def enumerate_codes(u):
    """Generate (x,y,xy) and enumerate all messages once in binary Gray order.

    Bit coordinates on E run over a basis of its dual. By nondegeneracy these
    are L(a_i x) for a basis (a_i). Thus keeping the first r bits of xy
    restricts the last parameter to an r-dimensional subspace.
    """
    t = 1 << u
    n = t * (t - 1)
    poly, mult = field(u)
    columns = [x | (y << u) | (mult[x][y] << (2 * u))
               for x in range(1, t) for y in range(t)]
    # The shortest prefix already separates the sites.
    prefix = {v & (t * t - 1) for v in columns}
    assert len(prefix) == n and 0 not in prefix
    rows = []
    for j in range(3 * u):
        bits = bytearray((n + 7) // 8)
        for i, v in enumerate(columns):
            if (v >> j) & 1:
                bits[i // 8] |= 1 << (i % 8)
        rows.append(int.from_bytes(bits, "little"))
    word = 0
    histogram = Counter([0])
    checked = 0
    for step in range(1, t**3):
        word ^= rows[(step & -step).bit_length() - 1]
        histogram[word.bit_count()] += 1
        if (step & (step + 1)) == 0 and step.bit_length() >= 2 * u:
            k = step.bit_length()
            # A single zero also certifies injectivity of this prefix map.
            assert histogram == Counter(dict(zip(weights(t), frequencies(t, k))))
            checked += 1
    assert checked == u + 1
    # Two input messages supporting the unrestricted lower endpoint.
    # With b=1, c=1 the first word evaluates y + xy at the low bit.
    first = rows[u] ^ rows[2 * u]
    # Choose a binary functional on x that is 1 at x=1+beta.
    # beta here denotes the field element realizing bit 1 on y relative
    # to the functional reading bit 0. Search over a basis for that choice.
    second = next(rows[j] ^ rows[u + 1] for j in range(u)
                  if (first ^ rows[j] ^ rows[u + 1]).bit_count() == t*t//2)
    assert [0, first.bit_count(), second.bit_count(),
            (first ^ second).bit_count()] == list(weights(t))
    return poly


def direct(n, i, j):
    """Coefficient by the ordinary binomial theorem."""
    return sum((-1)**s * comb(i, s) * comb(n-i, j-s)
               for s in range(max(0, j-n+i), min(j, i) + 1))


def column(n, i):
    """Unnormalized Krawtchouk coefficients, with independent spot checks."""
    x, prev, current = n - 2*i, 0, 1
    for j in range(n + 1):
        if n <= 240 or min(j, n-j) <= 8:
            assert current == direct(n, i, j)
        yield current
        prev, current = current, quotient(x*current - (n-j+1)*prev, j+1)
    assert current == 0


def formal(u):
    t = 1 << u
    n = t * (t - 1)
    indices = weights(t)
    cases = []
    for k in range(2*u, 4*u-1):
        size = 1 << k
        A = frequencies(t, k)
        assert sum(A) == size and min(A) >= 0
        assert (A[1] == 0) == (k == 2*u)
        assert sum(a*(n-2*i) for a, i in zip(A, indices)) == 0
        assert sum(a*(n-2*i)**2 for a, i in zip(A, indices)) == size*n
        assert all(A[i] > 0 for i in (0, 2, 3))
        cases.append((k, A, dict(zip(indices, A))))
    sums = [0]*len(cases)
    digest = sha256()
    for j, (x, y, z, w) in enumerate(zip(*(column(n, i) for i in indices))):
        assert y == (-w if j % 2 else w)
        for pos, (k, (_, a, b, c), support) in enumerate(cases):
            size = 1 << k
            dual = quotient(x + a*y + b*z + c*w, size)
            assert dual >= support.get(j, 0)
            assert (dual == 0) == (j in (1, 2, n-2, n-1))
            if j in (0, n):
                assert dual == 1
            if j == 3:
                assert 6*size*dual == n*(n*n-t*t)
            if j == 4:
                assert 24*size*dual == n*n*(n*n-t*t) + size*(n*t-4*comb(n, 2))
                if k == 3*u+1:
                    critical = (a, b, c, dual)
            sums[pos] += dual
            digest.update(dual.to_bytes((n+8)//8, "big"))
        if j == 4:
            # First k above the projective formal interval.
            k = 4*u-1
            _, a, b, c = frequencies(t, k)
            assert quotient(x+a*y+b*z+c*w, 1 << k) == -n*(t-2)//8
    assert j == n and sums == [1 << (n-k) for k, _, _ in cases]
    return len(cases), (n+1)*len(cases), critical, digest.hexdigest()


def pairs(u, critical):
    """All p for which the middle frequency can be nonnegative."""
    t = 1 << u
    n, size, h = t*(t-1), 2*t**3, t//4 - 1
    M = comb(n, 2)
    a, b, c, B4 = critical
    assert a == n*(2*t-1)//2 and b == 3*t*t-2*t and c == a+t-1
    for p in range(1 + b//(4*t)):
        Q = quotient(n**4 + t*t*(size*(n+2*p)-n*n)
                     - size*(n+2*p)**2, 4*size)
        S = Q - (2*h+1)*(M-p) + h*(h+1)*(size-1)
        assert 16*S == -t*(2*t*t+13*t-12)-8*p*(t-1)*(t-2)-16*p*p < 0
        if p == 0:
            assert Q == M + 6*B4
            initial = S
        odd_count = b - 4*t*p
        assert 0 < odd_count < 3*t*t and odd_count != 2*t*t
        difference = 4*t*t - odd_count
        assert difference > 0 and difference & (difference-1)
    return initial


def main():
    totals = [0, 0, 0]
    print("u n modulus k a b c B3 B4 S SHA256-of-all-B")
    for u in range(3, 8):
        t = 1 << u
        n = t*(t-1)
        modulus = enumerate_codes(u)
        count, entries, critical, digest = formal(u)
        S = pairs(u, critical)
        a, b, c, B4 = critical
        print(u, n, hex(modulus), 3*u+1, a, b, c, n*(t-2)//12, B4, S, digest)
        totals[0] += t**3
        totals[1] += count
        totals[2] += entries
    assert totals == [2396672, 45, 266613]
    print("words, projective distributions, dual coefficients", *totals)


if __name__ == "__main__":
    main()

