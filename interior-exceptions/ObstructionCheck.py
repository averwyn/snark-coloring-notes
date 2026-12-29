# SPDX-License-Identifier: MIT
"""Checked examples for prescribed remainder parity. Run with python -B."""
from itertools import combinations, product

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


class Graph:
    def __init__(self):
        self.adj = []
        self.p = []

    def add(self, colors):
        v = len(self.p)
        for t in colors:
            self.p.append(int(t))
            self.adj.append(set())
        return v

    def join(self, a, b):
        assert a != b and a not in self.adj[b]
        self.adj[a].add(b)
        self.adj[b].add(a)

    def edges(self):
        return sorted((a, b) for a, row in enumerate(self.adj) for b in row if a < b)

    def verify(self, index):
        assert all(len(row) == 3 for row in self.adj)
        E = self.edges()
        for a, b in E:
            assert not self.adj[a] & self.adj[b]
            seen = {a}
            queue = [a]
            for x in queue:
                for y in self.adj[x] - seen:
                    if x == a and y == b:
                        continue
                    seen.add(y)
                    queue.append(y)
            assert len(seen) == len(self.p)
        M = [(x, y) for x, y in E if self.p[x] == self.p[y]]
        D = {x for e in M for x in e}
        assert len(M) == index and len(D) == 2 * index
        assert {self.p[x] for x in D} == {0, 1}
        assert all(len(row & D) <= 1 for row in self.adj)
        return D

    def weighting(self, string):
        E = self.edges()
        assert len(string) == len(E) and set(string) <= {'0', '1'}
        sums = [0] * len(self.p)
        for (a, b), bit in zip(E, map(int, string)):
            sums[a] += bit
            sums[b] += bit
        assert all(sums[x] != sums[y] for x, y in E)
        return {x for x, s in enumerate(sums) if s % 2 != self.p[x]}

    def tait(self):
        E = self.edges()
        used = [set() for _ in self.adj]
        def rec(i):
            if i == len(E):
                return True
            a, b = E[i]
            for color in {0, 1, 2} - used[a] - used[b]:
                used[a].add(color)
                used[b].add(color)
                if rec(i + 1):
                    return True
                used[a].remove(color)
                used[b].remove(color)
            return False
        return rec(0)

    def cuts(self, bound):
        # Enumerate every cut of deficit at most bound, up to complementation.
        order = [0]
        while len(order) < len(self.p):
            left = set(range(len(self.p))) - set(order)
            order.append(max(left, key=lambda v: (len(self.adj[v] & set(order)), -v)))
        q = [None] * len(order)
        def rec(i, cost):
            if cost > bound:
                return
            if i == len(q):
                yield tuple(q)
                return
            v = order[i]
            for b in range(1 if i == 0 else 2):
                q[v] = b
                yield from rec(i + 1, cost + sum(q[x] == b for x in self.adj[v]))
            q[v] = None
        return sorted(rec(0, 0))


