"""Small checks used in six.md. Only the standard library is required."""
from itertools import combinations

def pairings(V):
    if not V:
        yield frozenset()
        return
    for j in V[1:]:
        for rest in pairings([x for x in V[1:] if x not in (V[0],j)]):
            yield rest | {(V[0],j)}

all_pairs = frozenset(pairings(list(range(6))))
M = frozenset(((0,1),(2,3),(4,5)))
assert len(all_pairs)==15 and sum(not (m & M) for m in all_pairs)==8

def core(q):
    edges = [(0,1),(2,3),(4,5)]
    for i,(u,v) in enumerate([(0,2),(2,4),(4,0)]):
        for j in [0,1]:
            edges.extend([(6+2*i+j,u+j),(6+2*i+j,v+(j^(q and i==2)))])
    return edges

def signatures(q):
    edges = core(q)
    left = [set(range(3)) for i in range(12)]
    out=set()
    def go(i):
        if i==len(edges):
            t = [next(iter(left[i])) for i in range(6,12)]
            if all(t.count(c)==2 for c in range(3)):
                out.add(frozenset(tuple(a for a in range(6) if t[a]==c)
                                  for c in range(3)))
            return
        u,v=edges[i]
        for c in left[u] & left[v]:
            left[u].remove(c)
            left[v].remove(c)
            go(i+1)
            left[u].add(c)
            left[v].add(c)
    go(0)
    return out

for q in (0,1):
    S = signatures(q)
    assert S <= all_pairs
    R = all_pairs - S
    history=[len(R)]
    while R:
        R1 = {p for p in R if all(any(e in u and u!=p for u in R) for e in p)}
        assert len(R1)<len(R)
        R=R1
        history.append(len(R))
    print("core",q,"signatures",len(S),"pruning",history)

def has_odd_walk(S,root):
    T={root}
    for i in range(1,6):
        T={v for u in T for v in S if u!=v and u&v}
    return root in T

count=0
for t in combinations(all_pairs-{M},4):
    missing = set(t) | {M}
    if len(set().union(*missing))!=15:
        continue
    S = all_pairs - missing
    assert all(sum(e in v for v in S)==2 for u in S for e in u)
    assert all(has_odd_walk(S,u) for u in S)
    assert any(not (u&M) for u in S)
    count+=1
assert count==2
print("factorizations containing M",count,"five-step closed walks verified")
