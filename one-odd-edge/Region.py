"""Finite checks for the three-contact argument in Region.md.

Run with Python 3.10+ and assertions enabled. Requires only the standard library.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product, permutations

SPINS = (-1, 1)
INPUTS = tuple(product(SPINS, repeat=3))


def incidence_assignments(order, rows):
    """Enumerate all nonconstant assignments with forward checking."""
    incident = [[] for _ in range(order)]
    for i, row in enumerate(rows):
        for j in row:
            incident[j].append(i)
    values = [0] * order

    def extend():
        options = {}
        for j, v in enumerate(values):
            if v:
                continue
            legal = set(SPINS)
            for i in incident[j]:
                t = sum(values[k] for k in rows[i])
                if abs(t) == 2:
                    legal.discard(t // 2)
            if not legal:
                return
            options[j] = legal
        if not options:
            yield tuple(values)
            return
        j = min(options, key=lambda k: (len(options[k]), -len(incident[k])))
        for v in sorted(options[j]):
            values[j] = v
            yield from extend()
            values[j] = 0

    yield from extend()


def minimal(rows, i, j):
    """Decide if the whole tight system is minimal for contacts i and j."""
    n = len(rows)
    start = (1 << i) | (1 << j)
    if n == 0:
        return True
    if i == j:
        return False
    masks = [sum(1 << v for v in row) for row in rows]

    def search(index, size, seen):
        if size < n and seen.bit_count() == size + 1:
            return False
        if seen.bit_count() > n:
            return True
        for t in range(index, n):
            if not search(t + 1, size + 1, seen | masks[t]):
                return False
        return True

    return search(0, 0, start)


def check(rows, counts):
    n = len(rows)
    degree = Counter(v for row in rows for v in row)
    ports = [v for v in range(n+1) for _ in range(3 - degree[v])]
    if len(ports) != 3:
        return
    # Rows are the old triples. Add one external spin for each missing position.
    reverse = [[i for i, row in enumerate(rows) if v in row] for v in range(n+1)]
    for i, v in enumerate(ports):
        reverse[v].append(n + i)
    assert all(len(row) == len(set(row)) == 3 for row in reverse)
    if n:
        reach = {0}
        for _ in range(n):
            for row in rows:
                if reach.intersection(row):
                    reach.update(row)
        if len(reach) != n+1:
            return
    f = list(incidence_assignments(n+1, rows))
    assert f
    r = list(incidence_assignments(n+3, reverse))
    fc = Counter(tuple(a[v] for v in ports) for a in f)
    rc = Counter(b[n:] for b in r)
    counts["systems"] += 1
    assert len(r) == 3 * len(f)
    for triple in INPUTS:
        opposite = tuple(-x for x in triple)
        assert 2 * rc[triple] == len(f) - fc[triple] - fc[opposite]
        counts["prescriptions"] += 1

    for s, t, u in permutations(range(3)):
        i, j, h = (ports[q] for q in (s, t, u))
        assert sum(a[i] * a[j] for a in f) == -sum(b[n+s] * b[n+t] for b in r)
        products = {a[i] * a[j] for a in f}
        if len(products) != 1:
            continue
        theta = next(iter(products))

        def pair(b, v, q):
            return [b[k] for k in reverse[v] if k != n+q]

        if i != j:
            assert any(pair(b, i, s) == [1, 1] and
                       pair(b, j, t) == [-theta, -theta] for b in r)
            counts["fixed distinct pairs"] += 1
            if i != h:
                for a in f:
                    neighbors = [row for row in rows if i in row]
                    off = [tuple(a[k] for k in row if k != i) for row in neighbors]
                    assert len(off) == 2
                    assert (-a[i], -a[i]) in off
                    counts["forced switches"] += 1

        if theta != 1 or len(fc) != 2:
            continue
        lam = f[0][i] * f[0][h]
        for b in r:
            if b[n+s] == b[n+t]:
                assert pair(b, h, u) == [lam * b[n+s]] * 2
        if minimal(rows, i, j):
            assert any(b[n+s] == 1 and b[n+t] == -1 and
                       len(set(pair(b, h, u))) == 2 for b in r)
            counts[f"minimal rigid {lam:+d}"] += 1


def fano_variants():
    # Delete the row (0,1,2). The remaining six force the three positions equal.
    rows = [(0,3,4), (0,5,6), (1,3,5), (1,4,6), (2,3,6), (2,4,5)]
    yield rows[:]
    for j, v in enumerate((0, 1)):
        # Append a split Fano configuration that inverts the spin of port v.
        k = 7 * (j + 1)
        rows.append((v, k+1, k+2))
        rows.extend(tuple(i + k for i in row) for row in rows[:6])
        yield rows[:]


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    counts = Counter()
    for n in range(6):
        possible = tuple(combinations(range(n+1), 3))
        for rows in combinations_with_replacement(possible, n):
            check(rows, counts)
    baseline = counts["systems"]
    for rows in fano_variants():
        check(rows, counts)
    assert baseline == 5698 and counts["systems"] == baseline + 3
    assert counts["minimal rigid -1"] and counts["minimal rigid +1"]
    for key in sorted(counts):
        print(f"{key}: {counts[key]}")
    print("All three-contact checks passed.")


if __name__ == "__main__":
    main()
