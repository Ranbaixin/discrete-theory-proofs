"""Large probes by direct marker lists, independent of the state partition.

Execute with python3 -IB probes.py. No dependency on other files.
"""
from collections import Counter
from math import gcd
import json
from random import Random

if not __debug__:
    raise SystemExit("Enable assertions.")


def marker_list(p,a,n):
    # The complete list of offsets of multiples of p in [a,a+n) is
    # determined by the first offset, the number of terms and the step p.
    u = (-a) % p
    return None if u>=n else (u,1+(n-1-u)//p)


def compare(p,a,b,n,Q,x,y,z):
    assert 0<=min(x,y,z) and max(x,y,z)<Q
    return marker_list(p,Q*a+x,Q*n+z)==marker_list(p,Q*b+y,Q*n+z)


def probe(k,m,s,t,A,B,g_or_c,mode,stats):
    assert gcd(m,k)==1 and 1<=t<s and t<=min(A,B)<=max(A,B)<s
    H = k**s
    p = m*H
    c = m*k**g_or_c if mode=="power" else g_or_c
    a = m*k**A
    n = m*k**(t-1)+c
    b = m*k**B-n
    assert 0<b<p and 0<a<p and m*k**(t-1)<n<m*k**t
    high = H
    while high<p:
        high *= k
    chosen = (high*(b-a))%p
    assert compare(p,a,b,n,high,chosen,0,0)
    assert not compare(p,a,b,n,high,(chosen+1)%p,0,0)
    assert chosen==(-high*c)%p
    if mode=="power":
        assert not chosen
        stats["top_power"] += int(g_or_c==t-1)
    else:
        assert chosen
    first = None
    last = None
    fail_a,fail_b = [],[]
    scale = H
    for j in range(s):
        v = compare(p,a,b,n,scale,1,0,0)
        if v and first is None:
            first = j
        zeros = compare(p,a,b,n,scale,0,0,0)
        ones = compare(p,a,b,n,scale,1,1,0)
        if j<t:
            assert not v
            assert zeros==ones
            if zeros:
                last = j
        else:
            if not zeros:
                fail_a.append(j)
            if not ones:
                fail_b.append(j)
        scale //= k
    assert first == t
    assert last == (g_or_c if mode=="power" else None)
    assert fail_a==list(range(t,A+1))
    assert fail_b==list(range(t,B+1))
    stats["probe_comparisons"] += 3*s+2
    stats["witnesses"] += 1
    stats["largest_period_bits"] = max(stats["largest_period_bits"],p.bit_length())


def exercise_witnesses():
    rng = Random(816)
    stats = Counter()
    for k in (2,3,4,5,6,8,9,10,12,25,36,60,127,210,1000):
        for m in (1,2,5,7,10,25,101,2**31-1):
            if gcd(m,k)!=1:
                continue
            for s in (2,3,5,11,19,41):
                stats["parameter_sets"] += 1
                triples = {(1,1,1),(1,s-1,s-1),(s-1,s-1,s-1)}
                t = rng.randrange(1,s)
                triples.add((t,rng.randrange(t,s),rng.randrange(t,s)))
                for t,A,B in sorted(triples):
                    if m>1:
                        for c in sorted({1,m-1,rng.randrange(1,m)}):
                            probe(k,m,s,t,A,B,c,"residue",stats)
                    stop = t-1+int(k>2)
                    if stop>0:
                        for g in sorted({0,stop-1,rng.randrange(stop)}):
                            probe(k,m,s,t,A,B,g,"power",stats)
    return stats


def powers(k,limit):
    q = 1
    while q<limit:
        yield q
        q *= k


def large_checks():
    # Verify the cardinality bounds numerically across multiple regimes.
    stats = Counter()
    for k in (2,3,4,6,8,9,10,12,25,36,60,127,210,1000):
        for m in (1,2,3,4,5,9,11,16,25,49,97,257,1009,2**31-1,2**89-1):
            if gcd(k,m)!=1:
                continue
            h = sum(1 for R in powers(k,m) if R>1)
            assert h**3<=4*m
            for s in (*range(19),32,62,100,257):
                M = m*k**s
                F = m*m+m*s**3+s**4
                cap = ((m+2*s)**2 +
                       (m+s)*(1+sum((6+7*j)**2 for j in range(s+1))) +
                       24*m*m + 3*h*(m+s)*(3*s+4)**2)
                assert cap<=512*F
                T = (s-1)*s*(2*s-1)//6
                U = (s-1)**2*s*(s-2)//12
                assert 32*(s+U)-s**3-s**4 == 5*s*(s+1)*(s-4)**2//3
                assert (m-1+(k>2))*T+U == sum(
                    (m+t-2+(k>2))*(s-t)**2 for t in range(1,s))
                if M>=3:
                    lower = m*m + m+s + (m-1+(k>2))*T+U
                    assert 32*(lower-m*m) >= m*s**3+s**4
                if M>=2:
                    q = 1
                    while 5*q<M:
                        q *= k
                    candidates = ((M+q-1)//q)*M**2+M+12*M*((q-1)//(k-1))
                    assert candidates<8*M*M
                stats["triples"] += 1
                stats["largest_period_bits"] = max(stats["largest_period_bits"],M.bit_length())
    return stats


def boundaries():
    # Ternary Q=3 sees the next multiple, unlike binary Q=2.
    assert compare(9,1,0,0,3,2,1,2)
    assert not compare(9,2,0,0,3,2,1,2)
    # The extra power choice would collide with saturation in base two.
    assert not compare(4,2,0,2,2,1,0,0)
    # In base four the final coefficient -2 is nonzero mod 4 but is not a unit.
    assert compare(16,4,2,2,4,1,0,0)
    assert (-2)%4 and gcd(-2,4)>1
    # The odd-input-base parity case. Simultaneously flip both positions.
    checked = 0
    for k in (3,5,7,9):
        for x in range(k):
            for y in range(k):
                for z in range(k):
                    for a in (0,1):
                        for b in (0,1):
                            assert compare(2,a,b,0,k,x,y,z)==compare(2,1-a,1-b,0,k,x,y,z)
                            checked += 1
    return checked


def main():
    print(json.dumps({"witness":exercise_witnesses(),
                      "bounds":large_checks(),
                      "parity_flips":boundaries()},indent=2,sort_keys=True))


if __name__=="__main__":
    main()
