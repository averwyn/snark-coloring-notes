"""Exact decision and construction for a fixed independent set in a cubic graph.

No dependencies. Vertices are numbered from 0. A row (mask, rhs) is over GF(2).
Only the family with maximum rank deficiency is searched exponentially.
"""
from itertools import combinations
from collections import deque
from functools import reduce
from operator import xor
from dataclasses import dataclass


def require(ok):
    if not ok:
        raise ValueError("failed internal consistency check")


def eliminate(pivots, v, a=0):
    while v:
        i = v.bit_length() - 1
        if i not in pivots:
            break
        w, b = pivots[i]
        v ^= w
        a ^= b
    return v, a


def extend(pivots, equations):
    table = dict(pivots)
    for v, bit in equations:
        v, bit = eliminate(table, v, bit)
        if v:
            table[v.bit_length() - 1] = (v, bit)
        elif bit:
            return None
    return table


def indices(mask):
    while mask:
        lo = mask & -mask
        yield lo.bit_length() - 1
        mask ^= lo


def independent(families, capacities):
    """Maximize independent rows subject to upper bounds per family.

    Return a list (family, generator index) and the reachable families
    from the final failed augmentation. The latter maximize deficiency.
    """
    chosen = []
    while True:
        space = {}
        room = list(capacities)
        for pos, (i, j) in enumerate(chosen):
            v, a = eliminate(space, families[i][j], 1 << pos)
            require(v)
            space[v.bit_length() - 1] = (v, a)
            room[i] -= 1
        require(min(room, default=0) >= 0)
        parent = {i: None for i, r in enumerate(room) if r}
        queue = deque(parent)
        augmented = False
        while queue:
            i = queue.popleft()
            for j, gen in enumerate(families[i]):
                residue, expression = eliminate(space, gen)
                if residue:
                    chosen.append((i, j))
                    while parent[i] is not None:
                        i, gen_id, pos = parent[i]
                        chosen[pos] = (i, gen_id)
                    augmented = True
                    queue.clear()
                    break
                for pos in indices(expression):
                    nxt = chosen[pos][0]
                    if nxt not in parent:
                        parent[nxt] = (i, j, pos)
                        queue.append(nxt)
        if not augmented:
            return chosen, sorted(parent)
        # An augmentation exits the inner loop, then the queue is empty.
        # The next pass needs to rebuild the pivots.

@dataclass
class Piece:
    vertices: tuple
    side: dict
    links: list
    cycle: bool

    def affine(self, mask, rhs):
        v = 0
        for k in indices(mask):
            s, t = self.links[k]
            v ^= 1 << s
            rhs ^= self.side[t]
        return v, rhs

    def basis(self):
        m = len(self.links)
        # Star differences against the last coordinate. If m is even,
        # discard one since the sum of all of them is the mandatory row.
        return [(1 << i) | (1 << (m-1)) for i in range(m-1-int(m % 2 == 0))]

    def mandatory(self):
        m = len(self.links)
        if self.cycle:
            for i in range(1, m):
                yield self.affine(1 | (1 << i), 0)
        elif m % 2 == 0:
            yield self.affine((1 << m)-1, 1)

    def lock(self, exception):
        for i in range(1, len(self.links)):
            yield self.affine(1 | (1 << i), int(exception in (0, i)))

    def pair(self, i, j):
        yield self.affine((1 << i) | (1 << j), 1)
        rest = [k for k in range(len(self.links)) if k not in (i, j)]
        for k in rest[1:]:
            yield self.affine((1 << k) | (1 << rest[0]), 0)


def pieces(adj, S):
    todo = set(range(len(adj))) - S
    out = []
    while todo:
        root = min(todo)
        side = {root: 0}
        queue = [root]
        links = []
        for v in queue:
            todo.remove(v)
            for x in sorted(adj[v]):
                if x in S:
                    links.append((x, v))
                elif x not in side:
                    side[x] = 1 ^ side[v]
                    queue.append(x)
                elif side[v] == side[x]:
                    return None
        if len(links) not in (len(queue), len(queue)+2):
            return None
        out.append(Piece(tuple(queue), side, links, len(links) == len(queue)))
    return out


def project(space, v):
    # Reduce every pivot, including those below a free coordinate.
    for i in sorted(space, reverse=True):
        if (v >> i) & 1:
            v ^= space[i][0]
    return v


