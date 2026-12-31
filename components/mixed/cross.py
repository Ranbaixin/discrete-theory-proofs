"""Independent checks with full automata and literal suffix offsets."""
from itertools import product
from collections import defaultdict, Counter
from functools import cache
from math import gcd
from pathlib import Path
import json,runpy
if not __debug__:raise RuntimeError('Enable assertions')
M=runpy.run_path(str(Path(__file__).with_name('mixed_exact.py')))

def full_machine(k,m,s):
    p=m*k**s
    # Literal factors, one-digit transitions and full Moore refinement.
    factors=[bytes((a+i)%p==0 for i in range(p)) for a in range(p)]
    starts=[[(a*k+x)%p for x in range(k)] for a in range(p)]
    lengths=[[min(n*k+z,p) for z in range(k)] for n in range(p+1)]
    states=p*p*(p+1)
    labels=[int(factors[a][:n]==factors[b][:n]) for a,b,n in product(range(p),range(p),range(p+1))]
    w=p+1
    classes=2
    while True:
        dictionary={}
        new=[]
        for a,b,n in product(range(p),range(p),range(w)):
            old=labels[(a*p+b)*w+n]
            key=old,tuple(labels[(x*p+y)*w+z] for x in starts[a] for y in starts[b] for z in lengths[n])
            new.append(dictionary.setdefault(key,len(dictionary)))
        if len(dictionary)==classes: break
        assert len(dictionary)>classes
        classes=len(dictionary)
        labels=new
    return classes,states

def high(k,m,H):
    p=m*H
    scales=[]; q=H
    while q<p: scales.append(q); q*=k
    @cache
    def free(q,a,n):
        out=[]
        for z in range(q):
            v=sum(1<<x for x in range(q) if (-(q*a+x))%p>=q*n+z)
            if v==0:break
            out.append(v)
        return out
    def word(a,b,n):
        # Store all nonaligned cells as actual row masks.
        sig=[]
        for q in scales:
            table=[]
            for X,Y in zip(free(q,a,n),free(q,b,n)):
                t=[]
                while X:
                    x=(X&-X).bit_length()-1; X^=1<<x
                    y=(x+q*(a-b))%p
                    row=Y&~(1<<y)
                    if row:t.append((x,row))
                if not t:break
                table.append(tuple(t))
            sig.append(tuple(table))
        while sig and not sig[-1]:sig.pop()
        return tuple(sig)
    def kind(a,n):
        if a+n>m: return 'X'
        return ('S'*(a==0)+'E'*(a+n==m)+'F'*(a+n==m-1)) or 'T'
    out=Counter()
    triples=0
    for d in range(m):
        raw={}
        keys={}
        codes={}
        for a,n in product(range(m),range(1,m+1)):
            b=(a+d)%m
            desc=word(a,b,n)
            A,B=kind(a,n),kind(b,n)
            cat='B' if not desc else ','.join(sorted([A,B]))
            assert raw.setdefault(desc,cat)==cat
            if cat=='T,T':
                assert all(desc)
                r=scales[len(desc)-1]//H
                code=r,M['general_signature'](m,r,a,b,n)
                assert codes.setdefault(code,desc)==desc
                assert keys.setdefault(desc,code)==code
            assert bool(desc)==('X' not in (A,B) and A+B!='EE' and n<m)
            triples+=1
        out.update(raw.values())
    A,B,S,E,F,D=M['weights'](k,m)
    expected=Counter({'B':m,'S,S':A,'F,F':B,'E,F':2*B,
                      'E,S':2*(m-2),'F,S':2*(m-2),'SF,SF':1,'E,SF':2,
                      'S,T':2*S,'E,T':2*E,'F,T':2*F,'T,T':D})
    assert expected==out,(k,m,H,expected,out)
    return triples

def ordinary_slow(k,m):
    rs=tuple(M['scales'](k,m))
    total=0
    for d in range(m):
        full=set()
        for a in range(1,m-2):
            b=(a+d)%m
            if b==0:continue
            for n in range(1,m-1-max(a,b)):
                full.add(tuple(M['general_signature'](m,r,a,b,n) for r in rs))
        total+=len(full)
    return total

def main():
    out={}
    cases=[]
    total=0
    for k in range(2,10):
        for m in range(2,16):
            if gcd(k,m)!=1:continue
            for s in range(6):
                p=m*(k**s)
                if p>31:break
                if p**3*k**3>330000 and (k,m,s) not in [(2,3,4),(3,2,3),(3,4,2),(2,7,2),(4,3,2)]:break
                cases.append((k,m,s))
    cases.extend([(2,3,4),(3,2,3),(4,3,2),(3,4,2),(2,7,2)])
    rows=[]
    for k,m,s in sorted(set(cases)):
        got,states=full_machine(k,m,s)
        exact=M['exact'](k,m,s)
        assert got==exact,(k,m,s,got,exact)
        rows.append([k,m,s,got]); total+=states
    out.update(full_machine_cases=len(rows),full_machine_states=total,rows=rows)
    pairs=[(k,m) for k in range(2,10) for m in range(2,19) if gcd(k,m)==1]
    high_n=0
    for k,m in pairs:
        for H in (3,4):
            high_n+=high(k,m,H)
    out.update(high_cases=2*len(pairs),high_states=high_n)
    num=0
    for k in range(2,13):
        for m in range(2,45):
            if gcd(k,m)==1:
                assert ordinary_slow(k,m)==M['ordinary_count'](k,m),(k,m)
                num+=1
    out.update(ordinary_cases=num)
    print(json.dumps(out,indent=1))
if __name__=='__main__': main()
