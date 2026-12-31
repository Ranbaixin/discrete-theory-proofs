"""Independent full-state minimization for the radix-period manuscript.

Run python3 -IB full.py. No local data files or nonstandard libraries.
"""
import json
from collections import Counter
from itertools import product
from math import gcd

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def classes(values):
    codes = {}
    add = codes.setdefault
    result = [add(v, len(codes)) for v in values]
    return result, len(codes)


def refine_radix(k, p):
    """Construct all p^2(p+1) states, then refine through all k^3 successors.

    We first intern tuples along the length axis, then the second start,
    then the first start. Every intern operation preserves exact equality
    of the corresponding slice. There is no cutoff in the refinement.
    """
    w = p+1
    dim = w*p
    nxt = [[(a*k+d) % p for d in range(k)] for a in range(p)]
    end = [[min(p, n*k+d) for d in range(k)] for n in range(w)]
    factors = [bytes((a+i) % p == 0 for i in range(p)) for a in range(p)]
    start = [u[:n] == v[:n] for u in factors for v in factors for n in range(w)]
    labels, count = classes(start)
    depth = 0
    while True:
        rc, _ = classes(tuple(labels[i+j] for j in subs)
                        for i in range(0,len(labels),w) for subs in end)
        bc, _ = classes(tuple(rc[i+j*w+n] for j in subs)
                        for i in range(0,len(labels),dim) for subs in nxt for n in range(w))
        ac, _ = classes(tuple(bc[j*dim+i] for j in subs)
                        for subs in nxt for i in range(dim))
        if p <= 5 and k <= 5:
            literal, _ = classes(tuple(labels[x*dim+y*w+z]
                                       for x,y,z in product(nxt[a],nxt[b],end[n]))
                                 for a in range(p) for b in range(p) for n in range(w))
            assert literal == ac
        updated, newcount = classes(zip(labels, ac))
        if newcount == count:
            assert updated == labels
            break
        assert newcount > count
        labels, count = updated, newcount
        depth += 1

    gen, states = classes(x[0] for x in factors)
    while True:
        gen, c = classes((gen[a],tuple(gen[j] for j in nxt[a])) for a in range(p))
        if c == states:
            break
        assert c > states
        states = c
    return labels, count, depth, states


def classes_at_zero(k,m,s):
    p = m*k**s
    if p == 2 and k % 2 == 1:
        return 2
    if k >= 3:
        b = m+2*max(s-1,0)
    elif m > 1:
        b = m+max(s-1,0)+max(s-2,0)
    else:
        b = 1 if s<=1 else 2 if s==2 else 2*s-3
    return b*b


def schedule(k,m,s):
    for tau in range(1,s):
        for A,B in product(range(tau,s),repeat=2):
            choices = list(range(1,m)) + [m*k**g for g in range(tau-1+(k>=3))]
            for c in choices:
                n = m*k**(tau-1)+c
                yield m*k**A,m*k**B-n,n


def clip(p,a,d,n,Q):
    """Locate the unique gap using arithmetic only after literal feasibility."""
    t = a+n
    v = Q*(a+1)-1
    last = [v-(v+Q*e)%p for e in (0,d)]
    left,right = max(last), min(last)+p
    assert left < v < Q*t <= right
    i,j = (left+1)//Q, right//Q
    aa,tt = min(a,i+1), max(t,j-2)
    assert i <= aa <= i+1 and j-2 <= tt <= j and aa < tt
    return aa,tt,i,j


