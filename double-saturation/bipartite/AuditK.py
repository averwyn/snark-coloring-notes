"""Independent integer checks of the finite calculations in K.md.

Enumerate both global phases. The third external letter is fixed before
recording freedom of the first two external letters, so it is always a sign.
Only actual recorded states are needed to verify the signed calculation.
"""
from itertools import product
from math import prod
from pathlib import Path
from re import findall

from Bipartite import feasible, center

SIGNS = (-1, 1)
LEAF = ((-1,), (1,), (-1, 1))


def columns():
    for a in product(SIGNS, repeat=3):
        p, q, _ = a
        for fixed, left, right in product(SIGNS, LEAF, LEAF):
            if len(left) == len(right) == 2:
                continue
            if left == right == (-fixed,):
                continue
            if p == q:
                if any(not (d == e == -p or (d == fixed and e == -d))
                       for d, e in product(left, right)):
                    continue
            yield a, (sum(left), sum(right), fixed)


def calculate(source):
    raw = source.read_text(encoding="utf-8")
    table = raw.split("~~~text", 1)[1].split("~~~", 1)[0]
    weights = [int(x) for x in findall(r"-?\d+", table)]
    assert len(weights) == 32

    def evaluate(x):
        lhs = rhs = 0
        row = 0
        for mask in range(64):
            if mask.bit_count() % 2:
                continue
            exponent = (mask >> 3).bit_count() - (mask & 7).bit_count()
            multiplier = {-2: -9, 0: 3, 2: -1}[exponent]
            indices = [i for i in range(6) if mask & (32 >> i)]
            lhs += weights[row] * multiplier * prod(x[i] for i in indices)
            rhs -= weights[row] * 3 * prod(x[(i + 3) % 6] for i in indices)
            row += 1
        assert row == 32
        assert lhs % 3 == 0 and rhs % 3 == 0
        return lhs // 3, rhs // 3

    bad = []
    n = 0
    zeros = set()
    for a, b in columns():
        n += 1
        lhs, rhs = evaluate(a + b)
        assert lhs <= 0 and rhs <= 0
        p, q, ell = a
        if p == q:
            normalized = tuple(x * p for x in (ell,) + b)
            if lhs == 0:
                zeros.add(normalized)
            if normalized not in {(-1, -1, -1, -1), (-1, 0, -1, 1)}:
                bad.append(lhs)
    assert max(bad) <= -48
    assert zeros == {(-1, -1, -1, -1), (-1, 0, -1, 1)}
    print(f"Actual columns including both phases: {n}.")
    print(f"Excluded columns: {len(bad)}. Maximum excluded coefficient: {max(bad)}.")
    print("Normalized forward tuples at equality:", sorted(zeros))


def mixed_edge(a, b):
    return feasible(a[0], a[1], b[0], b[1])


def check_local():
    for D in (0, 1):
        pos = (D, D)
        neg = (1-D, 1-D)
        for v in (0, 1):
            hetero = (v, 1-v)
            assert mixed_edge(pos, hetero) and mixed_edge(neg, hetero)
            assert center(neg + hetero, D)
            for mark in "PN":
                assert center(neg + (v, mark), D)
        assert center(pos + pos, D)
        for u, v, w in product((0, 1), repeat=3):
            parity = 1 - (u ^ v ^ w)
            assert mixed_edge((u, v), (w, parity))
            for mark in "PN":
                assert mixed_edge((u, v), (w, mark))
    print("Local word tests passed for the final mixed pairs and paths.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    source = Path(__file__).resolve().parent / "K.md"
    calculate(source)
    check_local()
