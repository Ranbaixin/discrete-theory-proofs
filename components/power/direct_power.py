"""Direct, finite cross-checks for exact_power.py, independent of its state updates."""
from itertools import product
from collections import Counter
from pathlib import Path
from runpy import run_path
import json
from math import log

if not __debug__:
    raise RuntimeError("Enable assertions")
script=run_path(str(Path(__file__).resolve().with_name("exact_power.py")))
counts=Counter()

def direct(k,s):
    # Enumerate all capped triples. For small periods, use every suffix entry.
    # With larger periods use a complete set of offset patterns per level.
    p=k**s
    data=[]
    for ell in range(1,s+1):
        L=k**ell
        Q=p//L
        q=Q if p<=24 else min(4,Q)
        def lift(v,z):
            return v if v+z<=q else v+Q-q
        triples=[(lift(x,z),lift(y,z),z) for x,y,z in product(range(q),repeat=3)]
        assert all(max(x,y,z)<Q for x,y,z in triples)
        diag=sum(1<<j for j,(x,y,z) in enumerate(triples) if x==y)
        first=[]
        for a in range(L):
            first.append([((-Q*a-x)%p-z,(-Q*a-y)%p-z) for x,y,z in triples])
        data.append((L,Q,diag,first))
    seen=[set(),set()]
    for n in range(p+1):
        rows=[]
        for L,Q,diag,first in data:
            left=[sum(1<<j for j,(x,y) in enumerate(row) if x>=Q*n) for row in first]
            right=[sum(1<<j for j,(x,y) in enumerate(row) if y>=Q*n) for row in first]
            rows.append([[ (left[a] & right[b]) | (diag if a==b else 0)
                            for b in range(L)] for a in range(L)])
        # For a given (x,y,z), equality means either no hit on both
        # factors or identical first hit offsets, the latter forcing
        # equal residues and x=y. The masks above compute exactly this.
        for a in range(p):
            for b in range(p):
                sig=tuple(row[a%len(row)][b%len(row)] for row in rows)
                seen[int(n>0)].add(sig)
    counts['capped_triples']+=p*p*(p+1)
    z,w=map(len,seen)
    assert z==script["zero_count"](k,s)
    assert z+w==script["exact"](k,s)
    return [k,s,p,z,w,z+w]

def patterns(q):
    return {(x==y,x==0,y==0,z==0,x+z<=q,y+z<=q)
            for x,y,z in product(range(q),repeat=3)}

def main():
    base=script["graph"](9)
    for k in (10,11,12,13,17,23):
        assert script["graph"](k)==base
        counts['large_radix_graphs']+=1
    for q in range(4,33):
        assert patterns(q)==patterns(4)
        counts['offset_patterns']+=1
    rows=[direct(k,s) for k,maxs in ((2,6),(3,4),(4,3),(5,2),(6,2),
                                  (7,2),(8,2),(9,2),(10,2),(11,1),(13,1))
          for s in range(1,maxs+1)]
    print(json.dumps({'k_s_p_zero_positive_total':rows,'checks':counts},indent=2))

if __name__=="__main__":main()
