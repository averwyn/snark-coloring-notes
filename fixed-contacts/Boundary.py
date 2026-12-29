"""Independent bounded checks for the two-ended lemma and the crossed local formulas.

Python 3.10+, no third-party packages. No input files.
"""
from itertools import combinations, combinations_with_replacement, permutations, product
from collections import Counter

S = (-1, 1)
pairs = tuple(product(S, repeat=2))


def feasible(rows, edges=None):
    if edges is None:
        return any(feasible(rows, e) for e in product(S, repeat=len(rows) - 1))
    assert all(len(r) == (2 if i in (0, len(rows)-1) else 1) for i, r in enumerate(rows))
    sums = [sum(row) + sum(edges[max(0, i-1):i+1]) for i, row in enumerate(rows)]
    return all(abs(t) == 1 for t in sums) and all(a == -b for a, b in zip(sums, sums[1:]))


def paths():
    k = 0
    for (a,b),(c,d) in product(pairs,repeat=2):
        assert feasible(((a,b),(c,d))) == (a*b*c*d == -1)
        k += 1
    for i,d in product(S,repeat=2):
        assert feasible(((d,d),(i,),(i,),(-d,-d)), (-d,-i,d))
        assert feasible(((-i,-i),(i,),(-i,),(d,-d)), (i,-i,i))
        assert feasible(((d,-d),(i,),(-i,),(i,i)), (-i,i,-i))
        k += 3
    print("Mixed-edge and order-four path checks:", k)


def fano():
    return tuple(tuple((i+j) % 7 for j in (0,1,3)) for i in range(7))


def vertex_sum(sigma):
    # Delete row 0 on the first graph, variable 0 on the second.
    rows = fano()
    contacts = [j for j,row in enumerate(rows) if 0 in row]
    supply = dict(zip(contacts, sigma))
    other = tuple(tuple(x + 6 if x else supply[j] for x in row)
                  for j,row in enumerate(rows))
    return rows[1:] + other


def transpose(n, rows):
    return tuple(tuple(j for j,row in enumerate(rows) if a in row) for a in range(n))


def signed_ordinary(rows, negative=None):
    n = len(rows)
    for spins in product(S,repeat=n-1):
        v = (1,) + spins
        if all(len({v[a] * (-1 if negative == (a,j) else 1) for a in r}) > 1
               for j,r in enumerate(rows)):
            return True
    return False


def local_switch(rows, t):
    n = len(rows)
    required = {a: 1 for a in rows[t]}
    for j,row in enumerate(rows):
        if j != t and set(row).intersection(rows[t]):
            assert len(set(row).intersection(rows[t])) == 1
            for a in set(row) - set(rows[t]):
                required[a] = -1
    rest = set(range(n)) - required.keys()
    for trial in product(S,repeat=len(rest)):
        v = required | dict(zip(rest, trial))
        if all(j == t or len({v[a] for a in r}) > 1 for j,r in enumerate(rows)):
            break
    else:
        raise AssertionError(("no local switch",rows,t))
    # Read all sums on the final signed edges, independent of the construction.
    N = transpose(n,rows)
    edge = {(a,j): (-1 if j == t else v[a]) for j,r in enumerate(rows) for a in r}
    A = [sum(edge[a,j] for j in N[a]) for a in range(n)]
    B = [sum(edge[a,j] for a in rows[j]) for j in range(n)]
    assert {a for a in range(n) if abs(A[a]) == 1} == set(rows[t])
    assert {j for j in range(n) if abs(B[j]) == 3} == {t}
    assert all(A[a] != B[j] for a,j in edge)
    mixed = [(a,j) for a,j in edge if abs(A[a]) == abs(B[j]) == 1]
    assert len(mixed) == 6 and len(set(j for a,j in mixed)) == 6
    return {(a,j) for a,j in edge if abs(A[a]) == 3 and abs(B[j]) == 1}


