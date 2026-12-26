"""Local checks for the theorem on a matching among branch vertices.

Requires only the Python standard library. No downloaded tables.
"""
from itertools import product, combinations_with_replacement as multisets
from functools import lru_cache

def check(p, message='failed check'):
    if not p:
        raise ValueError(message)

bits = (0, 1)
states = [(b, d, h) for b in bits for d in range(b, b + 3)
          for h in range(5 if d in (1, 2) else 1)]
N = range(22)
check(len(states) == len(N))
sat = (0, 21)
mixed = range(1, 21)
P = 3995577
Q = 2097150
all_states = (1 << 22) - 1

def word(i, j, k):
    (a, d, h), (b, e, g), (c, f, w) = states[i], states[j], states[k]
    return (d == e == f == a + b + c and
            (d not in (1, 2) or h + g + w == 4 and min(h, g, w) == 0))

def edge(i, j):
    (a, d, h), (b, e, g) = states[i], states[j]
    return (a == b and d != e and
            (i in sat or j in sat or h + g >= 5))

def state(b, d, h):
    return states.index((b, d, h))

def mask(indices):
    return sum(1 << i for i in set(indices))

def members(v):
    return (i for i in N if v >> i & 1)

words = [w for w in product(N, repeat=3) if word(*w)]
M = tuple(mask(j for j in N if edge(i, j)) for i in N)
check(len(words) == 74 and mask(mixed) == Q)
check(all(M[sat[b]] == mask(i for i in mixed if states[i][0] == b)
          for b in bits))

@lru_cache(None)
def out(x, y):
    return mask(k for i, j, k in words if x >> i & y >> j & 1)

def image(x, matrix):
    v = 0
    for i in members(x):
        v |= matrix[i]
    return v

def step(x):
    return image(out(x, P), M)

def allows(matrix, i, j):
    return bool(matrix[i] >> j & 1)

def verify_chains():
    T = {1: M}
    for k in range(2, 8):
        T[k] = tuple(map(step, T[k-1]))
        check(all(allows(T[k], i, j) == allows(T[k], j, i)
                  for i, j in product(N, repeat=2)))
    sizes = [sum(x.bit_count() for x in T[k]) for k in range(2, 7)]
    check(sizes == [232, 312, 464, 434, 484])
    check(T[6] == T[7] == (all_states,)*22)
    for k in (2, 4, 5, 6):
        check(all(allows(T[k], i, j) for i, j in product(sat, repeat=2)))
    for i, j in product(mixed, repeat=2):
        (a, d, h), (b, e, g) = states[i], states[j]
        check(allows(T[2], i, j) == (a == b))
        if h >= 3 and (a != b or (a == 1 and d == 1) or (a == 0 and d == 2)):
            check(allows(T[3], i, j))
        check(allows(T[4], i, j))
        if a != b or h >= 3:
            check(allows(T[5], i, j))
    for i, j in product(sat, mixed):
        check(allows(T[3], i, j))
        if states[j][2] >= 3 and states[j][0] != states[i][0]:
            check(allows(T[2], i, j))
    print('Chain sizes T2 through T6:', sizes, 'and T7 = T6.')
    return T

def verify_leaves():
    check(all(out(x, y) & z for x, y, z in multisets([P, Q], 3)))
    ends = [out(x, y) for x, y in multisets([P, Q], 2)]
    arrivals = [image(x, M) for x in ends]
    check(arrivals == [all_states, 3729201, 4126653])
    check(all(x & y for x, y in product(ends, arrivals)))
    check(all(step(x) == all_states for x in arrivals))
    check(all(all(x >> i & 1 for i in N if i in sat or states[i][2] >= 3)
              for x in arrivals))
    obstruction = out(arrivals[1], arrivals[1])
    check(obstruction == mask(sat) and not image(obstruction, M) & obstruction)
    print('Leaf arrivals PP, PQ and QQ:', arrivals)
    print('Forced set at each center of the four-PQ-leaf obstruction:', list(members(obstruction)))

def verify_pairs(T):
    count = 0
    for a, b, c, d in product(bits, repeat=4):
        if (a ^ b ^ c ^ d) != 1:
            continue
        t = 1 - (a if a == b else c)
        D, E = a+b+t, c+d+t
        check({D, E} == {1, 2})
        for mark in (-1, 0, 1, 2, 3):
            h = [3 if k == mark else 0 for k in range(4)]
            l = 4 - sum(h[:2])
            r = 4 - sum(h[2:])
            u, v = state(t, D, l), state(t, E, r)
            check(edge(u, v))
            check(word(state(a, D, h[0]), state(b, D, h[1]), u))
            check(word(state(c, E, h[2]), state(d, E, h[3]), v))
            count += 1
    for a in bits:
        t = 1-a
        D, E = a+(1-a)+t, 2*a+t
        check({D,E} == {1,2})
        i = state(a, D, 3)
        check(all(allows(T[3], i, j) for j in mixed))
    # The terminal three-chain crossing leaves the two external bits arbitrary.
    for a, b in product(bits, repeat=2):
        for x in (a,b):
            i, j, k = state(x,x+1,0), state(0,x+1,4), state(1,x+1,0)
            check(word(i,j,k) and edge(k,21) and allows(T[2],j,21))
        check(allows(T[2],21,21))
    print('Verified',count,'paired templates and the two special repairs.')

if __name__ == '__main__':
    T = verify_chains()
    verify_leaves()
    verify_pairs(T)
    print('All local checks passed.')
