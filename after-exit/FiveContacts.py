# SPDX-License-Identifier: MIT
"""The adjacent four-vertex path and two finite tests in FiveContacts.md."""
from functools import lru_cache
from itertools import combinations, product

S = (-1, 1)
WORDS = {bits: (((0, 0, 0),) if abs(sum(bits)) == 3 else tuple(
    cap for cap in product(range(5), repeat=3) if min(cap) == 0 and sum(cap) == 4))
    for bits in product(S, repeat=3)}
assert sum(map(len, WORDS.values())) == 74


@lru_cache(maxsize=None)
def success(b, c, i, j, k, y, z):
    # The seven inputs come from saturated vertices.
    # Try x and y mixed with the same exposure t.
    for t, e, f, g in product(S, repeat=4):
        if y == z == t:
            continue
        path = ((b, c, e), (e, t, f), (f, i, g), (g, j, k))
        sums = tuple(map(sum, path))
        if any(abs(q) != 1 for q in sums) or any(
                h == l for h, l in zip(sums, sums[1:])):
            continue
        left = 5
        for row in path:
            left = max((w[-1] for w in WORDS[row] if left + w[0] >= 5), default=-1)
        if left >= 0:
            return True
    # Try x saturated at X, y isolated mixed at -X,-X,X.
    if y != z or b == c == -y:
        return False
    x = -y
    # The two mixed edges r-y, u-v have no common vertex.
    rbits, ybits = (x, x, -x), (x, y, z)
    assert sum(rbits) == -sum(ybits) == x
    assert any(w[2] >= 3 and w[1] + h[0] >= 5
               for w, h in product(WORDS[rbits], WORDS[ybits]))
    for g in S:
        u, v = (x, i, g), (g, j, k)
        if sum(u) == -sum(v) and abs(sum(u)) == 1:
            if any(w[2] + h[0] >= 5 for w, h in product(WORDS[u], WORDS[v])):
                return True
    return False


def reservation():
    count = 0
    for a, d in [(0, 1)] + [(a, d) for a in (0, 1) for d in (2, 3, 4)]:
        for fixed in product(S, repeat=5):
            row = list(fixed)
            row.insert(a, 1)
            row.insert(d, 1)
            ok = False
            for row[a], row[d] in product(S, repeat=2):
                ok |= success(*row)
            assert ok, (a, d, fixed)
            count += 1
    print("Reserved pairs and fixed inputs:", count)


def turn(row, a):
    return row[:a] + (-row[a],) + row[a+1:]


def opposite(row):
    return tuple(-x for x in row)


def separated():
    """Enumerate the possible assignment sets in the subgraph P.
    The outside roots are b,c,t. Position t is one of i,j,k.
    """
    half = [(1, *rest) for rest in product(S, repeat=3)]
    count = joint = 0
    for mask in range(1, 1 << 8):
        patterns = {x for j, x in enumerate(half) if mask >> j & 1}
        patterns |= {opposite(x) for x in patterns}
        if any(not any(turn(x, a) in patterns for x in patterns) for a in range(4)):
            continue
        count += 1
        for idx in (2, 3, 4):
            joint += 1
            def fails(roots, y, z):
                b, c, t = roots
                return not any(success(*w[:idx], t, *w[idx:], y, z)
                               for w in patterns if w[:2] == (b, c))
            # For each setting of b,c,t and each chosen root a, there is
            # an exterior assignment with a free. Its y,z are unchanged.
            assert any(all(not fails(roots, y, z)
                           or not fails(turn(roots, a), y, z)
                           for y, z in product(S, repeat=2))
                       for roots in product(S, repeat=3) for a in range(3)), (
                           patterns, idx)
    print("Complementary sets with all single flips:", count)
    print("Sets and choices of the exterior contact:", joint)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("The checks require assertions.")
    reservation()
    separated()
