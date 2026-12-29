# SPDX-License-Identifier: MIT
"""Finite checks of local choices in FourSix.md, independent of graph size."""
from itertools import product, combinations


def matchings(points):
    if not points:
        yield ()
        return
    x, *rest = points
    yield from matchings(rest)
    for y in rest:
        for others in matchings([a for a in rest if a != y]):
            yield ((x, y),) + others


def cut_groups():
    # Pair i among the first 2*h contacts is the group (cut, other).
    # Central contacts may have one forbidden pair of simultaneous pins.
    total = 0
    for h in range(1, 4):
        center = set(range(2*h, 6))
        for pairs in matchings(range(6)):
            covered = {x for e in pairs for x in e}
            for forbidden in [None] + list(combinations(sorted(center), 2)):
                for orders in product(range(2), repeat=len(pairs)):
                    pins = {e[j] for e, j in zip(pairs, orders)}
                    if len(pins & center) > 2:
                        continue
                    if forbidden and set(forbidden) <= pins:
                        continue
                    # No D, or the cut contact is C with the other D.
                    if any(x not in pins and (x+1 not in pins or x in covered)
                           for x in range(0, 2*h, 2)):
                        break
                else:
                    raise AssertionError((h, pairs, forbidden))
                total += 1
    return total


def cut_bits():
    # At a group test the comparison at the cut contact and the
    # sufficient two-state rule on the branch. Both branch bits may differ.
    states = [(0, 0), (0, 2), (1, 2), (1, 3)]
    total = 0
    for (c, f), (d, h) in product(states, repeat=2):
        free = (f != 3 and h != 3) or ((c, f) == (0, 2) and h == 3)
        for b in range(1 + int(free)):
            j = (1-b) ^ c
            s = c+j+b
            assert s % 2 and s != f and (j, s) != (d, h)
            total += 1
    return total


def separating_pair():
    # Slots 0 and 1 form the possible incoming split pair. The other
    # two pairs are ordinary or outgoing. Strengthen to all three marked.
    total = 0
    for f in map(set, combinations(range(6), 2)):
        assert any(all(not f <= {x, y, z} for x in (0, 1))
                   for y, z in product((2, 3), (4, 5)))
        # A separated donor (or the saturated half of a local label)
        # must work for both possibilities on the remaining split edge.
        assert any(all(not f <= (old | {x}) for x in (0, 1))
                   for old in ({2, 3}, {4, 5}))
        total += 1
    return total


def special_edge():
    # The donor contact color is one. The other contact color is a.
    # The first terminal may be ordinary or saturated at three.
    total = 0
    for a in range(2):
        got = set()
        for bit, i, j, u, v in product(range(2), repeat=5):
            s, t = bit+i+j, bit+u+v
            if s == t or t % 2 == a:
                continue
            if s % 2 and s != 3:
                continue
            got.add((i ^ j, u ^ v))
        assert {(0, 0), (1-a, a)} <= got
        total += 1
    return total


if __name__ == "__main__":
    print("cut group layouts and forbidden pairs", cut_groups())
    print("cut contact state and bridge choices", cut_bits())
    print("six-contact separating pairs", separating_pair())
    print("special separated label orientations", special_edge())
