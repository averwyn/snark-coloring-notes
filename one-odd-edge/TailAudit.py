"""Local checks for the bipartite-tail reductions. Python 3.10+."""
from itertools import product

S = [(b, d, h) for b in (0, 1) for d in range(b, b + 3)
     for h in range(5 if d in (1, 2) else 1)]
U = set(range(len(S)))
T = {0, 21}
Q = U - T
bits = (0, 1)
sat = (0, 21)


def group(i, majority, floor):
    return {j for j in Q if S[j][0] == i and S[j][2] >= floor
            and (S[j][1] == i + 1) == majority}


def H(i, floor):
    return group(i, True, floor)


def L(i, floor):
    return group(i, False, floor)


def q(i, h=0):
    return H(i, h) | L(i, h)


def inp(a, b):
    return T | H(0, a) | H(1, a) | L(0, b) | L(1, b)


P, N = inp(2, 1), inp(1, 2)
marks = (P, N)


def flip(j):
    i, d, h = S[j]
    return S.index((1 - i, 3 - d, h))


def valid(w):
    (i, d, a), (j, e, b), (k, f, c) = (S[x] for x in w)
    return (d == e == f == i + j + k
            and (d in (0, 3) or (a + b + c == 4 and min(a, b, c) == 0)))


words = [w for w in product(U, repeat=3) if valid(w)]


def compatible(i, j):
    a, d, h = S[i]
    b, e, k = S[j]
    return a == b and d != e and (i in T or j in T or h + k >= 5)


def image(A):
    return {j for i in A for j in U if compatible(i, j)}


def out(A, B):
    return {k for i, j, k in words if i in A and j in B}


def check_singletons():
    assert len(words) == 74
    for i in bits:
        assert image({sat[i]}) == q(i)
        for m in marks:
            assert image(out(T, m)) == Q
            expected = (T | L(i, 2) | L(1-i, 3) | H(1-i, 3) if m == P
                        else T | L(i, 3) | L(1-i, 2) | H(1-i, 2))
            assert image(out(q(i), m)) == expected
            end = out(q(i), m) & Q
            assert end & H(0, 2) or end & H(1, 2)
            assert end & L(0, 2) or end & L(1, 2)
            assert end & (q(0, 3) | q(1, 3))
            for j in bits:
                assert L(j, 4) <= expected
                assert expected & (H(j, 4) | H(1-j, 4))
    print("74 words. Signed singleton profiles, marked end capacities and odd-prefix rules passed.")


def check_edges():
    count = 0
    for i, j, k, m in product(bits, bits, bits, marks):
        assert image(out(q(i), m) & Q) & Q & out(q(j), q(k))
        count += 1
    for i, j, m, n in product(bits, bits, marks, marks):
        ok = bool(image(out(q(i), m) & Q) & Q & out(q(j), n))
        assert ok == (i != j or m != P or n != P)
        count += 1
    print(count, "one-mark and two-mark edge tests passed.")


def check_centers():
    count = 0
    for i, j, m, n in product(bits, bits, marks, marks):
        left = image(out(q(i), m) & Q)
        right = image(out(q(j), n) & Q)
        centers = out(left, right) & Q
        assert bool(centers) == (m == n == N or (m != n and i == j))
        count += 1

    def endpoints(contact, mark, markbit, edgebit):
        return image(out(q(contact), mark & q(markbit)) & q(edgebit))
    for i in bits:
        for j in bits:
            left = endpoints(i, N, i, 1-i)
            right = endpoints(j, N, i, 1-j)
            assert out(left, right) & q(j)
        left = endpoints(i, P, 1-i, i)
        right = endpoints(i, N, i, 1-i)
        assert out(left, right) & q(1-i)
    print(count, "two-mark path tests and all explicit constructions passed.")


def accepts(pair, prof1, prof2):
    return any(a in prof1[k] and b in prof2[k]
               for a, b in (pair, tuple(map(flip, pair))) for k in bits)


def check_orientations():
    E = [(Q, image(out(q(i), m))) for i in bits for m in marks]
    O = [(T, q(i)) for i in bits]
    marked = [(inp(3, 3), Q | {sat[i]}) for i in bits]
    EwithT = [(U, Y) for _, Y in E]
    mixed4 = q(0, 4) | q(1, 4)
    count = 0
    for even, other, pair in product(E, O, product(U, repeat=2)):
        a, b = pair
        if (a in T) != (b in T):
            assert accepts(pair, even, other)
            count += 1
        if a in mixed4 and b in Q:
            alternatives = [a, flip(a)] if a in (5, 20) else [a]
            assert any(accepts((c, b), even, other) for c in alternatives)
            count += 1
    for a, b in product(T, repeat=2):
        for e, o in product(E, marked):
            assert accepts((a, b), e, o)
            count += 1
        for e, o in product(EwithT, O):
            assert accepts((a, b), e, o)
            count += 1
    for a, b in product(mixed4, T):
        for e, f in product(E, repeat=2):
            assert accepts((a, b), e, f)
            count += 1
        for e, f in product(marked, O):
            assert accepts((a, b), e, f)
            count += 1
    print(count, "orientation and tail-profile inclusion checks passed.")


if __name__ == "__main__":
    check_singletons()
    check_edges()
    check_centers()
    check_orientations()
