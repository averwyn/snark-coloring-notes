# SPDX-License-Identifier: MIT
"""Supplementary direct tests for the four-position lemma and its cycle rule."""
from itertools import combinations, permutations, product


def pieces(n):
    # Rows 0,1 and columns 0,1 are the four contacts.
    degrees = (2, 2) + (3,) * (n - 2)

    def build(i, remaining, edges):
        if i == n:
            reached = {0}
            for _ in range(2 * n):
                reached.update(x for e in edges if set(e) & reached for x in e)
            if len(reached) == 2 * n:
                yield edges
            return
        for cols in combinations(range(n), degrees[i]):
            r = [a - (j in cols) for j, a in enumerate(remaining)]
            if min(r) >= 0 and max(r) < n - i:
                yield from build(i + 1, r, edges + [(i, n + j) for j in cols])

    yield from build(0, degrees, [])


def canonical(n, edges):
    # Permute the two contacts and all noncontacts independently in each part.
    col = [0] * n
    for i, j in edges:
        col[j - n] |= 1 << i

    def keys():
        for u, v in ((0, 1), (1, 0)):
            for tail in permutations(range(2, n)):
                order = (u, v) + tail
                w = [sum(((z >> i) & 1) << j for j, i in enumerate(order)) for z in col]
                yield tuple(sorted(w[:2]) + sorted(w[2:]))

    return min(keys())


def cap(cut):
    # The bridge end is vertex 0. Vertices 1 and 2 are the old contacts
    # for an ordinary K3,2 shore. In a cut shore they are 0 and 1.
    if not cut:
        return 5, [(x, y) for x in range(3) for y in (3, 4)], [1, 2]
    edges = [(x, y) for x in (1, 2, 3) for y in (4, 5, 6) if (x, y) != (1, 4)]
    return 7, edges + [(0, 4)], [0, 1]


def joined_caps(a, b):
    k, L, X = cap(a)
    j, R, Y = cap(b)
    return k + j, L + [(u+k, v+k) for u, v in R] + [(0, k)], X + [y+k for y in Y]


def direct(size, edges, contacts):
    # Bit t of each Python integer represents the internal assignment
    # given by the binary digits of t. Compute all sums by convolution.
    assert len(set(edges)) == len(edges)
    assert len(set(contacts)) == 4
    allbits = (1 << (1 << len(edges))) - 1
    values = [[allbits] for _ in range(size)]
    for i, (u, v) in enumerate(edges):
        mask = allbits // ((1 << (1 << i)) + 1)
        for w in (u, v):
            old = values[w]
            values[w] = [(a & mask) | (b & ~mask)
                         for a, b in zip(old + [0], [0] + old)]
    assert all(len(s) == 4 - (i in contacts) for i, s in enumerate(values))
    saved = {}

    def accepts(states):
        incoming = tuple(b for b, h in states)
        if incoming not in saved:
            sums = values.copy()
            for i, b in zip(contacts, incoming):
                sums[i] = [0] * b + values[i] + [0] * (1 - b)
            valid = allbits
            for u, v in edges:
                for a, b in zip(sums[u], sums[v]):
                    valid &= ~(a & b)
            saved[incoming] = sums, valid
        sums, valid = saved[incoming]
        for x, (b, h) in zip(contacts, states):
            valid &= ~sums[x][h]
        return bool(valid)
    return accepts


ports = {
    "O": list(product(((0, 1), (1, 1), (1, 3)), repeat=2)),
    "T": list(permutations(((0, 0), (0, 1)))),
    "N": list(permutations(((0, 0), (1, 1)))),
    "F": list(permutations(((0, 2), (1, 3)))),
}


def complement(pair):
    return tuple((1-b, 3-s) for b, s in pair)


