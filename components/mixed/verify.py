"""Finite integer certificate for the mixed-period polynomial."""
from functools import cache
from itertools import product
from collections import defaultdict
from pathlib import Path
import json,runpy

if not __debug__:raise RuntimeError('Enable assertions')
M=runpy.run_path(str(Path(__file__).with_name('mixed_exact.py')))

def mask(x,m):
    return 1 if x==0 else 2 if x==m-1 else 0

def init(m,d,a,u,f):
    b=(a+d)%m
    v=(u+d)%m
    assert f or a!=u
    return (f,d==0,(a==0,u<a,mask(u,m)),(b==0,v<b,mask(v,m)))

@cache
def query(q,state):
    f,e,A,B=state
    def free(T,x,z):
        start,carry,end=T
        if f or start and not x: return False
        if carry: return end==1 and x+z==0
        return end!=2 or x+z<=q
    return sum(1<<i for i,(x,y,z) in enumerate(product(range(q),repeat=3))
        if e and x==y or free(A,x,z) and free(B,y,z))
def seeds(m,d,q=4):
    out=defaultdict(set)
    for a,u,f in product(range(m),range(m),[0,1]):
        if a==u and not f: continue
        st=init(m,d,a,u,f)
        out[query(q,st)].add(st)
    diag=query(q,init(m,d,0,0,1))
    return frozenset(out.pop(diag)),[frozenset(t) for t in out.values()]

@cache
def step(k,state):
    f,e,A,B=state
    def g(T,x,z):
        st,c,m=T
        u=(c+x+z)
        return (st and x==0,u>=k,m&mask(u%k,k))
    return frozenset((b,e and x==y,g(A,x,z),g(B,y,z))
        for x,y,z,b in product(range(k),range(k),range(k),[0,1])
        if f==bool(z or b))
def move(k,v,q):
    out=defaultdict(set)
    for u in v:
        for t in step(k,u): out[query(q,t)].add(t)
    return [frozenset(x) for x in out.values()]

def universal():
    bs=set()
    ss=set()
    bsdict={}
    for m in range(2,9):
        for d in range(m):
            b,active=seeds(m,d)
            b3,active3=seeds(m,d,3)
            assert b==b3 and set(active)==set(active3)
            assert all(len(b)>1 for b in (b,b3))
            assert all(query(4,t)==query(4,init(m,d,0,0,1)) for t in b)
            cls=(min(4,d),min(4,m-d))
            assert bsdict.setdefault(cls,(b,set(active)))==(b,set(active))
            bs.add(b)
            for t in active:
                assert len(t)==1,(m,d,t)
                ss.add(t)
    assert (len(bs),len(ss),len(bsdict))==(11,19,19)
    return bs,ss,bsdict

def access(k,vs):
    states=list(vs)
    ids={v:i for i,v in enumerate(states)}
    T=[]
    tail=[]
    for v in states:
        row=[]
        for w in move(k,v,4):
            if w not in ids:
                ids[w]=len(states)
                states.append(w)
            row.append(ids[w])
        T.append(row)
        tail.append(sum(len(move(k,w,1)) for w in move(k,v,min(4,k))))
    def mat(x): return [sum(x[j] for j in row) for row in T]
    return states,ids,mat,tail,sum(map(len,T))

def name(v):
    if len(v)>1: return str(len(v))
    f,e,A,B=next(iter(v))
    def fmt(T):
        s,c,h=T
        return 'S'*(int(s))+'E'*(int(h==1))+'F'*(int(h==2)) or '-'
    return ','.join(sorted([fmt(A),fmt(B)]))

def polys(k):
    rows={
      'B0':((2,16,-53,71,6),(2,22,-5,-25,18)),
      'B1':((0,12,-12,-6,0),(0,12,6,0,-6)),
      'B2':((0,10,0,-10,12),(0,10,12,-4,-6)),
      'B3':((0,8,12,-26,18),(0,8,18,-8,-6)),
      '-,-':((0,0,0,0,6),)*2,
      '-,E':((0,0,0,6,0),)*2,
      '-,F':((0,0,0,6,-6),(0,0,0,6,0)),
      '-,S':((0,0,0,6,6),)*2,
      'S,S':((0,0,6,12,-6),)*2,
      'F,F':((0,0,6,-12,6),(0,0,6,0,0)),
      'E,F':((0,0,3,-3,6),(0,0,3,3,0)),
      'E,S':((0,0,6,6,0),)*2,
      'F,S':((0,0,6,0,-6),(0,0,6,6,0)),
      'E,SF':((0,0,9,-3,0),(0,0,9,3,0)),
      'SF,SF':((0,0,24,-48,12),(0,0,24,0,-12)),
    }
    return {j:row[k>2] for j,row in rows.items()}

def sum_poly(k,m,counts):
    A,B,S,E,F,D=counts
    coeffs=polys(k)
    weights={'B0':1,'B2':2,'B3':m-3,
             '-,-':D,'-,E':2*E,'-,F':2*F,'-,S':2*S,
             'E,F':2*B,'F,F':B,'S,S':A,'E,S':2*(m-2),'F,S':2*(m-2),
             'E,SF':2,'SF,SF':1}
    if m==2:weights.update({'B1':1,'B2':0,'B3':0})
    z=m-(3 if k==2 else 2)
    start=(0,0,24,24*z,6*z*z)
    return tuple(start[i]+sum(w*coeffs[j][i] for j,w in weights.items()) for i in range(5))

def certificate(k):
    bs,ss,bd=universal()
    all_seeds=bs|ss
    states,ids,T,beta,nnz=access(k,all_seeds)
    assert len(states)==(41 if k==2 else 38)
    assert nnz==(264 if k==2 else 256)
    dif=beta
    for _ in range(5):dif=[x-y for x,y in zip(T(dif),dif)]
    norms=[sum(map(abs,dif))]
    if k==2:
        for _ in range(2):
            dif=T(dif)
            norms.append(sum(map(abs,dif)))
    assert norms==([37,6,0] if k==2 else [0])
    rows=polys(k)
    tags={}
    for c,(b,ts) in bd.items():
        tag='B0' if not c[0] else 'B1' if c==(1,1) else 'B2' if 1 in c else 'B3'
        assert tags.setdefault(b,tag)==tag
        for t in ts: tags[t]=name(t)
    assert set(tags)==all_seeds and set(tags.values())==set(rows)
    # Binary excludes B1 because m must be odd.
    exceptions={2:{'B0':-5,'B1':6,'B2':1,'E,SF':1,'SF,SF':5},
                3:{'B1':2,'B2':1}}
    for u,tag in tags.items():
        if k>=3:assert 6*len(move(k,u,1))==sum(rows[tag])
    vec=beta
    for s in range(2,9 if k==2 else 7):
        for u,tag in tags.items():
            val=M['evaluate'](rows[tag],s)
            corr=exceptions.get(s,{}).get(tag,0) if k==2 else 0
            assert vec[ids[u]]==val+corr
        vec=T(vec)
    for m in range(3 if k==2 else 2,6):
        # Both expressions are affine in the six count variables.
        for t in range(-1,6):
            counts=tuple(int(j==t) for j in range(6))
            assert M['polynomial'](k,m,counts)==sum_poly(k,m,counts)
    return {'k':k,'seeds':[len(bs),len(ss)],'states':len(states),'edges':nnz,
            'norms':norms,'rows':rows if k<4 else 'as at k=3'}

if __name__=='__main__':
    print(json.dumps([certificate(k) for k in range(2,10)],indent=1))
