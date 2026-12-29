"""Check the boundary profiles of the even-tail exceptions using vertex words."""
from itertools import product

BITS = (0, 1)


def words():
    for a in product(BITS, repeat=3):
        d = sum(a)
        if d in (0, 3):
            yield ((a[0], d, 0),) * 3
        else:
            for c in product(range(5), repeat=3):
                if min(c) == 0 and sum(c) == 4:
                    yield tuple((v, d, h) for v, h in zip(a, c))


W = list(words())
OMEGA = set(s for row in W for s in row)
T = {s for s in OMEGA if s[1] in (0, 3)}
Q = OMEGA - T
ZERO = {s for s in Q if s[0] == 0}


def mark(s, tag):
    b, d, h = s
    return s in T or h >= 1 + int((b == d - 1) == (tag == "P"))


def compatible(s, t):
    return (s[0] == t[0] and s[1] != t[1] and
            (s in T or t in T or s[2] + t[2] >= 5))


def offer(states):
    return {t for s in states for t in OMEGA if compatible(s, t)}


def singleton(tgt, tag):
    return offer(s for s, t, m in W if t in tgt and mark(m, tag))


def square(tgt, first, second):
    def through(tag):
        return {(a, b) for a in OMEGA for b in OMEGA if any(
            compatible(a, s) and compatible(b, t) and mark(m, tag)
            for s, t, m in W)}
    before, after = through(first), through(second)
    return offer(p for a, b, p in W for c, d, u in W
                 if u in tgt and (a, c) in before and (b, d) in after)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert len(W) == 74 and len(OMEGA) == 22
    for tag in "PN":
        x, y = singleton(T, tag), singleton(ZERO, tag)
        assert x == Q and T <= y
        print("singleton", tag, len(x), len(y))
    for a, b in product("PN", repeat=2):
        x, y = square(T, a, b), square(ZERO, a, b)
        if a == b == "P":
            assert x == Q
            assert y == T | {s for s in Q if s[2] and (s[0] != s[1]-1 or not s[0])}
        else:
            assert x == OMEGA
        print("square", a+b, len(x), len(y))
    print("All exception profiles passed.")


if __name__ == "__main__":
    main()
