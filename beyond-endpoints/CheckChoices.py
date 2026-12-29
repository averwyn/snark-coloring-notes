# SPDX-License-Identifier: MIT
"""Direct tests for the abstract independent choices in Representatives.md.

Each input label is a tuple (a,b,c,d) of component numbers, grouped
by terminal. Unless barred, its first terminal is the active one.
There is no assumption here that every such array comes from a graph.
"""
from itertools import combinations_with_replacement, product
from collections import Counter
from random import Random
from fractions import Fraction


def options(t, barred):
    a, b, c, d = (1 << j for j in t)
    P = a ^ b ^ c ^ d
    return {P} if barred else {P, a, b}


def allowed(k, labels, barred):
    q = Counter(c for t in labels for c in t)
    if any(q[i] < 4 for i in range(k)):
        return False
    for mask in range(1, 1 << k):
        delta = paid = total = 0
        for j, t in enumerate(labels):
            x, y, u, v = ((mask >> c) & 1 for c in t)
            a, b = x + y, u + v
            least = min(a + b, 4 - a - b, 1 - a + b, 1 + a - b)
            assert least == int(a == b == 1) - int(abs(a - b) == 2)
            delta += least
            total += a + b
            if (j in barred) and (a == b in (1, 2)):
                paid += 1
        if delta < 0 or 4*paid > total - 4*mask.bit_count() + 3:
            return False
    return True


def find_basis(k, labels, barred):
    """Brute force, testing independence by the full table of binary sums."""
    sets = [options(t, i in barred) - {0} for i, t in enumerate(labels)]
    order = sorted(range(len(sets)), key=lambda i: len(sets[i]), reverse=True)

    def visit(h, chosen, sums):
        if len(chosen) == k:
            return chosen
        if len(order) - h < k - len(chosen):
            return None
        j = order[h]
        for v in sorted(sets[j] - sums):
            result = visit(h+1, chosen+[(j, v)], sums | {a ^ v for a in sums})
            if result is not None:
                return result
        return visit(h+1, chosen, sums)

    return visit(0, [], {0})


def test(k, labels, barred):
    assert allowed(k, labels, barred)
    basis = find_basis(k, labels, barred)
    assert basis is not None and len(dict(basis)) == k
    basis = dict(basis)
    # Compute all inputs using actual edge bits for both choices of side
    # at every label. Test every coefficient mask for the chosen basis.
    sides = [i % 2 for i in range(len(labels))]
    for flip in (0, 1):
        results = set()
        for mask in range(1 << k):
            sel = {j: v for r, (j, v) in enumerate(basis.items()) if (mask >> r) & 1}
            input_parity = 0
            deviations = 0
            for j, t in enumerate(labels):
                c = sides[j] ^ flip
                bit = c
                inputs = [c, c, 1-c, 1-c]
                if j in sel:
                    if sel[j].bit_count() == 1:
                        assert j not in barred
                        bit ^= 1
                        idx = t[:2].index(sel[j].bit_length()-1)
                        inputs[idx] ^= 1
                    else:
                        inputs.reverse()
                a, b = bit + sum(inputs[:2]), bit + sum(inputs[2:])
                assert a != b and a % 2 == c
                if b % 2 != c:
                    deviations += 1
                    assert b == 3 * (1-c) and b != 1+c
                for i, p in zip(t, inputs):
                    input_parity ^= p << i
            assert deviations <= k
            results.add(input_parity)
        assert results == set(range(1 << k))


def admitted_two(labels, mask):
    barred = frozenset(i for i in range(len(labels)) if mask & (1 << i))
    ok = allowed(2, labels, barred)
    if ok:
        test(2, labels, barred)
    return ok


def weights():
    # Check the terminal-weight specialization in Conflicts.md by exact
    # arithmetic. Its dependence on alpha is affine, so the endpoints suffice.
    count = 0
    table = ((0,1,0),(1,4,3),(0,3,4))
    for g in range(5):
        base = Fraction(4,g) if g else Fraction(0)
        for a,b in product(range(3), repeat=2):
            price = a + b + 2*int(a==b==1) - 2*int(abs(a-b)==2)
            assert price == table[a][b]
            if not g and (a+b) % 2:
                continue
            for alpha in (0, 1):
                paid = (4-base) * (alpha * bool(a) + (1-alpha) * bool(b))
                assert price <= paid + base
                count += 1
    print("Fractional weight endpoint tests", count)


def check():
    weights()
    patterns = [a+b for a, b in product(combinations_with_replacement(range(2), 2), repeat=2)]
    # Each label carries a flag. Sort labels but keep the two ends ordered.
    variants = list(product(patterns, (False, True)))
    for n in (2, 3, 4):
        total = good = 0
        for arrangement in combinations_with_replacement(variants, n):
            total += 1
            labels = tuple(row for row, bar in arrangement)
            flags = sum(1 << i for i, (row, bar) in enumerate(arrangement) if bar)
            good += admitted_two(labels, flags)
        print("two rows, labels", n, "| layouts", total, "| sufficient", good)
    rng = Random(194)
    for k in (3, 4, 5, 6, 7):
        good = 0
        for _ in range(160):
            n = (3*k + 1)//2
            slots = [i % k for i in range(4*n)]
            rng.shuffle(slots)
            labels = [tuple(slots[4*j:4*j+4]) for j in range(n)]
            flags = {j for j in range(n) if rng.randrange(10) == 0}
            if allowed(k, labels, flags):
                test(k, labels, flags)
                good += 1
        assert good
        print("sampled rows", k, "| layouts 160 | sufficient", good)
    print("All admitted layouts reach every component parity vector.")


if __name__ == "__main__":
    check()
