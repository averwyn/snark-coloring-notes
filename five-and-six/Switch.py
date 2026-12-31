# SPDX-License-Identifier: MIT
"""Finite consistency checks for the four-label argument, including two physical cuts."""
from itertools import combinations, product
from Six import graph
from Affine import solve, sums, marked_count


def xor(indices):
    x = 0
    for a in indices:
        x ^= 1 << a
    return x


def permitted_orientation():
    # The ordered triangle vertices are Q,T,S. F always joins Q to D.
    E = ((2, 3), (3, 4), (4, 2))
    counts = [0, 0]
    for choices in product((False, True), repeat=3):
        arcs = tuple(pair[::-1] if flip else pair for pair, flip in zip(E, choices))
        tests = set()
        for reverse in (0, 1):
            L = [e[::-1] if reverse else e for e in arcs]
            for j in range(3):
                other = [e for i, e in enumerate(L) if i != j]
                if set(L[j]) <= {2, 5} | {v for u, v in other}:
                    tests.add(other[0][0] != other[1][0])
        assert tests
        middle = len({u for u, v in arcs}) == 2 and sum(u == 2 for u, v in arcs) == 1
        assert (True not in tests) == middle
        counts[middle] += 1
    assert counts == [6, 2]
    print("Triangle directions: 6 direct switches, 2 transitive middle cases.")


def classification():
    # After the two forests have been collapsed, an X label has one of
    # two directions. Projection forgets that direction and records the J edge.
    J = tuple(combinations(range(2, 6), 2))
    cases = set()
    for edges in combinations(J, 4):
        columns = [xor((0, 1, u, v)) for u, v in edges]
        images = {0: 0}
        for i, column in enumerate(columns):
            images.update({s ^ column: z | 1 << i for s, z in list(images.items())})
        if len(images) != 16:
            continue
        chosen = images[3]  # coefficient is one for X and zero for Y
        X = [e for i, e in enumerate(edges) if (chosen >> i) & 1]
        Y = set(edges)-set(X)
        assert len(X) == 3 and len(Y) == 1
        triangle = set().union(*X)
        assert len(triangle) == 3 and len(triangle & set(next(iter(Y)))) == 1
        cases.add((tuple(sorted(X)), tuple(Y)))
    assert len(cases) == 12
    print("All 12 independent projections give a triangle and a pendant edge.")


def table(w, actions):
    # Zero means an attachment with the contact's own bit, one its opposite.
    E = [((0, 2), (1, 3)), ((0, 4), (1, 3)), ((0, 4), (1, 2)),
         ((0, 1), (2, 5)), ((w, 5), (w, 5))]
    changed = {(i, u, k): u for i in range(5) for u in range(2) for k in range(2)}
    pins = set()
    for i, a in enumerate(actions.split()):
        role = int(a[0] in "1V")
        for u in range(2):
            for k in range(2):
                changed[i, u, k] ^= role
        if a[0] in "UV":
            q = int(a[1])
            active = 1-role
            assert q in E[i][active]
            loc = (i, active, E[i][active].index(q))
            assert changed[loc] == 1
            changed[loc] = 0
            for k in range(2):
                pins.add((i, role, k))
                assert changed[i, role, k] == 0
    assert len(pins) == 6
    assert 1 == xor(E[i][u][k] for (i, u, k), bit in changed.items() if bit != u)
    distinct = [E[i][u][k] for i, u, k in pins]
    assert len(set(distinct)) == (6 if w == 2 else 5)
    assert all(distinct.count(i) <= 1 for i in (0, 1, 2, 3, 5))
    return ({p for p in pins if E[p[0]][p[1]][p[2]] == 4},
            {p for p in changed if E[p[0]][p[1]][p[2]] == 4 and changed[p]})


def tables():
    table(2, "1 V4 U1 1 U5")
    a, x = table(4, "1 U3 V0 0 U4")
    b, y = table(4, "V0 U3 0 1 U5")
    assert a == b == {(1, 0, 1), (4, 0, 0)}
    assert x ^ y == {(2, 0, 1), (4, 1, 0)}
    print("Three repair rows verified. In the last two the pins agree and only y,h toggle in the source.")


def actual(k):
    g = graph(k)
    for side, u in ((0, 62), (1, 59)):
        change = set(range(6*side, 6+6*side)) | {64}
        change.update(g.z["E"+str(i)][side] for i in range(3))
        p = [a ^ (v in change) for v, a in enumerate(g.p)]
        assert sum(p[u] == p[v] for u, v in g.E) == 11
        r = p.copy()
        r[u] ^= 1
        count, w = solve(g.E, r)
        assert count == marked_count(g.E, r) > 0
        s = sums(len(p), g.E, w)
        assert [v for v, b in enumerate(p) if b != s[v] % 2] == [u]
        assert all(s[a] != s[b] for a, b in g.E)
    print("n =", len(g.p), "both switched maximum cuts admit one exception, at 62 and 59 respectively.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    classification()
    permitted_orientation()
    tables()
    for k in (0, 1, 2, 5, 11, 25):
        actual(k)

