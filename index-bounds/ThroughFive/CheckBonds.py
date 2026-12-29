# SPDX-License-Identifier: MIT
"""Independent finite audit of the parity-obstruction lemma for up to three pins.

After all pins have been removed, contract each surviving component. A residual
node requests one bit, the total target parity plus the fixed incoming bits.
The new diagram retains only pin-to-pin and pin-to-residual edges. Enumerate
all such connected diagrams, including cases impossible in a simple cubic graph.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def parts(graph, deleted):
    unseen = set(range(len(graph))) - set(deleted)
    out = []
    while unseen:
        found = {unseen.pop()}
        frontier = list(found)
        while frontier:
            v = frontier.pop()
            for w in graph[v]:
                if w in unseen:
                    unseen.remove(w)
                    frontier.append(w)
                    found.add(w)
        out.append(found)
    return out


def diagrams(k):
    # Positions 0,...,k-1 are the pins. After removing them there are
    # 1 through k+1 components because each removed vertex has degree two.
    for n in range(1, k + 2):
        r = range(k, k+n)
        pairs = list(combinations_with_replacement(r, 2))
        for ends in product(pairs, repeat=k):
            yield n, [(i, v) for i,pair in enumerate(ends) for v in pair]
        if k == 2:  # Only in the two-pin regime can pins be adjacent.
            for a,b in product(r, repeat=2):
                yield n, [(0,1), (0,a), (1,b)]


def feasible(graph, edges, k):
    # Enumerate edge colorings directly, independent of the cut test.
    yes = set()
    for bits in product((0,1), repeat=len(edges)):
        sums = [0] * len(graph)
        for (v,w), bit in zip(edges, bits):
            sums[v] += bit
            sums[w] += bit
        if all(x in (0,2) for x in sums[:k]):
            yes.add((tuple(x//2 for x in sums[:k]), tuple(x%2 for x in sums[k:])))
    return yes


def separators(g, k):
    # Each deleted pin must have one edge into each shore. This includes
    # a one-pin separator when it disconnects a larger set of pins.
    for l in range(1,k+1):
        for cut in combinations(range(k), l):
            shores = parts(g, cut)
            if len(shores) == 2 and all(
                sum(v in shore for v in g[p]) == 1 for p in cut for shore in shores
            ):
                yield cut, shores


def inspect(k):
    count = Counter()
    for n, edges in diagrams(k):
        g = [[] for _ in range(k+n)]
        for a,b in edges:
            g[a].append(b)
            g[b].append(a)
        if len(parts(g, ())) != 1:
            continue
        assert all(len(g[p]) == 2 for p in range(k))
        count['diagrams'] += 1
        yes = feasible(g, edges, k)
        seps = list(separators(g,k))
        for need in product((0,1), repeat=n):
            if sum(need) % 2:
                continue  # parent boundary parity would already be false
            for force in product((0,1), repeat=k):
                count['inputs'] += 1
                hit = []
                for cut, sides in seps:
                    a,b = (sum(need[v-k] for v in s if v >= k)%2 for s in sides)
                    assert a == b
                    if a != sum(force[p] for p in cut)%2:
                        hit.append(len(cut))
                # Incompatible adjacent pins with connected remainder
                # are handled by explicitly exposing their joining edge.
                conflict = k == 2 and 1 in g[0] and force[0] != force[1]
                expose = conflict and n == 1
                if conflict and n == 2:
                    assert 1 in hit
                    count['adjacent_disconnected'] += 1
                assert ((force, need) in yes) == (not hit and not expose)
                if hit:
                    count['cut'+str(min(hit))] += 1
                elif expose:
                    count['adjacent_connected'] += 1
                else:
                    count['feasible'] += 1
    return dict(sorted(count.items()))


def check_multiplicities():
    # A repeated exterior label can distribute its bits in different ways.
    # A split through a mixed multiset must retain both parity possibilities.
    tests = 0
    for m in range(1,4):
        for bits in product((0,1), repeat=m):
            ones = sum(bits)
            for q in range(m+1):
                observed = {sum(bits[i] for i in sub)%2 for sub in combinations(range(m),q)}
                if q == m:
                    predicted = {ones%2}
                elif q == 0 or ones == 0:
                    predicted = {0}
                elif ones == m:
                    predicted = {q%2}
                else:
                    predicted = {0,1}
                assert predicted == observed
                tests += 1
    return tests


def check_parity():
    # For each shore, test the sigma filter against its parity equation.
    tests = 0
    for k in range(1,4):
        for q in range(0,21-k):
            for sigma, flip, want, extern in product((0,1),repeat=4):
                deficit = (sigma + flip*(q+k) + want + extern) % 2
                required = 1 ^ want ^ ((q+k)&flip) ^ extern
                assert deficit == int(required == sigma)
                tests += 1
                if k == 3 and not q and not extern:
                    side = 1-sigma  # empty old boundary, singleton opposite pins
                    assert deficit == int(want != (1 ^ side ^ flip))
    return tests


if __name__ == '__main__':
    for size in (1,2,3):
        print(size, 'pins', inspect(size))
    print('Repeated-label tests', check_multiplicities())
    print('Parity tests', check_parity())
    print('Bond checks passed.')
