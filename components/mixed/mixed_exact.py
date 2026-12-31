"""Exact state count for p=m*k**s with m>=2 and gcd(m,k)=1.
For H=k**s>=3 the coefficients are computed in expected O(m^2)
arithmetic operations without constructing the p-state generator.
For H=1,2 use a separate finite computation of positive residuals.
"""
from math import gcd
from itertools import product

def scales(k,m):
    r=k
    while r<m:
        yield r
        r*=k

def cut_counts(k,m,N):
    """One-sided type counts for n=1,...,N. Return S,E,F."""
    if not N: return (0,0,0)
    s,e,f=set(),set(),set()
    for r in scales(k,m):
        h=1+(r*(N+1)%m)//r
        t=min(h,m//r)
        s.update((t-1,t,t+1))
        e.update((h,t+1))
        f.update((t,t+1))
    return tuple(1+sum(2<=x<=N for x in row) for row in (s,e,f))

def general_signature(m,r,a,b,n):
    """Both starts and endpoints ordinary, H>=3."""
    if r*n>=m: return None
    t=r+((-r*(a+1))%m)
    v=r+((-r*(b+1))%m)
    u=t-r*n
    w=v-r*n
    h=min(r,u,w,m-r*n)
    if h<=0: return None
    return (h,max(t-m,0),max(v-m,0),min(u,r+h),min(w,r+h))

def gaps(m,r,d):
    shift= -r*d%m
    for i in range(0,r*m,m):
        if shift:
            yield i,i+shift
            yield i+shift,i+m
        else:
            yield i,i+m

def ordinary_count(k,m):
    rs=tuple(scales(k,m))
    ans=0
    for d in range(m):
        for r in (1,*rs):
            words=set()
            for lo,hi in gaps(m,r,d):
                i=lo//r; j=hi//r
                for a,v in product((i,i+1),(j-2,j-1,j)):
                    n=v-a; b=(a+d)%m
                    if n<1 or min(a,b)<1 or max(a,b)+n>m-2: continue
                    sig=general_signature(m,r,a,b,n)
                    if sig is None or general_signature(m,k*r,a,b,n) is not None:
                        continue
                    words.add(sig)
            ans+=len(words)
    return ans

def weights(k,m):
    assert k>=2 and m>=2 and gcd(k,m)==1
    A,B,B2=cut_counts(k,m,m-2)
    assert B==B2
    S=E=F=0
    for N in range(1,m-2):
        s,e,f=cut_counts(k,m,N)
        S+=s; E+=e; F+=f
    D=ordinary_count(k,m)
    return A,B,S,E,F,D

def polynomial(k,m,counts=None):
    """Descending coefficients for six times the eventual polynomial."""
    A,B,S,E,F,D=weights(k,m) if counts is None else counts
    L=S+E+F
    if k==2:
        return (2,8*m+12,36*m-71+6*A+12*B,
                10*m-21+12*A-18*B+12*L,
                6*(m*m-5*m+11-A+3*B+2*S-2*F+D))
    return (2,8*m+18,42*m-17+6*A+12*B,
            40*m-99+12*A+6*B+12*L,
            6*(m*m-5*m+6-A+2*S+D))

def evaluate(coeff,s):
    a=0
    for c in coeff:a=a*s+c
    assert a%6==0
    return a//6

def small_table(p,q,d,a,n):
    """Table modulo its fixed alignment matching, by row and column projections."""
    if n*q>=p:return ()
    def limits(i):
        nxt=q+(-q*(i+1))%p
        return (max(0,nxt-p+1),nxt-q*n)
    la,ua=limits(a); lb,ub=limits(a+d)
    rows=[]
    for z in range(q):
        ah,bh=min(q-1,ua-z),min(q-1,ub-z)
        if la>ah or lb>bh:break
        u=v=-1
        if la==ah:
            v=(la-q*d)%p
            if v>bh or v<lb:v=-1
        if lb==bh:
            u=(lb+q*d)%p
            if u>ah or u<la:u=-1
        if u==la==ah:break
        # Drop aligned singleton branches at a boundary.
        rows.append((la+(u==la),ah-(u==ah),lb+(v==lb),bh-(v==bh)))
    return tuple(rows)

def small(k,m,s):
    H=k**s; p=H*m
    assert H<=2
    if p==2:return 4
    qs=(1,*scales(k,p))
    total=m*m
    for rem in range(m):
        seen=set()
        for d in range(rem,p,m):
            def record(a,n):
                # The alignment pattern is known except at Q=1 if H=2.
                answer=d==0 or min((-a)%p,(-a-d)%p)>=n
                seen.add((answer,tuple(small_table(p,q,d,a,n) for q in qs[1:])))
            record(0,p)
            for q in qs:
                for lo,hi in gaps(p,q,d):
                    i=(lo+1)//q
                    j=hi//q
                    for a,v in product((i,i+1),(j-2,j-1,j)):
                        if a<v:record(a,v-a)
        total+=len(seen)
    return total

def exact(k,m,s):
    assert k>=2 and m>=2 and gcd(k,m)==1 and s>=0
    if k**min(2,s)<3:return small(k,m,s)
    return evaluate(polynomial(k,m),s)+({2:4,3:2}.get(s,0) if k==2 else 0)

if __name__=='__main__':
    import sys
    if len(sys.argv)!=4:raise SystemExit('Usage: python3 -IB mixed_exact.py k m s')
    print(exact(*map(int,sys.argv[1:])))