def small():
    g = Graph()
    g.add([0, 0, 1, 1] * 3)
    for i in (0, 4):
        for x, y in product((0, 1), (2, 3)):
            g.join(i + x, i + y)
        g.join(8, i + 2)
        g.join(9, i + 3)
        g.join(10 + i // 4, i)
        g.join(10 + i // 4, i + 1)
    g.join(8, 9)
    g.join(10, 11)
    return g


def check12():
    g = small()
    g.verify(2)
    assert g.tait()
    E = g.edges()
    cuts = g.cuts(2)
    assert len(cuts) == 3 and cuts[0] == tuple(g.p)
    H = []
    for i, p in enumerate(cuts):
        D = {x for e in E if p[e[0]] == p[e[1]] for x in e}
        assert len(D) == 4
        assert all(len(g.adj[x] & D) <= 1 for x in range(12) if x not in D)
        assert all(len(g.adj[x] & D) <= 1 for x in D) == (i == 0)
        H.append(set(range(12)) - D)
    total = 0
    good = [0] * len(cuts)
    for w in product((0, 1), repeat=18):
        s = [0] * 12
        for (a, b), bit in zip(E, w):
            s[a] += bit
            s[b] += bit
        if all(s[a] != s[b] for a, b in E):
            total += 1
            for i, q in enumerate(cuts):
                good[i] += all(s[x] % 2 == q[x] for x in H[i])
    assert total == 72 and good == [0, 16, 16]
    print("12 vertices | maximum cuts 3 | valid weightings 72 | preserving H", good)


# The order of the four squares is 10, 00, 11, 01.
# A terminal j has slots 2*j and 2*j+1.
SLOTS = ((2, 5, 10, 9), (0, 4, 13, 15), (3, 7, 12, 14), (1, 6, 8, 11))


def cube(g, u, v, reverse=False):
    # Delete edge 0-1 of the three-dimensional cube.
    t = g.p[u] ^ 1 ^ reverse
    a = g.add(t ^ (j.bit_count() % 2) for j in range(8))
    for i, j in combinations(range(8), 2):
        if (i, j) != (0, 1) and (i ^ j).bit_count() == 1:
            g.join(a + i, a + j)
    g.join(a, u)
    g.join(a + 1, v)


def four(g, opened=False, reverse=False):
    # L = 01, R = 23, S_0 = 67, S_1 = 45, relative to a.
    a = g.add(q ^ reverse for q in [0] * 4 + [1] * 4 + [1, 1, 0, 0] * 4)
    for j in range(0, 8, 2):
        g.join(a + j, a + j + 1)
    for i, slots in enumerate(SLOTS):
        b = a + 8 + 4 * i
        for j, slot in enumerate(slots):
            if opened and i == j == 0:
                cube(g, a + slot // 2, b)
            else:
                g.join(a + slot // 2, b + j)
        for x, y in product((0, 1), (2, 3)):
            if not (opened and (i, x, y) == (0, 0, 2)):
                g.join(b + x, b + y)
    return (a + 10, a + 8) if reverse else (a + 8, a + 10)


def modes(side):
    # A contact on the other side must admit some unequal sum.
    out = []
    for m, a, b, c, d in product((0, 1), repeat=5):
        u, v = m + a + b, m + c + d
        legs = ((a, u), (b, u), (c, v), (d, v))
        if u != v and all(any((x + i) % 2 != side and x + i != s
                              for i in range(3)) for x, s in legs):
            out.append(legs)
    assert len(out) == 6
    return out


def boundary(index, legs, opened):
    # Bits a,c on the two halves of the omitted edge, then three inner edges.
    for a, c, x, y, z in product((0, 1), repeat=5):
        if not opened and a != c:
            continue
        contacts = [legs[j] for j in SLOTS[index]]
        s = [u + row[0] for u, row in zip((a + x, y + z, c + y, x + z), contacts)]
        if all(t % 2 == int(j < 2) and t != contacts[j][1] for j, t in enumerate(s)):
            yield a, c, s[0], s[2]


def check24():
    g = Graph()
    four(g)
    g.verify(4)
    assert g.cuts(4) == [tuple(g.p)]
    assert g.tait()
    g.weighting("000010000101011000011111101001110101")
    signatures = set()
    for blocks in product(*(modes(side) for side in (0, 0, 1, 1))):
        legs = sum(blocks, ())
        if all(any(boundary(i, legs, False)) for i in (1, 2, 3)):
            signatures.update(boundary(0, legs, True))
    assert signatures == {(0, 1, 1, 2), (1, 0, 3, 0), (1, 0, 3, 2)}
    assert all(a != c for a, c, _, _ in signatures)
    print("24 vertices | maximum cuts 1 | preserving H 0 | open signatures", sorted(signatures))


def petersen_piece(g):
    # The six two-subsets outside the independent star.
    V = list(combinations(range(4), 2))
    a = g.add([0] * 6)
    for j in range(3):
        assert not set(V[j]) & set(V[5 - j])
        g.join(a + j, a + 5 - j)
    for i in range(4):
        neighbors = [a + j for j, s in enumerate(V) if i in s]
        if i == 0:
            # Cube minus vertex 0 and edge 3-7.
            b = g.add(j.bit_count() % 2 for j in range(1, 8)) - 1
            for j, k in combinations(range(1, 8), 2):
                if (j, k) != (3, 7) and (j ^ k).bit_count() == 1:
                    g.join(b + j, b + k)
            for u, v in zip(neighbors, (1, 2, 4)):
                g.join(u, b + v)
            ports = (b + 7, b + 3)
        else:
            b = g.add([1, 1, 1, 0, 0])
            for u, v in product(range(b, b + 3), range(b + 3, b + 5)):
                g.join(u, v)
            for j, u in enumerate(neighbors):
                g.join(u, b + j)
    return ports


def large(switched):
    g = Graph()
    g.add([0, switched, 1, 1 ^ switched])
    g.join(0, 1)
    g.join(2, 3)
    cube(g, 0, 3)
    cube(g, 1, 2, switched)
    cube(g, 1, 3)
    a, b = four(g, opened=True)
    c, d = petersen_piece(g)
    e, f = four(g, opened=True, reverse=True)
    for x, y in ((0, a), (b, c), (d, e), (f, 2)):
        g.join(x, y)
    return g


def cut_check():
    # The induced two-port graphs, excluding both external edges.
    r = Graph()
    four(r)
    r.adj[8].remove(10)
    r.adj[10].remove(8)
    q = Graph()
    a, b = petersen_piece(q)
    for name, graph, u, v, d in (("F-", r, 8, 10, 4), ("Q-", q, a, b, 3)):
        edges = graph.edges()
        values = [d + 2, d + 2]
        for cut in graph.cuts(d + 1):
            k = int(cut[u] == cut[v])
            values[k] = min(values[k], sum(cut[x] == cut[y] for x, y in edges))
        assert values == [d, d + 1]
        print(name, "| opposite and equal port deficits", values)

    pet = Graph()
    pairs = list(combinations(range(5), 2))
    pet.add(int(4 in e) for e in pairs)
    for i, j in combinations(range(10), 2):
        if not set(pairs[i]) & set(pairs[j]):
            pet.join(i, j)
    assert not pet.tait() and not pet.cuts(2) and pet.cuts(3)


def check120():
    g = large(False)
    g.verify(13)
    # At the four root vertices test all terminal modes on the two labels.
    possible = []
    for left, right in product(modes(0), modes(1)):
        if all(left[2 * i + j][0] == right[2 * j + i][0]
               for i, j in ((0, 1), (1, 0), (1, 1))):
            possible.append((left[0][1], right[0][1]))
    assert sorted(possible) == [(2, 0), (3, 1)]
    h = large(True)
    assert g.edges() == h.edges()
    D = h.verify(13)
    flips = h.weighting(
        "000101111001110000100110101101010001010011010111011001001110"
        "011010010100000100010001001000100000001100111101010001101010"
        "001010000000001000100110001100011100001111101001011010000010")
    assert flips == {5, 29, 89} and flips <= D
    print("120 vertices | blocked root sum pairs", sorted(possible),
          "| switched cut changes", sorted(flips))


if __name__ == "__main__":
    check12()
    check24()
    cut_check()
    check120()
