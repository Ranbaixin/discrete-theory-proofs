"""Test both orientations, both endpoint types and the order-four argument.

Run python3 -IB sharp.py from any directory. Inputs are only the two
companion Python files. No prior output files are used as data.
"""
from collections import Counter
from itertools import product
import json
from math import gcd
from pathlib import Path
from random import Random
from runpy import run_path

if not __debug__:
    raise SystemExit("Enable assertions.")

D = Path(__file__).resolve().parent
full = run_path(str(D/"full.py"))
compare = run_path(str(D/"probes.py"))["compare"]


def sparse(k,m,s):
    T = (s-1)*s*(2*s-1)//6
    if k==2:
        return s*(s-1)*((m-1)*(4*s-5)+(s-2)**2)//3
    return 4*(m-1)*T+(s**4-s**2)//3


def lower_cases(k,m,s):
    for t in range(1,s):
        for c in list(range(1,m))+[m*k**g for g in range(t-int(k==2))]:
            for A in range(t,s):
                for f in (0,1):
                    for B in range(t,s-int(f and k==2)):
                        for reverse in (0,1):
                            yield t,c,A,B,f,reverse


def recover(k,m,s,t,c,A,B,f,reverse,counts):
    levels = [m*k**j for j in range(s+1)]
    H,p = k**s,levels[s]
    N = levels[t-1]+c
    a,b,n = levels[A],levels[B]-N,N-f
    assert 1<=t<s and t<=min(A,B)<=max(A,B)<s
    assert 0<a<p and 0<b<p and levels[t-1]<=n<levels[t]
    if reverse:
        a,b = b,a
    def ans(Q,x,y,z):
        counts["queries"] += 1
        return compare(p,a,b,n,Q,x,y,z)
    first = direction = None
    for j in range(s):
        Q = k**(s-j)
        left,right = ans(Q,1,0,0),ans(Q,0,1,0)
        if left or right:
            assert left!=right
            first,direction = j,int(right)
            break
    assert (first,direction)==(t,reverse)
    def test(Q,x,y,z):
        return ans(Q,y,x,z) if direction else ans(Q,x,y,z)
    endpoint = int(test(k**(s-t),1,1,0))
    assert endpoint==f
    fail_s,fail_b = [],[]
    successes = []
    for j in range(s):
        Q = k**(s-j)
        if j<t:
            if test(Q,0,0,0):
                successes.append(j)
            continue
        if not test(Q,0,0,0):
            fail_s.append(j)
        if not endpoint:
            if not test(Q,1,1,0):
                fail_b.append(j)
        elif Q>=3:
            if not test(Q,1,Q-1,2):
                fail_b.append(j)
    assert fail_s==list(range(t,A+1))
    assert fail_b==list(range(t,B+1))
    Q = H
    while Q<p:
        Q *= k
    x = (-Q*c)%p
    assert test(Q,x,0,0) and not test(Q,(x+1)%p,0,0)
    if c<m:
        assert x and not successes
    else:
        assert not x and successes
        assert m*k**max(successes)==c
        counts["last_power"] += int(max(successes)==t-1)
    counts["F" if f else "E"] += 1
    counts["reflections"] += reverse
    counts["largest_period_bits"] = max(counts["largest_period_bits"],p.bit_length())
    return a,b,n


def record(k,m,s,a,b,n,stats):
    """Reconstruct low-scale information from the shortened count."""
    L = [m*k**j for j in range(s+1)]
    t = next((j for j,u in enumerate(L) if u>=2 and min(u-a%u,u-b%u)>=n),s+1)
    d = b-a
    def events(x,j):
        return tuple(i for i,c in enumerate((0,n,n+1)) if (x+c)%L[j]==0)
    def pers(x):
        return [(j,*events(x,j)) for j in range(t+1,s+1) if events(x,j)]
    if t>s:
        stats["empty"] += 1
        return
    aa,bb = pers(a),pers(b)
    regular = bool(aa and bb)
    for vals in (aa,bb):
        assert all(len(w)==2 for w in vals)
        assert len({x for _,x in vals})<=1
    if not regular:
        stats["one_short"] += 1
        return
    A,X = aa[-1]
    B,Y = bb[-1]
    # At the threshold the event set follows from the surviving
    # label and whether n equals L, L-1, or neither.
    ec = n if n>=L[t]-1 else 0
    for x,c in [(a,X),(b,Y)]:
        y = -(0,n,n+1)[c]
        assert events(x,t)==events(y,t)
        if not ec:
            assert events(x,t)==(c,)
    assert (d-(0,n,n+1)[X]+(0,n,n+1)[Y])%L[t+1]==0
    if X==Y:
        assert d%L[min(A,B)]==0
        if A!=B:
            assert d%L[min(A,B)+1]
        stats["same"] += 1
    elif X and Y:
        assert d%L[t+1] in (1,L[t+1]-1)
        stats["neighbors"] += 1
    elif ec:
        assert d%L[t+1]!=0
        stats["exceptional_cross"] += 1
    else:
        assert d%L[t]!=0
        stats["main_cross"] += 1


