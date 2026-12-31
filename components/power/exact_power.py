"""Exact state counts for factor equality of [k^s divides i].

Use python3 -IB exact_power.py to print the finite proof certificate.
Pass --matrices to include all reachable subsets and weighted rows.
Only integer arithmetic and the Python standard library are used.
"""
import json
import sys
from functools import lru_cache
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

# State (F, E, left, right). Each track is (Z, C, mask).
# In mask, bit 0 tests sum residue 0. Bit 1 tests sum residue L-1.
# At L=1 both bits hold.
INITIAL = (1, 1, (1, 0, 3), (1, 0, 3))

def track_next(k, track, digit, length_digit):
    zero, carry, mask = track
    high, low = divmod(digit + length_digit + carry, k)
    keep = int(low == 0) + 2*int(low == k-1)
    return (zero * int(digit == 0), high, mask & keep)

def successors(k, state):
    future, equal, left, right = state
    targets = set()
    for a,b,n in product(range(k),repeat=3):
        for next_future in (0,1):
            if future != int(n != 0 or next_future != 0):
                continue
            targets.add((next_future, equal*int(a == b),
                         track_next(k,left,a,n), track_next(k,right,b,n)))
    return targets

def graph(k):
    edges = {}
    todo = [INITIAL]
    while todo:
        state = todo.pop()
        if state in edges:
            continue
        edges[state] = successors(k,state)
        todo.extend(t for t in edges[state] if t not in edges)
    return edges

def clear(track, q, x, z):
    zero, carry, mask = track
    if zero and x == 0:
        return False
    if carry:
        return bool(mask & 1) and x == z == 0
    return not (mask & 2) or x+z <= q

@lru_cache(None)
def label(q,state):
    future, equal, left, right = state
    bits = 0
    for x,y,z in product(range(q),repeat=3):
        yes = (equal and x == y) or (not future and clear(left,q,x,z)
                                      and clear(right,q,y,z))
        bits = 2*bits + int(yes)
    return bits

def zero_count(k,s):
    assert s >= 1
    if k > 2:
        return (2*s-1)**2
    return (s if s<=2 else 2*s-3)**2

def exact(k,s):
    """Closed formula for all integer k >= 2 and s >= 0."""
    assert k >= 2 and s >= 0
    if s == 0:
        return 1
    if k == 2:
        if s < 5:
            return (0,3,12,51,154)[s]
        top = 2*s**4 + 20*s**3 - 71*s**2 + 61*s + 12
    elif k == 3:
        if s == 1:
            return 3
        top = 2*s**4 + 26*s**3 + 7*s**2 - 65*s + 30
    else:
        top = 2*s**4 + 26*s**3 + 7*s**2 - 41*s + 24
    assert top % 6 == 0
    return top // 6

def certificate(k,include_matrices):
    G = graph(k)
    # One outgoing edge per distinct table, retaining all possible next states.
    def moves(Q, subset):
        grouped = {}
        for old in subset:
            for new in G[old]:
                grouped.setdefault(label(Q,new),set()).add(new)
        return [tuple(sorted(grouped[l])) for l in sorted(grouped)]
    R = [(INITIAL,)]
    ids = {R[0]:0}
    rows = []
    tail = []
    i = 0
    while i < len(R):
        row = {}
        for successor in moves(4,R[i]):
            if successor not in ids:
                ids[successor] = len(R)
                R.append(successor)
            t = ids[successor]
            row[t] = row.get(t,0) + 1
        rows.append(sorted(row.items()))
        tail.append(sum(len(moves(1,H)) for H in moves(min(k,4),R[i])))
        i += 1
    def T(vector):
        return [sum(w*vector[j] for j,w in row) for row in rows]
    assert len(G)==70 and len(R)=={2:32,3:27,4:25}.get(k,23)
    # All coordinates, not just the initial component.
    d = tail[:]
    for _ in range(5):
        d = [u-v for u,v in zip(T(d),d)]
    norms = [sum(map(abs,d))]
    shift = 3 if k==2 else 0
    for _ in range(shift):
        d = T(d)
        norms.append(sum(map(abs,d)))
    assert d == [0]*len(R)
    # Verify all exceptions and five initial values in the polynomial range.
    values = [1, len(moves(1,R[0])) + zero_count(k,1)]
    vector = tail[:]
    for s in range(2,2+shift+5):
        values.append(vector[0] + zero_count(k,s))
        vector = T(vector)
    assert values == [exact(k,s) for s in range(len(values))]
    data = {"k":k, "NFA":len(G), "subsets":len(R),
            "nonzero_entries":sum(map(len,rows)), "norms":norms, "initial":values}
    if include_matrices:
        data.update(subset_members=R, rows=rows, tail=tail)
    return data

def main():
    if sys.argv[1:] not in ([],["--matrices"]):
        raise SystemExit("Only --matrices is supported")
    result = [certificate(k, bool(sys.argv[1:])) for k in range(2,10)]
    print(json.dumps(result,indent=None if sys.argv[1:] else 2))

if __name__ == "__main__":
    main()
