# SPDX-License-Identifier: MIT
"""Finite cubic boundary diagrams. A slot is specified by its vertex name.

The spin on an internal edge is shared. Capacity choices are checked by
propagating the actual words along the mixed components. There is no
test involving the proposed closed forms for a particular local layout.
"""
from collections import Counter
from functools import lru_cache
from itertools import product

S = (-1, 1)
WORDS = tuple(c for c in product(range(5), repeat=3)
              if min(c) == 0 and sum(c) == 4)
assert len(WORDS) == 12 and 2 + 6 * len(WORDS) == 74


def bits(n):
    return product(S, repeat=n)


class Diagram:
    """Names are one character each. An edge is a two-character string."""

    def __init__(self, edges, slots):
        self.edges = tuple(edges.split())
        self.slots = slots
        assert all(len(e) == 2 and e[0] != e[1] for e in self.edges)
        assert len(set(map(frozenset, self.edges))) == len(self.edges)
        names = ''.join(self.edges) + slots
        assert set(Counter(names).values()) == {3}
        self.vertices = tuple(sorted(set(names)))
        self.end = len(self.edges)
        self.ids = {v: tuple(i for i, e in enumerate(self.edges + tuple(slots))
                             if v in e) for v in self.vertices}
        self.arcs = {v: {} for v in self.vertices}
        for i, (v, w) in enumerate(self.edges):
            self.arcs[v][w] = self.ids[v].index(i)
            self.arcs[w][v] = self.ids[w].index(i)

    @lru_cache(maxsize=None)
    def capacities(self, mixed, charged):
        m = set(mixed)
        adj = {v: self.arcs[v].keys() & m for v in m}
        if any(len(a) > 2 for a in adj.values()):
            return False
        charges = {v: (j, cost) for v, j, cost in charged}
        assert len(charges) == len(charged)  # at most one mark per vertex
        unseen = set(mixed)
        for v in mixed:
            if v not in unseen or len(adj[v]) > 1:
                continue
            prev = None
            avail = {5}
            while v is not None:
                unseen.remove(v)
                nxt = next(iter(adj[v] & unseen), None)
                i = self.arcs[v].get(prev)
                j = self.arcs[v].get(nxt)
                k, cost = charges.get(v, (0, 0))
                avail = {c[j] if j is not None else 0
                         for c in WORDS if c[k] >= cost
                         and (i is None or max(avail) + c[i] >= 5)}
                if not avail:
                    return False
                prev, v = v, nxt
        # A mixed cycle has capacity at most 4 per vertex and needs 5 per edge.
        return not unseen

    def accepts(self, b, sums, marks=()):
        charges = []
        for j, tag in marks:
            assert tag in ('P', 'N') and 0 <= j < len(self.slots)
            v = self.slots[j]
            if abs(sums[v]) == 1:
                k = self.end + j
                cost = 1 + int((b[k] == sums[v]) == (tag == 'P'))
                charges.append((v, self.ids[v].index(k), cost))
        mixed = ''.join(v for v in self.vertices if abs(sums[v]) == 1)
        return self.capacities(mixed, tuple(charges))

    def solutions(self, mixed='', fixed=None):
        """Return all full spin assignments satisfying mandatory statuses.

        fixed maps slot indices to spins. Additional signs or requirements
        on isolated saturated contacts can be tested on the returned rows.
        """
        fixed = fixed or {}
        assert set(mixed) <= set(self.vertices)
        assert all(j in range(len(self.slots)) and v in S for j, v in fixed.items())
        seed = [0] * (self.end + len(self.slots))
        for j, v in fixed.items():
            seed[self.end + j] = v
        free = [i for i, v in enumerate(seed) if not v]
        for values in bits(len(free)):
            for i, spin in zip(free, values):
                seed[i] = spin
            sums = {v: seed[a] + seed[b] + seed[c]
                    for v, (a, b, c) in self.ids.items()}
            if any(abs(sums[v]) != 1 for v in mixed):
                continue
            if any(sums[v] == sums[w] for v, w in self.edges):
                continue
            if self.accepts(seed, sums):
                yield tuple(seed), sums