def exact():
    counters,groups = Counter(),Counter()
    rows = []
    for k,m,s in [(2,1,3),(2,1,4),(2,1,5),(2,3,3),(3,1,2),(3,1,3),
                  (3,2,2),(3,4,2),(4,1,2),(4,1,3),(5,1,2),(6,1,2)]:
        p = m*k**s
        labels,number,depth,gen = full["refine_radix"](k,p)
        def cls(a,b,n):
            return labels[(a*p+b)*(p+1)+n]
        zero = {cls(a,b,0) for a,b in product(range(p),repeat=2)}
        sat = {cls(0,d,p) for d in range(p)}
        seen = set()
        for params in lower_cases(k,m,s):
            a,b,n = recover(k,m,s,*params,counters)
            c = cls(a,b,n)
            assert c not in seen and c not in zero and c not in sat
            seen.add(c)
        for a,b in product(range(p),repeat=2):
            for n in range(1,p+1):
                record(k,m,s,a,b,n,groups)
        assert len(seen)==sparse(k,m,s)
        assert len(seen)+len(zero)+len(sat)<=number
        rows.append([k,m,s,p,number,len(zero),len(sat),len(seen)])
    return {"columns":["k","m","s","p","exact","zero","saturated","sparse"],
            "rows":rows,"probes":counters,"record_types":groups}


def broad():
    rng = Random(481)
    counters = Counter()
    for k in (2,3,4,5,6,8,9,10,12,25,36,60,127,210,1000):
        for m in (1,2,5,7,10,25,101,2**31-1):
            if gcd(k,m)!=1:
                continue
            for s in (2,3,5,11,19,41):
                counters["sets"] += 1
                for t in sorted({1,s-1,rng.randrange(1,s)}):
                    cvals = {1,m-1} if m>1 else set()
                    if t>int(k==2):
                        cvals.update((m,m*k**(t-1-int(k==2))))
                    for c in sorted(cvals):
                        A = rng.randrange(t,s)
                        for f in (0,1):
                            stop = s-int(f and k==2)
                            if stop<=t:
                                continue
                            for B in sorted({t,stop-1}):
                                for rev in (0,1):
                                    recover(k,m,s,t,c,A,B,f,rev,counters)
    return counters


def numerical():
    count = 0
    for k in (2,3,4,5,6,8,9,12,16,60,210,1000):
        for m in (1,2,3,4,5,7,13,17,2**31-1):
            if gcd(k,m)!=1:
                continue
            for s in (*range(25),41,73,192):
                ep = int(k>2)
                total = sum(2*(m+t-2+ep)*(s-t)*(2*(s-t)-1+ep) for t in range(1,s))
                assert total==sparse(k,m,s)
                if m*k**s>=3:
                    z = full["classes_at_zero"](k,m,s)
                    assert 16*(z+m+s+total-m*m)>=m*s**3+s**4
                if m==1 and s>=1:
                    u = (2*s-1)**2+1+s
                    u += sum((36+84*r)*(1+s)+32*r*r+4*(s-r)*r*r for r in range(s))
                    assert 3*u==s**4+158*s**3+71*s**2-11*s+6
                    assert 3*u<=s**4+231*s**3
                    assert 3*total>=s**4-5*s**3
                count += 1
    return count


if __name__=="__main__":
    print(json.dumps({"exact":exact(),"broad":broad(),"bounds":numerical()},
                     indent=2,sort_keys=True))
