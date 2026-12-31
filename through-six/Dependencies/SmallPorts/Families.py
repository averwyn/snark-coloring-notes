# SPDX-License-Identifier: MIT
"""Enumerate reduced small pieces and the short lists at the induction thresholds.

A list U of masks specifies the neighbors on the right (V) of each left
vertex. The least significant bit is the first vertex of V. In type H it
is the distinguished root. Lists need not be unique up to isomorphism.
"""
from itertools import combinations, combinations_with_replacement, permutations, product


def bits(q):
    return [1 << i for i in range(q.bit_length()) if q >> i & 1]


def reduced(U, n, whole=False):
    """Every proper nonsingleton set has boundary at least four.

    For given selected right vertices, select a left vertex just when
    at least two of its neighbors are selected. For a right set of size
    0 or 1 any total size >= 2 gives cut size at least four. For the whole
    3-pole only, selecting the full right side has minimum 3 attained
    uniquely at the whole piece, since all left degrees are at least 2.
    """
    for group in range(1, (1 << n) - int(whole)):
        if group.bit_count() < 2:
            continue
        size = 3 * group.bit_count()
        for row in U:
            size += min(0, 3 - 2 * (row & group).bit_count())
            if size < 4:
                return False
    return True


def three(m):
    """Three contacts first on U. Lexically maximal matrices occur here."""
    rows = []
    room = [3] * m

    def rec(i, tied):
        if i == m+1:
            assert not any(room)
            if reduced(rows, m, True):
                yield tuple(rows)
            return
        size = 2 if i < 3 else 3
        forced = {v for v, x in enumerate(room) if x == m+1-i}
        if len(forced) > size:
            return
        pool = [v for v, x in enumerate(room) if x and v not in forced]
        for more in combinations(pool, size-len(forced)):
            S = forced.union(more)
            if any(v in S and v-1 not in S for v in tied):
                continue
            row = sum(1 << (m-1-v) for v in S)
            if i not in (0, 3) and row > rows[-1]:
                continue
            rows.append(row)
            for v in S:
                room[v] -= 1
            yield from rec(i+1, {v for v in tied if (v in S) == (v-1 in S)})
            for v in S:
                room[v] += 1
            rows.pop()

    yield from rec(0, set(range(1, m)))


def check_sizes(U, root):
    n = len(U) - 2 + root
    assert all(0 < x < 1 << n and x.bit_count() <= 3 for x in U)
    assert all(sum(x >> i & 1 for x in U) == 3 - (root and i == 0) for i in range(n))
    assert sum(3 - x.bit_count() for x in U) == 6 - 2*root
    return n


def candidate(row, root):
    return row.bit_count() == 3 and not (row & root)


def direct(U, root):
    """Remove a degree-three left vertex and its three right neighbors."""
    n = check_sizes(U, root)
    for row in U:
        if not candidate(row, root):
            continue
        left = ((1 << n)-1) ^ row
        while left:
            region = left & -left
            old = 0
            while region != old:
                old = region
                for x in U:
                    if x & region:
                        region |= x & left
            if (region.bit_count() + (region & root)) % 2:
                break
            left ^= region
        if not left:
            return True
    return False


def seeds(root, m):
    # m is the number of V vertices in R, of U vertices in H.
    n = m-root
    rows = [q for q in range(1, 1 << n)
            if q.bit_count() <= 3 and not candidate(q, root)]
    for U in combinations_with_replacement(rows, n+2-root):
        if all(sum(x >> v & 1 for x in U) == 3 - (root and v == 0) for v in range(n)):
            if reduced(U, n):
                yield U


def attachments():
    # Nonroot component consists of a right center with three left neighbors.
    # T lists their edges to p_0,p_1,p_2, the three neighbors of the deleted j.
    # Order the p_i by decreasing number of these edges. Then sort the rows.
    for T in combinations_with_replacement(range(7), 3):
        counts = [sum(t >> i & 1 for t in T) for i in range(3)]
        if not (2 >= counts[0] >= counts[1] >= counts[2] >= 0):
            continue
        if not 2 <= sum(counts) <= 4:
            continue
        full = [t for t in T if t.bit_count() == 2]
        if len(full) > 1:
            continue
        if full and any(c < 2 and not (full[0] >> i & 1) for i, c in enumerate(counts)):
            continue
        yield T, [2-c for c in counts]


def grow(U, root):
    n = check_sizes(U, root)
    for T, needs in attachments():
        rows = list(U)

        def connect(i):
            if i == 3:
                R = tuple(sorted(rows + [(8 | t) << n for t in T] + [7 << n]))
                if not direct(R, root) and reduced(R, n+4):
                    yield R
                return
            pool = [a for a, row in enumerate(rows) if row.bit_count() < 3]
            for S in combinations(pool, needs[i]):
                for a in S:
                    rows[a] |= 1 << (n+i)
                yield from connect(i+1)
                for a in S:
                    rows[a] ^= 1 << (n+i)
        yield from connect(0)


def families(report=False):
    """Give all matrices needing explicit witnesses, without discarding
    any that might already be solvable by more than one construction.
    """
    for root, name, cutoff in ((0, "R", 7), (1, "H", 9)):
        for m in (1+2*root, 3+2*root):
            batch = set(seeds(root, m))
            while m < cutoff:
                if report:
                    print(f"{name}  m={m:2}   intermediate {len(batch)}")
                batch = {q for U in batch for q in grow(U, root)}
                m += 4
            if report:
                print(f"{name}  m={m:2}   witnesses    {len(batch)}")
            for U in sorted(batch):
                yield name, U, ()
    for m in (3, 5, 7):
        requests = sorted(set(p for base in ("001", "011", "012", "114")
                              if m != 3 or base != "011"
                              for p in permutations(map(int, base))))
        number = 0
        for U in three(m):
            number += 1
            for q in requests:
                yield "W", U, q
        if report:
            print(f"W  m={m:2}   matrices     {number}   lists per matrix {len(requests)}")


def incidence(name, U, request):
    """Return the edges and all positions as (vertex, input, forbidden sum)."""
    m = len(U)
    n = m-1 if name == "W" else check_sizes(U, int(name == "H"))
    E = [(i, m+v) for i, row in enumerate(U) for v in range(n) if row >> v & 1]
    if name == "W":
        assert len(request) == 3
        B = [(i, h//3, h//3 + h%3) for i, h in enumerate(request)]
    else:
        B = [(i, 0, 1) for i, row in enumerate(U) for _ in range(3 - row.bit_count())]
        if name == "H":
            B.append((m, 1, 2))
    return m+n, E, B


if __name__ == "__main__":
    print("total", sum(1 for case in families(True)))

