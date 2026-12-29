# SPDX-License-Identifier: MIT
"""Two-class lexicographic enumeration for the five-contact question."""
from itertools import combinations, product
from collections import Counter
import argparse

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def matrices(n):
    # Row 0 and columns 0,...,3 have degree two. All other degrees are
    # three. Permute rows within each degree class and likewise columns.
    # A greatest row-major representative has descending binary rows and
    # columns in each permitted class. Lex order of one-sets is reversed.
    m = n+1
    rows = []
    left = [2]*4 + [3]*(m-4)
    triples = list(combinations(range(m), 3))
    col = [sum(1 << i for i, t in enumerate(triples) if j in t) for j in range(m)]
    masks = [sum(1 << j for j in t) for t in triples]
    # Bits of the set of later triples that would not form a four-cycle.
    follow = [~((1 << i) - 1 | (col[a] & col[b]) | (col[b] & col[c])
                | (col[a] & col[c])) for i, (a, b, c) in enumerate(triples)]
    badprefix = [0] + [col[j] & ~col[j-1] for j in range(1, m)]
    prefix_cache = {0: 0}

    def rec(ties, live):
        i = len(rows)
        if i == n:
            assert not any(left)
            yield tuple(rows)
            return
        if not live:
            return
        if ties not in prefix_cache:
            bad = 0
            for j in range(1, m):
                if (ties >> j) & 1:
                    bad |= badprefix[j]
            prefix_cache[ties] = bad
        choices = live & ~prefix_cache[ties]
        # If a column requires every remaining row, it must occur now.
        for j, d in enumerate(left):
            if d == n-i:
                choices &= col[j]
        while choices:
            bit = choices & -choices
            choices ^= bit
            k = bit.bit_length() - 1
            mask = masks[k]
            r = triples[k]
            rows.append(r)
            future = live & follow[k]
            for j in r:
                left[j] -= 1
                if not left[j]:
                    future &= ~col[j]
            yield from rec(ties & ~(mask ^ (mask << 1)), future)
            for j in r:
                left[j] += 1
            rows.pop()

    ties = ((1 << m) - 1) ^ (1 << 4) ^ 1
    for a, b in combinations(range(m), 2):
        mask = (1 << a) | (1 << b)
        if mask & ties & ~(mask << 1):
            continue
        rows.append((a, b))
        left[a] -= 1
        left[b] -= 1
        yield from rec(ties & ~(mask ^ (mask << 1)),
                       ((1 << len(triples))-1) & ~(col[a] & col[b]))
        left[a] += 1
        left[b] += 1
        rows.pop()


def components(g, vertices):
    unseen = set(vertices)
    while unseen:
        q = [unseen.pop()]
        for u in q:
            for v in g[u] & unseen:
                q.append(v)
                unseen.remove(v)
        yield set(q)


def adjacency(rows):
    n = len(rows)
    g = [set() for _ in range(2*n+1)]
    for x, r in enumerate(rows):
        for y in r:
            g[x].add(n+y)
            g[n+y].add(x)
    assert [len(t) for t in g] == [2]+[3]*(n-1)+[2]*4+[3]*(n-3)
    assert all(len(g[i] & g[j]) <= 1 for i, j in combinations(range(n), 2))
    return g


def possible(g, n, ext, z):
    # z is the unique exception. Its two possible wrong-parity sums
    # reduce to the saturated one by comparing with its three neighbors.
    # Every remaining connected component must pass its own parity test.
    c = int(z >= n)
    if any(ext[v] != c for v in g[z] if v in ext):
        return False
    live = set(range(len(g))) - g[z] - {z}
    for block in components(g, live):
        q = sum(int(v >= n) + ext.get(v, 0) + c*len(g[v] & g[z]) for v in block)
        if q % 2:
            return False
    return True


def audit(first=4, last=8):
    print("n matrices connected incompatible_tests failures")
    total = []
    for n in range(first, last+1):
        a = b = trials = 0
        bad = Counter()
        for rows in matrices(n):
            a += 1
            g = adjacency(rows)
            if len(list(components(g, range(2*n+1)))) != 1:
                continue
            b += 1
            contacts = [0, n, n+1, n+2, n+3]
            inside = set(range(2*n+1)) - set(contacts)
            for bits in product((0, 1), repeat=5):
                if (sum(bits) - (n+1)) % 2 == 0:
                    continue
                trials += 1
                ext = dict(zip(contacts, bits))
                if any(possible(g, n, ext, z) for z in inside):
                    continue
                if sum(bad.values()) < 4:
                    print("failure", n, rows, bits, flush=True)
                bad[(bits[0], bits[1:].count(0))] += 1
        assert trials == 16*b
        print(n, a, b, trials, dict(bad), flush=True)
        counts = {4: 0, 5: 1, 6: 5, 7: 58, 8: 564, 9: 5838, 10: 66514}
        if n in counts:
            assert a == b == counts[n]
            assert dict(bad) == ({(0, 1): 4} if n == 5 else {})
        total.append((n, a, b, trials, dict(bad)))
    return total


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--first', type=int, default=4)
    ap.add_argument('--last', type=int, default=8)
    args = ap.parse_args()
    assert 4 <= args.first <= args.last
    audit(args.first, args.last)
