"""Check the exported matrices independently of the generating program.

Every graph state receives an actual integer witness. Transitions use integer
triples modulo the next power. Table entries compare first marker distances.
Only Python's standard library is needed.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

BASE = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def read(name, expected):
    data = (BASE/name).read_bytes()
    assert sha256(data).hexdigest() == expected
    return json.loads(data)


def state(w):
    L, a, b, n = w
    def track(u):
        rem = (u+n) % L
        return (int(u % L == 0), (u % L + n % L)//L,
                int(rem == 0) + 2*int(rem == L-1))
    return (int(n >= L), int((a-b) % L == 0), track(a), track(b))


def integer_graph(k):
    start = (1, 0, 0, 1)
    witnesses = {state(start): start}
    order = [state(start)]
    edges = defaultdict(set)
    for source in order:
        L, a, b, n = witnesses[source]
        # j encodes both the next digit of n and a flag for the tail.
        # The residue n mod L remains fixed and the flag at L must agree.
        for j in (range(1,2*k) if n >= L else (0,)):
            n1 = n % L + j*L
            for x,y in product(range(k),repeat=2):
                new = k*L, a+x*L, b+y*L, n1
                target = state(new)
                edges[source].add(target)
                if target not in witnesses:
                    witnesses[target] = new
                    order.append(target)
    return order[0], edges, witnesses


def actual_table(w, Q):
    L, a, b, n = w
    P = Q*L
    da = [(-Q*a-i) % P for i in range(Q)]
    db = [(-Q*b-i) % P for i in range(Q)]
    return bytes(min(da[x],Q*n+z) == min(db[y],Q*n+z)
                 for x,y,z in product(range(Q),repeat=3))


def as_state(v):
    f,e,a,b = v
    return f,e,tuple(a),tuple(b)


def zero_count(k,s):
    if k > 2:
        return (2*s-1)**2
    return [0,1,4][s] if s < 3 else (2*s-3)**2


def target(k,s):
    if s == 0:
        return 1
    if k == 2:
        if s <= 4:
            return [1,3,12,51,154][s]
        c = [2,20,-71,61,12]
    elif k == 3:
        if s == 1:
            return 3
        c = [2,26,7,-65,30]
    else:
        c = [2,26,7,-41,24]
    top = sum(u*s**j for j,u in enumerate(reversed(c)))
    assert top % 6 == 0
    return top//6


def check(written, small):
    k = written["k"]
    start, edges, W = integer_graph(k)
    assert len(W) == written["NFA"] == 70
    labels = {q:{v:actual_table(w,q) for v,w in W.items()}
              for q in {1,4,min(k,4)}}
    sets = [frozenset(map(as_state, ss)) for ss in written["subset_members"]]
    assert len(set(sets)) == len(sets) == written["subsets"]
    assert sets[0] == {start}
    lookup = {s:i for i,s in enumerate(sets)}
    def after(U,q):
        groups = defaultdict(set)
        for v in U:
            for t in edges[v]:
                groups[labels[q][t]].add(t)
        return [frozenset(g) for g in groups.values()]
    reachable = {0}
    T = []
    beta = []
    for i,U in enumerate(sets):
        assert i in reachable
        row = Counter(lookup[x] for x in after(U,4))
        reachable.update(row)
        assert sorted(row.items()) == [tuple(t) for t in written["rows"][i]]
        T.append(row)
        beta.append(sum(len(after(x,1)) for x in after(U,min(k,4))))
    assert beta == written["tail"]
    assert sum(map(len,T)) == written["nonzero_entries"]
    # Columns C_j = T^j beta. Evaluate five differences by the binomial formula.
    shift = 3 if k == 2 else 0
    V = [beta]
    for _ in range(shift+5):
        V.append([sum(w*V[-1][j] for j,w in row.items()) for row in T])
    norms = []
    for m in range(shift+1):
        delta = [sum(c*V[m+t][i] for t,c in enumerate((-1,5,-10,10,-5,1)))
                 for i in range(len(sets))]
        norms.append(sum(abs(z) for z in delta))
    assert norms == written["norms"] and norms[-1] == 0
    values = [1,len(after(sets[0],1))+zero_count(k,1)]
    values += [column[0]+zero_count(k,s) for s,column in enumerate(V,2)]
    assert values[:-1] == written["initial"]
    assert values == [target(k,s) for s in range(len(values))]
    assert all(written[field] == x for field,x in small.items())
    return {"k":k, "graph_edges":sum(map(len,edges.values())),
            "verified_rows":len(T), "difference_norms":norms,
            "last_scalar_exponent":len(values)-1}


def main():
    data = read("matrices.json","9e4b74d38062f7697676197e3d479554ea12e54cc40d2bd3d5638a941e065ed3")
    brief = read("certificate.json","ad255bbb09bd69d783b5147c44bade6c65a7b5630e60b1bbe6607e9c9f970519")
    assert [r["k"] for r in data] == [r["k"] for r in brief] == list(range(2,10))
    print(json.dumps([check(r,b) for r,b in zip(data,brief)],indent=2))


if __name__ == "__main__":
    main()