def analysis(k,m,s):
    assert gcd(k,m)==1 and k>=2 and m>=1 and s>=0
    H = k**s
    p = m*H
    w = p+1
    labels, count, depth, gen = refine_radix(k,p)
    def cls(a,b,n):
        return labels[((a%p)*p+b%p)*w+min(n,p)]
    scales = []
    Q = 1
    while Q < p:
        scales.append(Q)
        Q *= k
    assert depth <= len(scales) and gen == m+s
    zero = {cls(a,b,0) for a,b in product(range(p),repeat=2)}
    sat = {cls(0,d,p) for d in range(p)}
    assert len(zero) == classes_at_zero(k,m,s) and len(sat)==m+s
    if p == 1:
        assert count == 1
        return [k,m,s,p,gen,count,len(zero),len(sat),0,depth], Counter()
    assert not zero & sat
    assert all(labels[j] not in zero for j in range(len(labels)) if j % w)
    special_witnesses = list(schedule(k,m,s))
    sparse = {cls(a,b,n) for a,b,n in special_witnesses}
    expected = sum((m+t-2+(k>=3))*(s-t)**2 for t in range(1,s))
    assert len(sparse)==len(special_witnesses)==expected
    assert not sparse & (zero | sat)

    # Literal enumeration of the longest marker-free length for suffix z=0.
    max_len = {}
    for Q in scales:
        def free(y):
            n = 0
            while y%p:
                y += 1
                n += 1
            return n
        max_len[Q] = [max(free(a*Q+x) for x in range(Q))//Q for a in range(p)]

    levels = [m*k**j for j in range(s+1)]
    align = [(d%m,tuple(d % L == 0 for L in levels)) for d in range(p)]
    assert len(set(align))==m+s
    def flags(a,n,t):
        if t>s:
            return ((),None)
        base = levels[t]
        active = tuple(i for i,z in enumerate((a,a+n,a+n+1)) if z%base==0)
        survivors = tuple((i,j) for i,z in enumerate((a,a+n,a+n+1))
                          for j in range(t+1,s+1) if z%levels[j]==0)
        assert len({i for i,j in survivors})<=1
        return (active, max(survivors,default=None))
    keys = {}
    upper = Counter()
    tracks = [set() for _ in range(s+1)]
    for a,b in product(range(p),repeat=2):
        d = (b-a)%p
        history = align[d]
        for n in range(1,p+1):
            val = cls(a,b,n)
            Q = next((r for r in reversed(scales)
                      if min(max_len[r][a],max_len[r][b])>=n),0)
            if Q:
                # Independent check of the gap clipping at every scale.
                aa,tt,_,_ = clip(p,a,d,n,Q)
                assert cls(aa,aa+d,tt-aa) == val
                upper["global_clips"] += 1
            else:
                assert val == cls(0,d,p)
            t = next((j for j,L in enumerate(levels)
                      if L>=2 and min(L-a%L,L-b%L)>=n),s+1)
            fa,fb = flags(a,n,t),flags(b,n,t)
            if t<=s:
                tracks[t].update([fa,fb])
            if Q<=H:
                key = ("no_high",history,t,fa,fb)
            else:
                assert m>1 and t==0 and n*2<m
                assert len(fa[0])<=1 and len(fb[0])<=1
                x,r = a%m,d%m
                assert 1<=x+n<=m
                aa,tt,i,j = clip(p,x,r,n,Q)
                if not fa[0] and not fb[0]:
                    key = ("ordinary",r,Q,aa,tt)
                else:
                    # The initial active flags and the difference determine
                    # a full start or a full endpoint, hence the gap.
                    code = j-tt if 0 in fa[0] or 0 in fb[0] else aa-i
                    assert 0<=code<=2
                    key = ("special",history,fa,fb,Q,code)
            assert keys.setdefault(key,val)==val
            upper[key[0]] += 1
    for j,track in enumerate(tracks):
        assert len(track)<=6+7*(s-j)
    stats = Counter(key[0] for key in keys)
    h = sum(Q>H for Q in scales)
    assert stats["no_high"] <= (m+s)*(1+sum((6+7*r)**2 for r in range(s+1)))
    assert stats["ordinary"] <= 24*m*m
    assert stats["special"] <= 3*h*(m+s)*(3*s+4)**2
    assert upper["no_high"]+upper["ordinary"]+upper["special"]==p**3
    F = m*m + m*s**3 + s**4
    assert F<=32*count and count<=512*F
    if p==2:
        assert count==(4 if k%2 else 3)
    if m==1 and s==1:
        assert count==3
    return [k,m,s,p,gen,count,len(zero),len(sat),len(sparse),depth], upper


def cases():
    items = {(k,m,0) for k in range(2,13) for m in range(1,9) if gcd(k,m)==1}
    items |= {(k,1,1) for k in range(2,13)}
    items |= {(2,1,4),(2,1,5),(2,3,2),(2,3,3),(2,5,2),(2,7,2),
              (3,1,2),(3,1,3),(3,2,1),(3,2,2),(3,4,1),(3,4,2),(3,5,1),
              (4,1,2),(4,3,1),(4,5,1),(4,7,1),(5,1,2),(5,2,1),(5,3,1),
              (6,1,2),(6,5,1),(7,2,1),(8,3,1),(9,2,1),(10,3,1),(12,1,1),
              (2,11,1),(3,7,1),(4,1,3)}
    return sorted(items)


def main():
    rows = []
    upper = Counter()
    for k,m,s in cases():
        row,data = analysis(k,m,s)
        rows.append(row)
        upper.update(data)
    print(json.dumps({"columns":["k","m","s","period","generator","total","zero",
                                "saturated","extra_witnesses","last_refinement_depth"],
                      "cases":len(rows),"full_states":sum(r[3]**2*(r[3]+1) for r in rows),
                      "branches_p_ge_2":upper,"rows":rows},sort_keys=True,indent=2))


if __name__=="__main__":
    main()
