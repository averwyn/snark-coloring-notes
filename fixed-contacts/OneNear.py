"""Local checks for OneNear.md. Python 3.10+, no external dependencies."""
from itertools import product
from fractions import Fraction

SIGNS = (-1, 1)
WORDS = tuple(c for c in product(range(5), repeat=3) if sum(c) == 4 and min(c) == 0)


def feasible(rows, edges=None, mark=None):
    """Check signs and capacities. An optional mark is the last off-contact."""
    if edges is None:
        return any(feasible(rows, e, mark) for e in product(SIGNS, repeat=len(rows)-1))
    assert 2 <= len(rows) <= 5 and len(edges) == len(rows)-1
    assert all(len(r) == 1 + (i in (0, len(rows)-1)) for i, r in enumerate(rows))
    sums = [sum(r) + sum(edges[max(0, i-1):i+1]) for i, r in enumerate(rows)]
    if any(abs(d) != 1 for d in sums) or any(d == e for d, e in zip(sums, sums[1:])):
        return False
    charge = 0
    if mark:
        charge = 1 + ((sums[-1] == rows[-1][-1]) == (mark == "P"))
    # In each word, first coordinate faces left and second faces right.
    right = {5}
    for i in range(len(rows)):
        right = {j for h, j, k in WORDS if max(right) + h >= 5
                 and (i < len(rows)-1 or k >= charge)}
        if not right:
            return False
    return True


def check():
    nr = 0
    for P, V, M, N in product(SIGNS, repeat=4):
        if P*V*M*N == 1 or M == N == -V:
            t = -P if M == N == -V else P
            for mark in (None, "P", "N"):
                assert feasible(((P, t), (V,), (M, N)), mark=mark)
                nr += 1
    print("Single-row path checks including marks:", nr)
    for P, V, E in product(SIGNS, repeat=3):
        assert any(feasible(((P, t), (V, -E))) for t in SIGNS)
    for V, E in product(SIGNS, repeat=2):
        assert feasible(((E, E), (-E,), (V,), (V,), (E, E)), (-E, E, -V, -E))
    for C, D in product(SIGNS, repeat=2):
        assert feasible(((C, C), (D,), (D,), (-C, -C)), (-C, -D, C))
    print("Parallel, crossed and common-neighbor path checks: 8 + 4 + 4")
    # Both spin choices and the two endpoints of the linear moment interval.
    for C, X in product(SIGNS, repeat=2):
        for lam in (Fraction(-1, 3), Fraction(1, 3)):
            def probability(P):
                return (1 + P*C*Fraction(1, 3) + lam*X*(C-P))/8
            assert probability(C) == Fraction(1, 6)
            assert probability(-C) == (Fraction(2, 3) + 2*C*X*lam)/8
            assert (probability(-C) == Fraction(1, 6)) == (3*lam == C*X)
    print("Affine probability endpoint checks: 8")


if __name__ == "__main__":
    check()

