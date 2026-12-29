# SPDX-License-Identifier: MIT
"""Verify the two local calculations and the center change of ThreeShared.md."""
from itertools import product
from LocalWords import Diagram, S, bits


def layouts(i):
    return 'xp xu ua uv pb pc am an cz ' + ('cv bm bn' if i == 1 else 'bv bm cn')


def literal(i):
    g = Diagram(layouts(i), 'xvmnzz')
    rows = list(g.solutions(mixed='xvmnz'))
    n = 0
    for replaced in (False, True):
        for y in ('-z' if replaced else '-zmn'):
            at_y = 0 if y == '-' else g.slots.rindex(y)
            possible = '-z' if replaced or y in 'mn' else '-vmnz'
            for mark in possible:
                if y == mark != '-':
                    continue
                m = g.slots.rindex(mark) if mark != '-' else -1
                given = [j for j in range(1, 6) if j != at_y and j != m
                         and not (replaced and j == 1)]
                for tag in ('PN' if m >= 0 else '-'):
                    charges = () if m < 0 else ((m, tag),)
                    good = set()
                    for b, sums in rows:
                        t = b[g.end:]
                        if t[0] != t[at_y]:
                            continue
                        if y in 'mn' and (t[4] == t[5] or abs(sums['c']) != 3):
                            continue
                        if replaced and any(abs(sums[k]) != 3 for k in g.arcs['v']):
                            continue
                        if g.accepts(b, sums, charges):
                            good.add(tuple(t[j] for j in given))
                    for r in bits(len(given)):
                        if y in 'mn' and m < 0 and r[-1] == r[-2]:
                            continue  # the proof arranges a split at z
                        assert r in good, (i, replaced, y, mark, tag, given, r)
                        n += 1
    return n


def change(i, j, same):
    # Remove the inactive letter and z. Retain slots in order x,a,q,c.
    es = layouts(i).split()
    q, = [v for v in 'bc' if any(v in e and j in e for e in es)]
    other = 'mn'.replace(j, '')
    es = [e for e in es if j not in e and 'z' not in e]
    es.extend(('vH', other + ('H' if same else 'J')))
    slots = 'xa' + q + 'c' + ('H' if same else 'HHJJ')
    g = Diagram(' '.join(es), slots)
    n = 0
    for off in ([(-1,)] if same else [(-1, -1, i, -i) for i in S]):
        fixed = {3: 1, **dict(enumerate(off, 4))}
        good = set()
        for b, sums in g.solutions(mixed='cH' if same else 'cHJ', fixed=fixed):
            x, a, w = b[g.end:g.end + 3]
            status = tuple(abs(sums[v]) for v in 'xa' + q)
            if status == (3, 3, 1) and a == -w:
                good.add(0)
            if status == (1, 1, 1) and a == w:
                good.add(x * w)
        assert good == {-1, 0, 1}, (i, j, same, off, good)
        n += 3
    return n


def center():
    g = Diagram('Hy yJ', 'HHyJJ')
    good = {b[g.end:] for b, _ in g.solutions(mixed='HyJ')}
    n = 0
    for a, b, c, d in bits(4):
        if a != b and c != d:
            continue
        if a == b and c == d and a != c:
            continue
        u = a if a == b else c
        t = u if a == b and c == d else -u
        assert (a, b, t, c, d) in good
        n += 1
    return n


def main():
    n = sum(literal(i) for i in (1, 2))
    k = sum(change(i, j, same) for i, j, same in product((1, 2), 'mn', (False, True)))
    m = center()
    assert k == 36 and m == 10
    print('Three shared parts:', n, 'literal,', k, 'switch,', m, 'center cases passed.')


if __name__ == '__main__':
    main()
