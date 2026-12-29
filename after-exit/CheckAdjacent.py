# SPDX-License-Identifier: MIT
"""Independent small-order audit of the adjacent case and of the PN goal.

Run with Python 3.10+ as 'python -B CheckAdjacent.py 12'. The argument is
the bound on |V(H)|. The three special vertices x,y,u and the other end
v of the exceptional edge are distinguished. Only symmetry of the
underlying graphs is removed, before assigning marks.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from sys import argv
from CheckR import ALL, MARKS, FAR, IS_S, IS_M, STATES, mask, reach, solve


def graphs(n):
    # A vertices = 0 (x),...,k-1. B vertices = k (y),u,v,p,others.
    for k in range(3, n-3):
        m = n-k
        if 2*k > 3*m-3 or 2*m-2 > 3*k-1:
            continue
        perms = [(0,)+p for p in permutations(range(1, k))]
        cols = [list(combinations(range(1, k), size)) for size in range(4)]
        def relabel(a, p):
            c = [tuple(sorted(p[j] for j in col)) for col in a]
            return tuple(c[:4] + sorted(c[4:]))
        # y has degree 2, u uses x and uv, and neither p nor v is y.
        y = (1, 2)
        move = [p for p in perms if set(p[1:3]) == set(y)]
        one_or_two = cols[1] + cols[2]
        for t, v, q in product(cols[0]+cols[1], one_or_two, one_or_two):
            if set(t) & set(v):
                continue
            base = (y, (0,)+t, v, (0,)+q)
            orbit = {p: relabel(base, p) for p in move}
            if min(orbit.values()) != base:
                continue
            group = [p for p in move if orbit[p] == base]
            low = sum(map(len, base))
            if low + 2*(m-4) > 3*k-1 or low + 3*(m-4) < 2*k:
                continue
            for tail in combinations_with_replacement(sorted(cols[2]+cols[3]), m-4):
                a = base + tail
                if any(not 2 <= sum(j in c for c in a) <= 3 for j in range(1,k)):
                    continue
                if any(relabel(a,p) < a for p in group):
                    continue
                adj = [[] for _ in range(n)]
                for i, c in enumerate(a, k):
                    for j in c:
                        adj[i].append(j)
                        adj[j].append(i)
                u, v0 = k+1, k+2
                adj[u].append(v0)
                adj[v0].append(u)
                if any(len(reach(adj,(i,j))) < n for i,row in enumerate(adj)
                       for j in row if i < j):
                    continue
                marks = [j for j,row in enumerate(adj) if len(row) == 2 and j not in (0,k)]
                if not marks:
                    continue
                assert len(adj[0]) == len(adj[k]) == 2 and k not in adj[0]
                assert all(len(row) in (2,3) and len(set(row)) == len(row)
                           and all(i != v and not set(adj[v]).intersection(row) for v in row)
                           for i,row in enumerate(adj))
                yield adj,k,marks

def exit_state(t, low):
    return mask(lambda w: STATES[w[-1]][0] == 0 and
                STATES[w[-1]][1] == t and STATES[w[-1]][2] >= low)


def audit(adj,k,marks):
    domains = [ALL]*len(adj)
    for v,kind in marks:
        domains[v] &= MARKS[kind][2]
    def pair(domain):
        d = domains.copy()
        for v in (0,k):
            d[v] &= domain
        return solve(adj, d, range(len(d)))
    sat = pair(FAR[0])
    if not sat and not pair(IS_S):
        raise AssertionError(('Terminal alternative',adj,k,marks))
    root = len(adj)
    G = [row.copy() for row in adj]+[[0,k]]
    G[0].append(root)
    G[k].append(root)
    def root_ok(domain):
        return solve(G, domains + [domain], range(root+1))
    if sat:
        if not root_ok(IS_M):
            raise AssertionError(('Mixed exit missing',adj,k,marks))
        return 'sat+mixed'
    # At bit zero, sum 1 means a majority bit, sum 2 a minority bit.
    a, b = [next((c for c in (4,3,0) if root_ok(exit_state(t,c))),-1) for t in (1,2)]
    if max(a,b) != 4 or min(a,b) < 3:
        raise AssertionError(('Capacity failure',a,b,adj,k,marks))
    return 'mixed '+str((a,b))


def run(limit):
    total = Counter()
    for n in range(7, limit+1):
        stat = Counter()
        for adj,k,sites in graphs(n):
            stat['graphs'] += 1
            for tags in product('PN',repeat=len(sites)):
                stat['assignments'] += 1
                stat[audit(adj,k,list(zip(sites,tags)))] += 1
        total += stat
        print(n,dict(sorted(stat.items())),flush=True)
    print('totals',dict(sorted(total.items())),flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Please enable assertions.')
    run(int(argv[1]) if len(argv)>1 else 10)
