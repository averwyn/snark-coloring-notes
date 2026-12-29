# SPDX-License-Identifier: MIT
"""Finite checks of NegativeY.md."""
from RepeatedW import S, fits, spin_lists


def check():
    count = 0
    for v, m, n, e in spin_lists(4):
        d = v * m * n
        t = m if m == n else d
        assert fits(((d, t), (v,), (m, n)))
        assert fits(((d, -d), (e, e)))
        assert fits(((d, e), (-d,), (d, -e)))
        count += 3
    print("Negative pair with its last contact at y:", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    check()
