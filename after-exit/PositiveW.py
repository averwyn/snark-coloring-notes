# SPDX-License-Identifier: MIT
"""Finite path and rotation steps of PositiveW.md. Standard library only."""
from RepeatedW import S, fits, spin_lists


def check():
    count = 0
    for j, k, d, q in spin_lists(4):
        valid = len({j, k, d}) > 1 and q == j + k + d
        assert valid == fits(((q, j), (-d,), (q, k)))
        assert valid == fits(((q, q), (-d,), (j, k)))
        count += 2
    print("Majority with one positive pair:", count)
    count = 0
    for j, k, d, h1, h2, ratio in spin_lists(6):
        for i in range(3):
            before = (j, k, d)
            after = tuple(-v if loc == i else v for loc, v in enumerate(before))
            if sum(before) * sum(after) >= 0:
                continue
            assert abs(sum(before)) == abs(sum(after)) == 1
            for new_h1, new_h2 in ((h1, h2), (-h1, h2), (h1, -h2)):
                assert (len({h1, h2, ratio * sum(before)}) > 1 or
                        len({new_h1, new_h2, ratio * sum(after)}) > 1)
                count += 1
    print("Majority changes with one triple contact changing at most:", count)
    count = 0
    for q, k in spin_lists(2):
        t = q if k == q else -q
        assert fits(((q, q), (t,), (q, k)))
        assert fits(((q, k), (t,), (q, q)))
        count += 2
    print("Simultaneous switches with opposite inputs at u:", count)
    count = 0
    for g1, g2, k in spin_lists(3):
        if g1 != g2:
            q, a, t = k, -k, -k
        elif g1 == k:
            q, a, t = k, -k, k
        else:
            q, a, t = -k, k, k
        assert fits(((g1, g2), (a,), (q,), (t,), (q, k)))
        assert fits(((g1, g2), (a,), (k,), (t,), (q, q)))
        count += 2
    print("Five-vertex path in both layouts:", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    check()
