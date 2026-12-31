"""Window checks for dyadic shifts. Run replay.py for the archived parameter sets."""
from functools import cache
from collections import Counter, deque
from hashlib import sha256
from itertools import product
from math import comb
import re

if not __debug__:
    raise RuntimeError("Use standard Python with assertions enabled")

def choose(n,r):
    return comb(n,r) if n>=r else 0

def count(d,k):
    assert d>k and d>=2
    b=d-k-1
    return (k+2)*d-(k+1)+sum(choose(k+h-b*m,2*m+4) for m in range(0,(k-2)//(b+2)+1) for h in (1,2))

def byphase(d,k,a):
    if a>k:return 1
    b=d-k-1
    return a+1+sum(choose(d-1-a-b*m,2*m+1)+(a+1)*choose(k-a-b*m,2*m+2) for m in range(d+2))

def expect(d,k):
    # Generate all putative signatures from the disjoint interval lists.
    c=d-k
    def lists(y,X):
        yield ()
        for u in range(y,X-c):
            for v in range(u+c+1,X+1):
                for rest in lists(v,X):
                    yield ((u,v),)+rest
    def yset(a,ys,L):
        marked={}
        for u,v in L:
            for j in range(u+1,v-c+1):
                assert j not in marked and a<=j<k
                marked[j]=v
        return (a,)+tuple((y,marked.get(j)) for j,y in enumerate(ys,a))
    for a in range(d):
        if a>k:
            yield (a,)
            continue
        for y in range(a+1):
            yield yset(a,[j if y==a else y for j in range(a,k+1)],())
        for y in range(a+1,d):
            for L in lists(y,d-1):
                yield yset(a,[y]+[a]*(k-a),((a,y),)+L)
            for h in range(y+1,k+1):
                for w in [y]+list(range(a)):
                    for L in lists(y,h-1):
                        yield yset(a,[y]+[a]*(h-a-1)+[w]*(k-h+1),((a,y),)+L)

def step(d,k,sg,e):
    c=d-k
    a=sg[0]
    new=e*(a+1)
    if new==d:return None
    r=[new]
    for j in range(new,k+1):
        i=j-1
        if j==0:r.append(((a+1)%d,None))
        elif i<a:
            if a==d-1:r.append((j,None))
            else:r.append((0,(a+1 if a>=i+c else None)))
        else:
            y,x=sg[1+i-a]
            if x is None:r.append((e*((y+1)%d),None))
            elif x==d-1:r.append(((1-e)*(a+1),None))
            else:r.append((e*(a+1),x+1))
    return tuple(r)

def finite(d,k):
    s=2**k
    @cache
    def size(h,a):
        # Number of legal ways to append h digits after phase a.
        return 1 if h==0 else size(h-1,0)+(size(h-1,a+1) if a<d-1 else 0)

    @cache
    def all_phases(h,a):
        assert size(h,a)<=s+1
        if h==0:return bytes([a])
        return all_phases(h-1,0)+(all_phases(h-1,a+1) if a<d-1 else b'')

    def ranks(h,a,start,end):
        # Return leaves with ranks in [start,end) from the legal language.
        assert 0<=start<end<=size(h,a)
        if start==0 and end==size(h,a):return all_phases(h,a)
        middle=size(h-1,0)
        if end<=middle:return ranks(h-1,0,start,end)
        if start>=middle:return ranks(h-1,a+1,start-middle,end-middle)
        return ranks(h-1,0,start,middle)+ranks(h-1,a+1,0,end-middle)

    def raw(w):
        n=sum(size(i,0) for i,e in enumerate(reversed(w)) if e=='1')
        h=len(w)
        while size(h,0)<n+s+1:h+=1
        W=ranks(h,0,n,n+s+1)
        assert len(W)==s+1 and W[0]==len(w)-len(w.rstrip('1'))
        return W

    thresholds=[re.compile(b'[\\x%02x-\\xff]'%(j+d-k)) for j in range(k+1)]
    def signature(W):
        a=W[0]
        r=[a]
        for j in range(a,k+1):
            bound=2**j
            hit=thresholds[j].search(W,1,bound)
            y=W[bound]
            if hit is None:
                r.append((y,None))
            else:
                n=hit.start()
                assert thresholds[j].search(W,n+1,bound) is None
                assert a==y==(n&-n).bit_length()-1<j
                r.append((y,W[n]))
        return tuple(r)
    # An independently constructed set of every possible window from Lemma 4.
    def nu(n):
        assert n>0
        return (n&-n).bit_length()-1
    def windows():
        # Construct ruler substrings by slicing to avoid allocating valuation tables of size 2**d.
        ruler=bytes(nu(n) for n in range(1,2*s))
        rev=ruler[::-1]
        for N in range(s+1,2*s):yield rev[2*s-1-N:2*s-N+s]
        for x in range(k+1,d):
            for p in range(1,s+1):yield ruler[:p][::-1]+bytes([x])+ruler[:s-p]
        for p in range(1,s+1):
            for g in range(k+1):
                N=p-1+2**g
                yield rev[2*s-1-N:2*s-1-N+p]+ruler[:s-p+1]
    ws={W for W in windows()}
    for a in range(k+1,d):ws.add(bytes([a])+bytes(nu(n) for n in range(1,s+1)))
    assert all(len(W)==s+1 for W in ws)
    # Test the actual legal prefix graph from the empty word using ranks,
    # as well as the signature update table applied to every reachable window.
    words=['']
    vertices=[raw('')]
    pos={vertices[0]:0}
    outgoing=[]
    signs=[signature(vertices[0])]
    outputs=[]
    trans=bytes.maketrans(bytes(range(d)),bytes(range(1,d+1)))
    drop=bytes([d])
    for n,W in enumerate(vertices):
        w=words[n]
        assert pos[W]==n
        sg=signs[n]
        outputs.append(W[-1])
        assert W[-1]==(k if W[0]>k else sg[-1][0])
        row=[]
        expanded=bytearray(2*len(W))
        expanded[1::2]=W.translate(trans)
        expanded=bytes(expanded.translate(None,drop))
        for e in (0,1):
            dest=step(d,k,sg,e)
            if e and W[0]==d-1:
                assert dest is None
                row.append(-1)
            else:
                V=expanded[e:e+s+1]
                if V not in pos:
                    ww=w+str(e)
                    assert V==raw(ww)
                    pos[V]=len(words)
                    words.append(ww)
                    vertices.append(V)
                    signs.append(signature(V))
                q=pos[V]
                row.append(q)
                assert dest==signs[q]
        outgoing.append(row)
    assert pos.keys()==ws
    counted=list(expect(d,k))
    assert len(counted)==count(d,k)==len(set(counted))
    assert set(counted)==set(signs)
    assert Counter(t[0] for t in counted)==Counter({a:byphase(d,k,a) for a in range(d)})
    n=len(words)
    # Moore refinement over raw windows. Check both directions class by class.
    lab=outputs[:]
    while True:
        labels={}
        new=[]
        for i,(p,q) in enumerate(outgoing):
            tup=(lab[i],lab[p],lab[q] if q>=0 else -1)
            new.append(labels.setdefault(tup,len(labels)))
        if new==lab:break
        lab=new
    assert len(set(lab))==len(set(zip(signs,lab)))==count(d,k)
    q=len(set(lab))
    row=[None]*q
    vs=[None]*q
    least=[10**9]*q
    phases={}
    for i,(x,y) in enumerate(outgoing):
        t=lab[i]
        row[t]=(lab[x],(lab[y] if y>=0 else -1))
        vs[t]=outputs[i]
        least[t]=min(least[t],len(words[i]))
        phases[t]=signs[i][0]
    def bfs(start,cost):
        dist={start:cost}
        todo=deque([start])
        while todo:
            t=todo.popleft()
            for u in row[t]:
                if u>=0 and u not in dist:
                    dist[u]=dist[t]+1
                    todo.append(u)
        assert len(dist)==q
        return dist
    def follow(t,bits):
        for e in bits:
            t=row[t][e]
            assert t>=0
        return t
    def labels_after(bits,states):
        return [vs[follow(t,bits)] for t in states]
    full=bfs(lab[0],0)
    canonical=bfs(row[lab[0]][1],1)
    assert [full[i] for i in range(q)]==least
    witness=follow(lab[0],[1]*(d-1)+[0]+[1]*k)
    assert full[witness]==canonical[witness]==max(full.values())==d+k
    assert max(canonical.values())==d+k+((d,k)==(2,0))
    # Verify that no entire vector of shorter common outputs separates every phase.
    # A failed suffix already has a collision among the d chosen representatives.
    tests=0
    reps=list({phases[t]:t for t in range(q)}.values())
    assert len(reps)==d
    if k==0:
        twin=witness,row[lab[0]][1]
    else:
        twin=lab[0],lab[signs.index((1,)+((0,None),)*k)]
    assert phases[twin[0]]!=phases[twin[1]]
    length=k+(d>k+1)
    good=(0,)+(1,)*(length-1)
    for sizev in range(length+1):
        for tail in product((0,1),repeat=max(0,sizev-1)):
            v=(0,)+tail if sizev else ()
            tests+=1
            if sizev<length:
                assert len(set(labels_after(v,twin)))==1
            elif v!=good:
                assert len(set(labels_after(v,reps)))<d
            else:
                observed=set(zip(labels_after(v,range(q)),[phases[i] for i in range(q)]))
                assert len(observed)==d==len({z for z,p in observed})
                if d==k+1:assert all(z==((p-1)%d if p!=0 else k-1) if p!=k else z==k for z,p in observed)
                else:assert all(z==(p+k+1)%d for z,p in observed)
    return dict(d=d,k=k,windows=n,states=q,edges=2*n,shorter_and_tied_tests=tests,
                full=max(full.values()),positive=max(canonical.values()),common_length=length,
                table_sha=sha256(repr((row,vs)).encode()).hexdigest())