def finish(space, trees):
    """Choose hyperplanes using one independent transversal in the dual kernel."""
    basis = []
    elimination = {i: (v, 0) for i, (v, _) in space.items()}
    kernel = []
    for tree in trees:
        here = []
        for mask in tree.basis():
            value = tree.affine(mask, 0)[0]
            v, tag = eliminate(elimination, value, 1 << len(basis))
            here.append((mask, len(basis)))
            basis.append(mask)
            if v:
                elimination[v.bit_length() - 1] = (v, tag)
            else:
                kernel.append(tag)
        tree.here = here
    options, forms = [], []
    for t in trees:
        opts = list(combinations(range(len(t.links)), 2))
        options.append(opts)
        row = []
        for i, j in opts:
            p = (1 << i) | (1 << j)
            form = sum(1 << bit for mask, bit in t.here if (p & mask).bit_count() % 2)
            row.append(sum(((k & form).bit_count() % 2) << x
                           for x, k in enumerate(kernel)))
        forms.append(row)
    matched, _ = independent(forms, [1]*len(trees))
    require(len(matched) == len(kernel))
    selected = dict(matched)
    for i, t in enumerate(trees):
        space = extend(space, t.pair(*options[i][selected.get(i, 0)]))
        require(space is not None)
    return space


def edge(i, j):
    return (min(i, j), max(i, j))


def reconstruct(adj, S, components, values):
    bits = {edge(s, v): (values >> s) & 1 for s in S for v in adj[s]}
    for t in components:
        m = len(t.links)
        raw = [((values >> s) & 1) ^ t.side[v] for s, v in t.links]
        flip = int(sum(raw) > m // 2)
        bad = [v for (s, v), z in zip(t.links, raw) if z != flip]
        require(len(bad) == 1-int(t.cycle))
        # Repeatedly point a leaf to its only remaining neighbor.
        rem = set(t.vertices)
        neigh = {v: adj[v] & rem for v in rem}
        queue = [v for v in rem if len(neigh[v]) == 1 and v not in bad]
        for v in queue:
            w, = neigh[v]
            bits[edge(v,w)] = 1 ^ t.side[v] ^ flip
            rem.remove(v)
            neigh[w].remove(v)
            if len(neigh[w]) == 1 and w not in bad:
                queue.append(w)
        if t.cycle:
            u = start = min(rem)
            prev = -1
            while True:
                v = min(neigh[u] - {prev})
                bits[edge(u, v)] = 1 ^ t.side[u] ^ flip
                rem.remove(u)
                prev, u = u, v
                if u == start:
                    break
            require(not rem)
        else:
            require(rem == set(bad))
    d = [sum(bits[edge(v,w)] for w in ns) for v,ns in enumerate(adj)]
    require(all(d[u] != d[v] for u, v in bits))
    require({v for v,z in enumerate(d) if z in (0,3)} == S)
    return bits


def solve(adj, S):
    """Return an edge -> bit dictionary (or None), followed by search statistics."""
    adj = [set(a) for a in adj]
    S = set(S)
    n = len(adj)
    require(S <= set(range(n)))
    require(all(len(a)==3 and v not in a and all(0 <= w < n and v in adj[w] for w in a)
                for v, a in enumerate(adj)))
    require(not any(adj[s] & S for s in S))
    components = pieces(adj, S)
    if components is None:
        return None, {"reason": "shape"}
    space = extend({}, (r for t in components for r in t.mandatory()))
    if space is None:
        return None, {"reason": "mandatory"}
    trees = [t for t in components if not t.cycle and len(t.links) != 4]
    rows = [[project(space, t.affine(x, 0)[0]) for x in t.basis()] for t in trees]
    needs = [len(r)-1 for r in rows]
    matching, I = independent(rows, needs)
    deficit = sum(needs) - len(matching)
    other = [t for j, t in enumerate(trees) if j not in I]
    core = sorted((trees[i] for i in I), key=lambda t: len(t.links))
    stats = dict(trees=len(trees), deficit=deficit, core=len(core), attempts=0)

    def search(j, table):
        if j == len(core):
            return table
        for i in range(len(core[j].links)):
            stats['attempts'] += 1
            new = extend(table, core[j].lock(i))
            if new is not None:
                result = search(j+1, new)
                if result is not None:
                    return result
        return None

    table = search(0, space)
    if table is None:
        return None, stats
    table = finish(table, other)
    values = 0
    for p in sorted(table):
        v, b = table[p]
        values |= (b ^ ((v & values).bit_count() & 1)) << p
    return reconstruct(adj, S, components, values), stats
