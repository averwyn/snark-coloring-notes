# SPDX-License-Identifier: MIT
"""Independent small-piece test of Substitution.md, Python 3.10+.

This script is a cross-check. The proof does not rely on it.
It uses all incidence matrices in each indicated format, modulo sorting
of the rows and column permutations preserving the stated degree order.
The two-position rows and columns have distinguished classes, with no
attempt to remove symmetry by transposition.
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product


def lists(t):
    # Enumerate all prescribed bits and all attainable forbidden sums.
    ans = {}
    for bits in product((0, 1), repeat=t):
        allowed = set()
        for h in product(*(range(b, b+3) for b in bits)):
            if t == 2:
                needed = (bits[0], h[0]) != (bits[1], h[1])
            else:
                needed = sum(bits) not in h
            if needed:
                allowed.add(h)
        ans[bits] = allowed
    return ans


def connected(rows, n):
    # Row neighborhoods are nonempty. Reach all columns from column zero.
    reached = {0}
    while True:
        old = len(reached)
        for row in rows:
            if reached.intersection(row):
                reached.update(row)
        if len(reached) == old:
            return old == n


def pieces(t, n):
    # Column class has n vertices. In the three-position case all
    # positions are at columns. In the two-position case the first
    # row and first column each have one position.
    triples = tuple(combinations(range(n), 3))
    prefixes = ((r,) for r in combinations(range(n), 2)) if t == 2 else [()]
    for head in prefixes:
        for tail in combinations_with_replacement(triples, n-1):
            rows = head + tail
            deg = [0] * n
            for row in rows:
                for i in row:
                    deg[i] += 1
            if t == 2 and deg != [2] + [3]*(n-1):
                continue
            if t == 3 and (deg[0] == 0 or deg[-1] > 3 or deg != sorted(deg)):
                continue
            if not connected(rows, n):
                continue
            # Every column labeling has an equivalent one with sorted
            # degrees. Only permutations within degree classes remain.
            groups = [[i for i, k in enumerate(deg) if k == d] for d in (1, 2, 3)]
            for parts in product(*(permutations(group) for group in groups)):
                p = sum(parts, ())
                q = lambda r: tuple(sorted(p[i] for i in r))
                if tuple(map(q, head)) + tuple(sorted(map(q, tail))) < rows:
                    break
            else:
                edges = tuple((i, n+k) for k, row in enumerate(rows) for i in row)
                positions = tuple(i for i in range(n) for _ in range(3-deg[i]))
                if t == 2:
                    positions += (n,)
                assert len(positions) == t
                yield n+len(rows), edges, positions


def check(piece):
    n, edges, pos = piece
    remaining = lists(len(pos))
    masks = [0] * n
    for k, (i, j) in enumerate(edges):
        masks[i] |= 1 << k
        masks[j] |= 1 << k
    internal = tuple((i, j) for i, j in edges if i not in pos and j not in pos)
    seen = set()
    for word in range(1 << len(edges)):
        sums = [(m & word).bit_count() for m in masks]
        if any(sums[i] == sums[j] for i, j in internal):
            continue
        for b, pending in remaining.items():
            if not pending:
                continue
            d = sums[:]
            for i, z in zip(pos, b):
                d[i] += z
            if any(d[i] == d[j] for i, j in edges):
                continue
            key = b, tuple(d[i] for i in pos)
            if key in seen:
                continue
            seen.add(key)
            pending.intersection_update(h for h in tuple(pending)
                                        if any(d[i] == s for i, s in zip(pos, h)))
        if not any(remaining.values()):
            return
    raise AssertionError((piece, remaining))


def run():
    total = 0
    for t in (2, 3):
        count = sum(map(len, lists(t).values()))
        summary = Counter()
        for n in range(3, 7):
            for piece in pieces(t, n):
                check(piece)
                summary[(piece[0], len(set(piece[2])))] += 1
                total += count
        # Three distinct contact vertices, two coinciding contacts and
        # the degenerate singleton are all allowed by the proposition.
        if t == 3:
            check((1, (), (0, 0, 0)))
            summary[(1, 1)] += 1
            total += count
        print(t, "positions,", count, "required lists per piece")
        for (order, distinct), reps in sorted(summary.items()):
            print(f"  order {order}, distinct contacts {distinct}, representatives {reps}")
    print("Total boundary lists checked:", total)


if __name__ == "__main__":
    run()