def lemma(accepts, tau):
    def ok(x, y):
        states = x + complement(y)
        return sum(b for b, h in states) % 2 != tau or accepts(states)

    for reverse in (False, True):
        def test(x, y):
            return ok(y, x) if reverse else ok(x, y)
        for y in ports["O"]:
            for kind in "OTF":
                if not all(test(x, y) for x in ports[kind]):
                    return False
            if not any(test(x, y) for x in ports["N"]):
                return False
        if not any(all(test(x, y) for y in ports["T"]) for x in ports["N"]):
            return False
    return True


def test_pieces():
    for n in range(2, 6):
        seen = set()
        count = 0
        for edges in pieces(n):
            count += 1
            key = canonical(n, edges)
            if key in seen:
                continue
            seen.add(key)
            accepts = direct(2*n, edges, [0, 1, n, n+1])
            assert any(lemma(accepts, t) for t in (0, 1)), (n, edges)
        print("class size", n, "connected", count, "representatives", len(seen))
    for left, right in product((False, True), repeat=2):
        accepts = direct(*joined_caps(left, right))
        assert any(lemma(accepts, t) for t in (0, 1))
    print("joined bridge shores passed", 4)


def label_options(separated, target, colors):
    # Enumerate all five actual edge bits independently. Return the port
    # types and orders achieved at either end after normalization.
    c, d = colors
    if target is None:
        expected = ("O", "O")
    elif separated:
        expected = ("O", "O")
    else:
        expected = ["N" if c == d else "F"] * 2
        expected[target] = "T"
    got = set()
    for m, a, b, x, y in product(range(2), repeat=5):
        s, t = m+a+b, m+x+y
        if s == t:
            continue
        if separated:
            pairs = (((a, s), (b, s)), ((x, t), (y, t)))
        else:
            pairs = (((a, s), (x, t)), ((b, s), (y, t)))
        data = tuple(complement(pair) if color else pair
                     for pair, color in zip(pairs, colors))
        if not all(pair in ports[kind] for pair, kind in zip(data, expected)):
            continue
        if not all((pair[0][0] ^ pair[1][0]) == ((not separated) ^ (i == target))
                   for i, pair in enumerate(data)):
            continue
        got.add(data)
    assert got, (separated, target, colors)
    for i, kind in enumerate(expected):
        if kind != "O":
            assert {r[i] for r in got} == set(ports[kind])
    return expected


def cycle(sep, tau, choices):
    # Index i denotes the link from component i-1 to component i.
    k = len(tau)
    cut = [False]*k
    target = [None]*k
    if all(sep):
        assert k % 2 == 0
        return
    for i in range(k):
        if tau[i] ^ sep[i] ^ sep[(i+1) % k]:
            target[i] = 1
            cut[i] = sep[i]
    if sum(cut) % 2:
        marked = [target[j] is not None and not sep[j] for j in range(k)]
        if any(marked):
            i = next(t for t in range(k) if marked[t] and not marked[t-1])
            cut[i] = True
        else:
            i = next(t for t in range(k) if sep[t] and not sep[(t+1) % k])
            cut[i] = not cut[i]
            target[i] = 1 if cut[i] else None
            target[(i+1) % k] = 0
    q = [0]
    for i in range(1, k):
        q.append(q[-1] ^ cut[i])
    assert q[-1] == cut[0]
    residual = list(tau)
    types = [[] for _ in range(k)]
    for i in range(k):
        colors = (i % 2 ^ q[i-1], i % 2 ^ q[i])
        key = (sep[i], target[i], colors)
        if key not in choices:
            choices[key] = label_options(*key)
        for side, kind in enumerate(choices[key]):
            residual[i - 1 + side] ^= (not sep[i]) ^ (target[i] == side)
            types[i - 1 + side].append(kind)
    assert not any(residual)
    for a, b in types:
        assert "O" in (a, b) or {a, b} == {"T", "N"}


def test_cycles():
    choices = {}
    for k in (2, 4, 6, 8):
        count = 0
        for sep in product((False, True), repeat=k):
            for tau in product((0, 1), repeat=k):
                cycle(sep, tau, choices)
                count += 1
        print("cycle length", k, "patterns", count)


if __name__ == "__main__":
    test_pieces()
    test_cycles()
