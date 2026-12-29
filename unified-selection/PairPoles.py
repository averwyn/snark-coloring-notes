"""Exhaustive local certificates and direct global checks for PairPoles.md.

Uses only the Python standard library. Run python -B PairPoles.py.
"""
from itertools import combinations, product
from collections import deque

V = list(combinations(range(5), 2))
E = [(i, j) for i, j in combinations(range(10), 2) if set(V[i]).isdisjoint(V[j])]
P = {"A": (8, 9, 3, 6), "B": (0, 7, 1, 5), "C": (0, 7, 1, 6)}
D = {"A": [e for e in E if not set(e).intersection((0, 7))],
     "B": [e for e in E if e not in ((0, 7), (1, 5))],
     "C": [e for e in E if e not in ((0, 7), (1, 6))]}
T = {"A": "0112 0121 1012 1021 1201 1210 2101 2110",
     "B": "0101 0110 0202 0220 1001 1010 1111 1212 1221 2002 2020 2112 2121",
     "C": "0102 0110 0120 0201 1001 1021 2001 2110"}


def certificate(k):
    graph, ports = D[k], P[k]
    verts = {i for e in graph for i in e}
    assert all(sum(v in e for e in graph) == 3 - (v in ports) for v in verts)
    table = {}
    for bits in product(range(2), repeat=len(graph)):
        s = [0] * 10
        for (u, v), b in zip(graph, bits):
            s[u] += b
            s[v] += b
        if all(s[u] != s[v] for u, v in graph):
            key = ''.join(str(s[i]) for i in ports)
            table.setdefault(key, bits)
    assert sorted(table) == T[k].split()
    return table


def check_petersen():
    # Every edge cut with both sides of size >= 2 has size >= 4.
    for mask in range(1, 1023):
        a = [bool(mask >> i & 1) for i in range(10)]
        assert sum(a[i] != a[j] for i, j in E) >= (4 if 2 <= sum(a) <= 8 else 3)
    used = [0] * 10

    def colorable(h):
        if h == len(E):
            return True
        i, j = E[h]
        for c in (1, 2, 4):
            if (used[i] | used[j]) & c == 0:
                used[i] ^= c
                used[j] ^= c
                if colorable(h + 1):
                    return True
                used[i] ^= c
                used[j] ^= c
        return False
    assert not colorable(0)


def assemble(kinds, links, tables):
    """Return a directly checked weighting, or None outside the sufficient criterion.

    Local ports are indexed by 4*i through 4*i+3 in the order of P[kinds[i]].
    """
    n = len(kinds)
    partner, far, link = {}, set(), {}
    for i, k in enumerate(kinds):
        a = 4 * i
        for u in range(a, a + 4):
            partner[u] = u ^ (2 if k == "C" else 1)
        if k == "C":
            far.update((a, a + 2))
    for u, v in links:
        assert u not in link and v not in link and u // 4 != v // 4
        link[u], link[v] = v, u
    assert set(link) == set(partner)
    circuits, owner = [], {}
    for start in range(4 * n):
        if start in owner:
            continue
        seq = []
        u = start
        while u not in owner:
            v = partner[u]
            owner[u] = owner[v] = len(circuits)
            seq.append((u, v))
            u = link[v]
        assert u == start
        # Prefer a nonfar starting pair, when one exists.
        j = next((j for j, (u, _) in enumerate(seq) if u not in far), 0)
        circuits.append(seq[j:] + seq[:j])
    rev = [[] for _ in circuits]
    order = deque()
    witness = {}
    for ci, seq in enumerate(circuits):
        if seq[0][0] in far:
            continue
        if sum(u in far for u, v in seq) % 2 == 0:
            order.append(ci)
            witness[ci] = None
        else:
            for u, v in seq:
                if u in far:
                    rev[owner[u ^ 1]].append((ci, u))
    labels = {}
    while order:
        ci = order.popleft()
        seq = circuits[ci]
        x = witness[ci]
        # Along the pair sequence keep the same first bit, except flip
        # after every far pair. Skip the flip after the witness pair.
        phase = 0
        for u, v in seq:
            if u == x:
                break
            phase ^= (u in far)
        if x is not None:
            # F left default is the complement of the corresponding N bit.
            phase ^= 1 - labels[x ^ 1]
        start_phase = phase
        for u, v in seq:
            if u not in far:
                labels[u], labels[v] = phase, 1 - phase
            elif u != x:
                phase ^= 1
        assert start_phase == phase
        for other, u in rev[ci]:
            if other not in witness:
                witness[other] = u
                order.append(other)
    if set(labels) != set(link) - far:
        return None
    for u in far:
        labels[u] = 1 - labels[u ^ 1]
    for i, k in enumerate(kinds):
        if k == "A":
            a = 4 * i
            labels[a + labels[a]] = 2

    def conflict(e):
        return labels[e[0]] == labels[e[1]]

    for seq in circuits:
        if seq[0][0] in far:
            for u, v in seq:
                if conflict((v, link[v])):
                    labels[v] = 2
            continue
        i = 0
        while i < len(seq):
            j = i + 1
            while j < len(seq) and seq[j][0] in far:
                j += 1
            edges = [(v, link[v]) for u, v in seq[i:j]]
            gap = next(k for k, e in enumerate(edges) if not conflict(e))
            for k, e in enumerate(edges):
                if conflict(e):
                    labels[e[int(k < gap)]] = 2
            i = j

    def vertex(u):
        i, p = divmod(u, 4)
        return (i, P[kinds[i]][p])

    weights = {(vertex(u), vertex(v)): 0 for u, v in links}
    for i, k in enumerate(kinds):
        state = ''.join(str(labels[4 * i + j]) for j in range(4))
        for (u, v), b in zip(D[k], tables[k][state]):
            weights[((i, u), (i, v))] = b
    s, d = {}, {}
    for e, b in weights.items():
        for u in e:
            s[u] = s.get(u, 0) + b
            d[u] = d.get(u, 0) + 1
    assert set(d.values()) == {3}
    assert all(s[u] != s[v] for u, v in weights)
    return weights


def matchings(ports):
    if not ports:
        yield []
        return
    u = ports[0]
    for j, v in enumerate(ports):
        if u // 4 != v // 4:
            for rest in matchings(ports[1:j] + ports[j+1:]):
                yield [(u, v)] + rest


if __name__ == "__main__":
    check_petersen()
    tables = {k: certificate(k) for k in D}
    for k in tables:
        print(k, ' '.join(sorted(tables[k])))
    for n in (2, 3):
        tested = solved = 0
        for joins in matchings(list(range(4*n))):
            for kinds in product("ABC", repeat=n):
                tested += 1
                solution = assemble(kinds, joins, tables)
                solved += solution is not None
                assert "C" in kinds or solution is not None
        print(n, "blocks:", solved, "certificates among", tested, "labelled assemblies")
    for n in [3, 4, 5, 10, 101, 1000]:
        # A doubled cycle with A and B conflicting in any Tait coloring.
        # Each C has its N pair on the left and its F pair on the right.
        kinds = "AB" + "C" * (n-2)
        left = [(4*i, 4*i+1) if k != "C" else (4*i+1, 4*i+3)
                for i, k in enumerate(kinds)]
        right = [tuple(u ^ (2 if k != "C" else 1) for u in left[i])
                 for i, k in enumerate(kinds)]
        joins = [e for i in range(n) for e in zip(right[i], left[(i+1) % n])]
        assert assemble(kinds, joins, tables)
        print("Checked doubled cycle on", n, "blocks")
