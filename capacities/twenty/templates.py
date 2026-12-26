"""Validate two explicit Petersen templates."""
from collections import Counter
from pathlib import Path
import sys


def check(condition):
    if not condition:
        raise ValueError("Petersen extension check failed")


edge_names = "01 04 05 16 17 23 24 26 35 37 48 59 69 78 89"
edges = [tuple(map(int, s)) for s in edge_names.split()]
slots = [[e for e in edges if v in e] for v in range(10)]
check(all(len(s) == 3 for s in slots))
states = [(b, d, h) for b in range(2) for d in range(b, b+3)
          for h in (range(5) if d in (1, 2) else [0])]
A, B, D, F = [(0, 9), (9, 0), (18, 18), (6, 6)]
check([states[x] for x in [0, 9, 18, 6]] ==
      [(0, 0, 0), (0, 2, 3), (1, 2, 2), (0, 2, 0)])
designated = [(0, 1), (2, 3), (8, 9)]


def direct(i, j):
    x, d, h = states[i]
    y, f, k = states[j]
    return x == y and d != f and (d in (0, 3) or f in (0, 3) or h+k >= 5)


# Each entry consists of three bits then three capacities, in increasing neighbour order.
first = ["000000", "011310", "000000", "011310", "001004",
         "010040", "100400", "111000", "110103", "000000"]
second = ["000000", "011301", "101220", "101220", "001031",
          "001031", "111000", "111000", "110400", "110400"]


def validate_template(entries, target):
    ports = {}
    for v, word in enumerate(entries):
        b, h = list(map(int, word[:3])), list(map(int, word[3:]))
        d = sum(b)
        check(len(b) == len(h) == 3 and set(b) <= {0, 1})
        check(sum(h) == (4 if d in (1, 2) else 0) and min(h) == 0)
        for e, x, y in zip(slots[v], b, h):
            ports[v, e] = states.index((x, d, y))
    for e in edges:
        pair = tuple(ports[v, e] for v in e)
        if e in designated:
            check(pair == target[designated.index(e)])
        else:
            check(direct(*pair))


def verify_orbits():
    orbit = set()
    alternate = set()
    for s in ["0123456789", "1023674598", "0132547698", "1032765489"]:
        permutation = list(map(int, s))
        check(sorted(permutation) == list(range(10)))
        image = lambda e: tuple(permutation[v] for v in e)
        check({tuple(sorted(image(e))) for e in edges} == set(edges))
        check(all(set(image(e)) == set(e) for e in designated))

        def transform(t):
            return tuple(pair if image(e) == e else pair[::-1]
                         for e, pair in zip(designated, t))
        orbit.add(transform((A, A, B)))
        alternate.add(transform((A, D, F)))
    check(orbit == {(A, A, B), (A, B, A), (B, A, A), (B, B, B)})
    check(alternate == {(A, D, F), (B, D, F)})
    # Exhaust the three guaranteed profile signatures, including the bare edge.
    types = [{A, B}, {A, D, F}, {B, D, F}]
    for x in types:
        for y in types:
            for z in types:
                check(any(a in x and b in y and c in z
                          for a, b, c in orbit | alternate))
    print("Verified both templates, four automorphisms and 27 signature triples.")


if __name__ == "__main__":
    check(direct(*A) and direct(*B))
    validate_template(first, (A, A, B))
    validate_template(second, (A, D, F))
    verify_orbits()
