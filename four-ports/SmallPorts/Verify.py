# SPDX-License-Identifier: MIT
"""Review all finite cases without a SAT solver. Use Python 3.10 or later."""
from itertools import product
from pathlib import Path
from Families import families, incidence
from Branches import check_trees

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def verify_words():
    certificates = Path(__file__).with_name("Weights.txt").read_text().splitlines()
    tasks = families(True)
    for number, (case, word) in enumerate(zip(tasks, certificates, strict=True), 1):
        n, E, B = incidence(*case)
        assert len(word) == len(E) and set(word) <= {"0", "1"}
        deg = [0]*n
        sums = [0]*n
        assert len(set(E)) == len(E)
        for (u, v), bit in zip(E, word):
            assert 0 <= u < v < n
            for a in (u,v):
                deg[a] += 1
                sums[a] += int(bit)
        for a, c, h in B:
            assert 0 <= a < n and c <= h <= c+2
            deg[a] += 1
            sums[a] += c
        assert set(deg) == {3}
        assert all(sums[u] != sums[v] for u,v in E), (number, case)
        assert all(sums[a] != h for a, c, h in B), (number, case)
    assert number == 9374
    print(number, "verified assignments")


def signature(E, positions):
    n = max(max(e) for e in E)+1
    good = set()
    for bits in product(range(2), repeat=len(E)):
        v = [0]*n
        for (a,b), c in zip(E,bits):
            v[a] += c
            v[b] += c
        for t in product(range(2), repeat=len(positions)):
            s = list(v)
            for a,b in zip(positions,t):
                s[a] += b
            if all(s[a]!=s[b] for a,b in E):
                choices = [[3*c+d for d in range(3) if c+d!=s[u]]
                           for u,c in zip(positions,t)]
                good.update(product(*choices))
    return set(product(range(6),repeat=len(positions)))-good


def raw_test(q, m):
    c = [a//3 for a in q]
    h = [a//3+a%3 for a in q]
    t = sum(c)
    if t not in h or (t in (0,3) and 1+t//3 not in h):
        return True
    r = (m+t)%2
    pins = [i for i in range(3) if h[i]%2 == r]
    if len(pins) <= 2 and all(c[i]==r for i in pins):
        return True
    if t >= 2:
        return raw_test(tuple(5-a for a in q), m)
    if not m and t == 1:
        return all(1 <= d <= 2 for d in h) and 1 in q
    return False


def small_tables():
    base = [(i,j) for i in range(3) for j in range(3,6) if (i,j)!=(0,3)]
    assert signature(base, [0,3]) == {(0,0),(5,5)}
    assert signature(base+[(0,6),(6,7),(7,3)], [6,7]) == {(1,1),(4,4)}
    cube = [(i,4+j) for i in range(4) for j in range(4) if i!=j]
    for e in cube:
        assert not signature([f for f in cube if f!=e], list(e))
    print("Two-position representatives and the cube checked")
    K = [(i,j) for i in range(3) for j in (3,4)]
    Q = [e for e in cube if e[1] != 7]
    even = signature(K, (0,1,2))
    odd = signature(Q, (0,1,2))
    requests = set(product(range(6),repeat=3))
    E = {q for q in requests if not raw_test(q,0)}
    O = {q for q in requests if not raw_test(q,1)}
    assert E == even and len(E)==54
    def basic(q):
        return tuple(sorted(q if sum(a//3 for a in q)<=1 else (5-a for a in q)))
    assert {basic(q) for q in O} == {(0,0,1),(0,1,1),(0,1,2),(0,1,4),(1,1,4),(1,2,4)}
    assert odd == {q for q in O if basic(q)==(0,1,1)} and len(odd)==6
    print("Three-position tables checked, 216 ordered requests for each parity")


if __name__=="__main__":
    small_tables()
    verify_words()
    check_trees()
    print("PASS")

