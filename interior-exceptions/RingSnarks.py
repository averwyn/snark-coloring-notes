# SPDX-License-Identifier: MIT
"""Verify the ring construction for h >= 0. Requires only Python 3."""
from itertools import product
from pathlib import Path
from argparse import ArgumentParser

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

BLOCK = sorted((a, y) for y, X in enumerate(
    ((1, 3), (1, 4), (2, 3), (2, 4), (0, 1, 2), (0, 3, 4)), 5)
    for a in X)
WORDS = {1: "00011110011110", 2: "00011110011110", 4: "00010110010110"}
PARTITIONS = [((0, i), tuple(j for j in (1, 2, 3) if j != i))
              for i in (1, 2, 3)]


def make(h):
    assert isinstance(h, int) and h >= 0
    sizes = (3 + 4 * h, 3, 3, 3)
    rows = sum(sizes)
    rings = [list(range(sum(sizes[:i]), sum(sizes[:i + 1]))) for i in range(4)]
    p = ([0] * 5 + [1] * 6) * rows
    w = {}
    states = {}

    def add(i, j, b):
        assert i < j and (i, j) not in w and b in (0, 1)
        w[i, j] = b

    def label(A, B, c):
        u = len(p)
        p.extend([c, c])
        add(u, u + 1, c)
        for z, v, b in zip(A + B, (u, u, u + 1, u + 1), (c, 1-c, 1-c, 1-c)):
            assert p[z] != c
            add(z, v, b)
        if c:
            for z, s in zip(A + B, (4, 2, 1, 1)):
                assert z % 11 == 0 and z // 11 not in states
                states[z // 11] = s

    for R in rings:
        for i, j in zip(R, R[1:] + R[:1]):
            label((11*i + 5, 11*j + 6), (11*i + 8, 11*j + 7), 0)
    for R in rings:
        for k in range(3, len(R), 4):
            a, b, c, d = (11*r for r in R[k:k+4])
            label((a, c), (b, d), 1)
    for j, (A, B) in enumerate(PARTITIONS):
        label(tuple(11 * rings[i][j] for i in A),
              tuple(11 * rings[i][j] for i in B), 1)
    assert set(states) == set(range(rows))
    for i in range(rows):
        word = WORDS[states[i]]
        assert len(word) == len(BLOCK) == 14
        for (a, b), d in zip(BLOCK, word):
            add(11*i+a, 11*i+b, int(d))
    return p, w


def small_checks():
    # The minimum uncut count on one label, including its four attachments.
    for a, b in product(range(3), repeat=2):
        loss = min((a if i == 0 else 2-a) + (b if j == 0 else 2-b)
                   + (i == j) for i, j in product((0, 1), repeat=2))
        assert loss == 1 + (a == b == 1) - ((a, b) in ((0, 2), (2, 0)))
    # Every nontrivial cut of a row costs at least two edges internally.
    for mask in range(1, 1 << 10):
        assert sum(((mask >> i) ^ (mask >> j)) & 1 for i, j in BLOCK) >= 2
    # The Petersen graph on four independent vertices and six terminals.
    E = []
    for j, (A, B) in enumerate(PARTITIONS):
        u = 4 + 2*j
        E += [(u, u+1)] + [(a, u) for a in A] + [(b, u+1) for b in B]
    assert min(sum(c[i] == c[j] for i, j in E)
               for c in product(range(2), repeat=10)) == 3
    # Try every proper edge-coloring, pruning repeats at either endpoint.
    used = [set() for _ in range(10)]

    def tait(k):
        if k == len(E):
            return True
        a, b = E[k]
        for c in {0, 1, 2} - used[a] - used[b]:
            used[a].add(c)
            used[b].add(c)
            if tait(k + 1):
                return True
            used[a].remove(c)
            used[b].remove(c)
        return False

    assert not tait(0)


def check(h, p, w):
    n = len(p)
    rows = 12 + 4*h
    assert n == 162 + 54*h and len(w) == 3*n//2
    adj = [set() for _ in p]
    sums = [0] * n
    M = set()
    for (i, j), b in w.items():
        assert 0 <= i < j < n and b in (0, 1)
        adj[i].add(j)
        adj[j].add(i)
        sums[i] += b
        sums[j] += b
        if p[i] == p[j]:
            M.add((i, j))
    assert all(len(S) == 3 for S in adj)
    assert all(sums[i] != sums[j] for i, j in w)
    assert len(M) == 15 + 5*h
    assert M == {(j, j+1) for j in range(11*rows, n, 2)}
    assert all(len(S.intersection(range(11*rows, n))) <= 1 for S in adj)
    assert {(i, j) for i, j in w if j < 11*rows} == {
        (11*k + i, 11*k + j) for k in range(rows) for i, j in BLOCK}
    girth = n + 1
    for a, b in w:
        # Suppress either direction of ab and check connectivity.
        queue = [a]
        dist = {a: 0}
        for x in queue:
            for y in adj[x]:
                if y in dist or (x == a and y == b) or (x == b and y == a):
                    continue
                dist[y] = dist[x] + 1
                queue.append(y)
        assert len(queue) == n
        girth = min(girth, dist[b] + 1)
    assert girth == 6
    print("vertices", n, "edges", len(w), "uncut", len(M), "girth", girth,
          "C11 components", rows, "unequal sums", len(w))


def certificate(p, w):
    data = "# sides " + "".join(map(str, p)) + "\n# u v bit\n"
    return data + "".join(f"{i} {j} {w[i,j]}\n" for i, j in sorted(w))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--extra", type=int, default=0,
                        help="number h of additional groups of four rows")
    parser.add_argument("--write", action="store_true", help="save the certificate")
    args = parser.parse_args()
    if args.extra < 0:
        parser.error("--extra must be nonnegative")
    small_checks()
    p, w = make(args.extra)
    check(args.extra, p, w)
    filename = Path(__file__).with_name(f"Ring{len(p)}.txt")
    data = certificate(p, w)
    if args.write:
        filename.write_text(data, encoding="ascii")
    if args.write or args.extra == 0:
        assert filename.read_text(encoding="ascii") == data
        print("verified", filename.name)