def det_examples():
    count = 0
    graphs = [fano()] + [vertex_sum(s) for s in permutations(fano()[0])]
    for base in graphs:
        for rows in (base,transpose(len(base),base)):
            assert not signed_ordinary(rows)
            same = set()
            for t in range(len(rows)):
                same.update(local_switch(rows,t))
            for j,r in enumerate(rows):
                for a in r:
                    assert (a,j) in same
                    assert signed_ordinary(rows, negative=(a,j))
                    count += 1
    print("Heawood and six vertex sums, both orientations, checked edge deletions:", count)


def supports(n, rows):
    # Enumerate forward assignments. Only boundary products forced negative
    # require further checks. Use bit masks to test every variable assignment.
    degs = [sum(a in r for r in rows) for a in range(n)]
    if max(degs) > 3 or min(degs) == 0:
        return None
    # No two components can occur unless one is already closed cubic.
    seen = {0}
    while True:
        more = seen.union(*(r for r in rows if seen.intersection(r)))
        if seen == more:
            break
        seen = more
    if len(seen) < n:
        return None
    slots = tuple(a for a in range(n) for _ in range(3-degs[a]))
    assert len(slots) == 3
    return slots


def all_small(max_n=7):
    totals = Counter()
    for n in range(3,max_n+1):
        # All variable assignments are encoded as coordinates of one bitset.
        # For speed fix variable 0 positive by simultaneous complementation.
        length = 1 << (n-1)
        mask = (1<<length)-1
        bit = [mask] + [sum(1<<x for x in range(length) if x & (1 << i))
                        for i in range(n-1)]
        table = {}
        for r in combinations(range(n),3):
            a,b,c = (bit[i] for i in r)
            table[r] = (a ^ b) | (a ^ c)
        for rows in combinations_with_replacement(table,n-1):
            slots = supports(n,rows)
            if slots is None:
                continue
            totals["pieces"] += 1
            feasible_mask = mask
            for row in rows:
                feasible_mask &= table[row]
            assert feasible_mask != 0
            for z in range(3):
                d,e = (slots[j] for j in range(3) if j != z)
                if d == e:
                    continue
                totals["pair tests"] += 1
                diff = bit[d] ^ bit[e]
                if not (feasible_mask & diff):
                    totals["fixed equal"] += 1
                if feasible_mask & (mask ^ diff):
                    continue
                totals["fixed opposite"] += 1
    print("Connected tight incidence systems, 3 through",max_n,"variables:",dict(totals))


def special_pairs():
    """Forced-opposite pairs including both repetitions and twin extensions."""
    # One deleted edge of the Fano incidence graph gives opposite phases.
    repeat = ((7, 1, 3),) + fano()[1:]
    # Extend the third position by a balanced K3,3 with one edge deleted.
    distinct = repeat + ((7, 9, 10), (8, 9, 10), (8, 9, 10))
    twins = distinct + ((7,11,12), (0,11,12))
    twice = twins + ((11,13,14), (12,13,14))
    examples = ((repeat, (7,0,7)), (distinct,(7,0,8)),
                (twins,(11,12,8)), (twice,(13,14,8)))
    for rows, slots in examples:
        d,e,z = slots
        n = len(rows) + 1
        assert supports(n,rows) == tuple(sorted(slots))
        tab = {tuple(val[a] for a in slots) for val in product(S,repeat=n)
               if all(len({val[a] for a in row}) > 1 for row in rows)}
        assert tab and all(i == -j for i,j,k in tab)
        # Independently look for a single modified triple and three paths
        # whose centers avoid all boundary slots, keeping the pair equal.
        witness = False
        for t, centers in enumerate(rows):
            if set(centers).intersection(slots):
                continue
            candidates = set(range(n)) - set(centers)
            for v in product(S,repeat=len(candidates)):
                val = dict(zip(candidates,v))
                if val[d] != val[e]:
                    continue
                internal = [tuple(val[a] for a in row if a in val)
                            for j,row in enumerate(rows) if j != t]
                if not all((p == (-1,-1)) if len(p) < 3
                           else abs(sum(p)) == 1 for p in internal):
                    continue
                assert sum(len(p) == 2 for p in internal) == 6
                witness = True
                break
            if witness:
                break
        assert witness
    print("Forced-opposite examples with an equal-spin switch:", len(examples))


if __name__ == "__main__":
    paths()
    det_examples()
    special_pairs()
    all_small()

