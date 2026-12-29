# SPDX-License-Identifier: MIT
"""Construct at most one interior exception, or test a separated set of centers."""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter


def graph(p,E,b):
    g = [set() for _ in p]
    assert set(p)<= {0,1} and set(b.values()) <= {0,1}
    for u,v in E:
        assert 0<=u<v<len(p) and p[u]!=p[v] and u not in g[v]
        g[u].add(v)
        g[v].add(u)
    assert set(b)=={v for v,row in enumerate(g) if len(row)==2}
    assert all(2<=len(row)<=3 for row in g)
    return g


def edge(a,b):
    return (a,b) if a<b else (b,a)


def fixed(p,g,b,Z):
    # For the test of a separated Z. All vertices are numbered 0..n-1.
    w = {}
    blocked = set()
    for v in Z:
        N = g[v] | {v}
        if v in b or N & blocked or any(g[u] & blocked for u in N):
            raise ValueError("Centers must be cubic and pairwise at distance at least four.")
        blocked.update(N)
    for v in Z:
        for u in g[v]:
            if b.get(u,p[v]) != p[v]:
                return None
            w[edge(u,v)] = 1-p[v]
            for a in g[u]-{v}:
                w[edge(u,a)] = p[v]
    todo = set(range(len(p))) - blocked
    while todo:
        root = todo.pop()
        parent = {}
        Q = [root]
        for v in Q:
            for u in sorted(g[v]):
                if u in todo:
                    todo.remove(u)
                    parent[u] = v
                    Q.append(u)
                elif u not in blocked and parent.get(v)!=u:
                    w[edge(u,v)] = 0
        for u in reversed(Q):
            need = (p[u]+b.get(u,0)+sum(w.get(edge(u,v),0) for v in g[u])) % 2
            if u in parent:
                w[edge(u,parent[u])] = need
            elif need:
                return None
    s = [b.get(v,0)+sum(w[edge(u,v)] for u in g[v]) for v in range(len(p))]
    assert {v for v,t in enumerate(s) if p[v]!=t%2} == set(Z)
    assert all(s[u]!=s[v] for u,v in w)
    return w


def choose(p,E,b):
    """Input is connected. Return an edge dictionary or None."""
    g = graph(p,E,b)
    if (sum(p)+sum(b.values()))%2 == 0:
        return fixed(p,g,b,set())
    for i in range(len(p)):
        if i not in b:
            w = fixed(p,g,b,{i})
            if w is not None:
                return w
    return None


def small():
    # Sorted binary rows and columns retain a lexicographically maximal matrix.
    for a in range(2,5):
        for d in range(a,5):
            parts = [z for size in (2,3) for z in combinations(range(d),size)]
            for rows in combinations_with_replacement(parts,a):
                columns = [tuple(int(j in row) for row in rows) for j in range(d)]
                if any(sum(z) not in (2,3) for z in columns) or columns!=sorted(columns,reverse=True):
                    continue
                E = [(i,j+a) for i,row in enumerate(rows) for j in row]
                Q = [0]
                for v in Q:
                    for x,y in E:
                        if v in (x,y) and x+y-v not in Q:
                            Q.append(x+y-v)
                if len(Q)!=a+d:
                    continue
                yield [0]*a+[1]*d, E


def audit():
    tally = Counter()
    for p,E in small():
        tally["matrices"]+=1
        H = [v for v in range(len(p)) if sum(v in e for e in E)==2]
        V = set(range(len(p)))
        successful = set()
        for bits in product((0,1), repeat=len(E)+len(H)):
            tally["words"]+=1
            s = [0]*len(p)
            for (a,d),z in zip(E,bits):
                s[a]+=z
                s[d]+=z
            for i,t in zip(H,bits[len(E):]):
                s[i]+=t
            if all(s[x]!=s[y] for x,y in E):
                Z = frozenset(i for i in V if s[i]%2!=p[i])
                successful.add((bits[len(E):],Z))
        for word in product((0,1),repeat=len(H)):
            b = dict(zip(H,word))
            g = graph(p,E,b)
            U = V-set(H)
            ok = False
            for k in range(len(U)+1):
                for Z in combinations(sorted(U),k):
                    try:
                        w = fixed(p,g,b,set(Z))
                    except ValueError:
                        continue
                    assert (w is not None) == ((word,frozenset(Z)) in successful), (p,E,b,Z,w)
                    tally["separated_tests"]+=1
                    if k<=1 and w is not None:
                        ok=True
            assert (choose(p,E,b) is not None) == ok
            tally["boundary_tests"]+=1
            if not ok:
                q = len(H)
                assert q>=3 and len(p)<=15*(q-2)
                if q==3:
                    assert len(p)==5 and sum(b[v]==p[v] for v in H)==2
    print("local cross-check",sorted(tally.items()))
    assert tally == dict(matrices=27, words=459008, boundary_tests=978, separated_tests=2568)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    audit()
