# SPDX-License-Identifier: MIT
"""Seven positions, exactly two or three repeated pairs and no triple.

The enumeration ranges over abstract contact options. It does not
enumerate graphs. Capacities are checked separately with LocalWords.py.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from LocalWords import Diagram, S

NAMES = 'bcijkyz'
B, C, I, J, K, Y, Z = (1 << j for j in range(7))
ROLES = (B+C, I, J+K, Y+Z)
FORBIDDEN = (B+C+I+J+K, B+C+Y+Z, I+J+K+Y+Z)


def positions(m):
    return ''.join(c for d, c in enumerate(NAMES) if (1 << d) & m)


def partitions(first=1, groups=()):
    """Place the next incidence in a singleton group or a new group."""
    if first >= 128:
        yield groups
        return
    for j, g in enumerate(groups):
        if g.bit_count() == 1:
            new = groups[:j] + (g | first,) + groups[j+1:]
            yield from partitions(2*first, new)
    yield from partitions(2*first, groups + (first,))


def symmetries():
    for b,c in ((B,C), (C,B)):
        for j,k in ((J,K), (K,J)):
            for y,z in ((Y,Z), (Z,Y)):
                yield b,c,I,j,k,y,z


def layouts():
    for G in partitions():
        if len(G) not in (4,5) or B+C in G or Y+Z in G:
            continue
        if any(sum(bool(g & m) for g in G) < 3 for m in FORBIDDEN):
            continue
        def key(p):
            return sorted(sum(p[j] for j in range(7) if (1 << j) & g) for g in G)
        if sorted(G) == min(key(p) for p in symmetries()):
            yield G


def options(g):
    """Each tuple is (negative-spin mask, mixed-contact mask).
    Phase negation flips all spins of g and preserves mixed statuses.
    """
    if g.bit_count() == 1:
        return [('s', ((0,0),))]
    i = g & -g
    j = g ^ i
    return [
        ('+', ((0,0),)),
        ('L', ((0,0),(i,0))),
        ('R', ((0,0),(j,0))),
        ('N', ((j,0),(i,0),(j,i),(j,j))),
        ('n', ((j,0),(i,0),(j,i),(i,j))),
    ]


def sums_table():
    """Only contacts facing the opposite status are used."""
    table = defaultdict(set)
    for m in range(128):
        b,c,i,j,k,y,z = (-1 if m & (1 << d) else 1 for d in range(7))
        for px,xu,uv,t in product(S, repeat=4):
            P, X, U, V, W = b+c+px, px+xu+t, xu+i+uv, uv+j+k, y+z+t
            if P == X or X == U or U == V:
                continue
            # If just one terminal is mixed, it must be isolated in H.
            # Its exposed spin t must be its minority bit.
            if abs(X) == 1 and abs(W) == 3:
                if abs(P) != 3 or abs(U) != 3 or X != -t:
                    continue
            if abs(X) == 3 and abs(W) == 1 and W != -t:
                continue
            switch = sum(s for s,v in zip(ROLES,(P,U,V,W)) if abs(v)==3)
            table[m].add(switch)
    return table


def words_table():
    """Independent check with the exit restored and all 74 local words."""
    table = defaultdict(set)
    core = Diagram('px xu uv xr yr', 'ppuvvyyr')
    for w, d in core.solutions():
        if abs(d['r']) == 1:
            if d['r'] == w[-1]:
                continue
            if not core.capacities(''.join(v for v in core.vertices if abs(d[v])==1),
                                   (('r',2,3),)):
                continue
        m = sum(1 << ix for ix,v in enumerate(w[-8:-1]) if v == -1)
        switch = sum(s for s,v in zip(ROLES,'puvy') if abs(d[v])==3)
        table[m].add(switch)
    return table

def count_test(G, failures):
    if not failures or any(not any(x ^ g in failures for x in failures) for g in G):
        return None
    required = []
    for trio in combinations(G, 3):
        mask = sum(trio)
        if all(len({x & mask for x in failures if x ^ g in failures}) == 8
               for g in trio):
            continue
        group = set(trio)
        while any(len(A & group) >= 2 for A in required):
            idx = next(k for k,A in enumerate(required) if len(A & group) >= 2)
            group |= required.pop(idx)
        required.append(group)

    for group in required:
        m = sum(group)
        if m.bit_count() >= 6 or any(m & w == w for w in FORBIDDEN):
            return None
    return tuple(sorted(positions(sum(A)) for A in required))


def run():
    table = sums_table()
    assert table == words_table()
    print('Legal contact records checked with words:', sum(map(len, table.values())))
    counts = Counter()
    survivors = {}
    for G in layouts():
        counts[len(G), 'layouts'] += 1
        for choice in product(*(options(g) for g in G)):
            counts[len(G), 'assignments'] += 1
            pairs = [(sum(m for m,s in r), sum(s for m,s in r))
                     for r in product(*(opt for name,opt in choice))]
            failure = {x for x in map(sum,product(*((0,g) for g in G)))
                       if all(s not in table[x ^ m] for m,s in pairs)}
            lines = count_test(G, failure)
            if lines is not None:
                key = ' '.join(positions(g) + (v if v!='s' else '')
                               for g,(v,_) in zip(G,choice))
                survivors[key] = lines
                counts[len(G), 'left'] += 1


    for n in (4,5):
        print('Phases, layouts, options, retained:', n, counts[n,'layouts'],
              counts[n,'assignments'], counts[n,'left'])
    for k, lines in sorted(survivors.items()):
        print(k, ' | ', ', '.join(lines) or '-')
    assert survivors == {
        'bj+ ck+ iz+ y': (),
        'bj+ ck+ i y z': (),
        'bj+ cyN i kz+': ('bijkz',),
        'bj+ cyn i kz+': ('bijkz',),
        'b cj+ ik+ y z': ('cjyz',),
        'b cj+ i kz+ y': ('bcijy',),
        'b ck+ iz+ j y': ('bijz',),
        'b c iz+ jkN y': ('bciz',),
        'b c iz+ jkn y': ('bciz',),
    }
    # Additional test from AdjacentOnePair for i alone.
    G = (B,C+J,I,K+Z,Y)
    failures = set()
    for x in map(sum,product(*((0,g) for g in G))):
        if 0 in table[x]:
            continue
        if (x & (B+C)).bit_count() != 1 and (x & (J+K)).bit_count() == 1 and \
                (x & (Y+Z)).bit_count() == 1:
            continue
        failures.add(x)
    assert count_test(G, failures) is None
    print('Isolated i-position test passed.')


if __name__ == '__main__':
    run()
