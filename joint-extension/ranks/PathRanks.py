"""Finite checks for PathRanks.md. Only the project check.py module is used."""
from pathlib import Path
import sys
here = Path(__file__).resolve().parent
for root in (here, here.parent, here.parent / "mix" / "release"):
    if (root / "check.py").exists():
        sys.path.insert(0, str(root))
        break
from check import N, M, O, S, W, image, need, pairs, product

P, Q = 3995577, 2097150
U = (1 << 22) - 1
T = {1: M}
for j in range(2, 8):
    T[j] = tuple(image(O(r, P), M) for r in T[j - 1])
need(all(r == U for r in T[6]) and T[6] == T[7])
lengths = range(2, 7)
R, Y = 3729201, 4126653
terminals = (R, Y, U)
need([image(O(a, b), M) for a, b in pairs((P, Q), 2)] == [U, R, Y])
need(all(image(O(x, P), M) == U for x in terminals))
need(all(O(a, b) & c for a, b, c in pairs((P, Q), 3)))
need(all(O(a, b) & r for a, b in pairs((P, Q), 2) for r in terminals))
need(all(T[j][0] & 1 for j in range(4, 7)))

# At a mixed vertex the direct edge to a saturated neighbor of bit x
# admits every mixed state whose first coordinate is x.
require = [M[0], M[21]]
need(all(require[x] == sum(1 << i for i in N if S[i][0] == x and S[i][1] % 3)
         for x in (0, 1)))
E = [1, 1 << 21] + [O(require[x], require[y]) for x, y in pairs((0, 1), 2)]
L = [tuple(O(1 << i, require[x]) for i in N) for x in (0, 1)]
need(all(O(require[x], require[y]) & require[z] != 0 if len({x, y, z}) > 1
         else O(require[x], require[y]) & require[z] == 0
         for x, y, z in product((0, 1), repeat=3)))
need(all(x & r for x in E for r in terminals))
need(all(bool(image(x, a) & y) == ((x, y) != (R, R))
         for x, y in product(terminals, repeat=2) for a in L))
E.extend(image(r, a) for r in terminals for a in L)
print("Endpoint masks", E)

# For every cycle put the operation at a B-leaf before its departing link.
def compose(m, n):
    return tuple(image(x, n) for x in m)

steps = {compose(a, T[j]) for a in L for j in lengths}
cycles = steps.copy()
while True:
    need(all(any(row >> i & 1 for i, row in enumerate(z)) for z in cycles))
    larger = cycles | {compose(x, y) for x in cycles for y in steps}
    if larger == cycles:
        break
    cycles = larger
print("Cycle steps", len(steps), "products at closure", len(cycles))

# Endpoint classes 0,1 are saturated. Classes 2,3,4 are respectively
# B2 with zero, one or two incoming ones. Classes 5,6 are weak terminals
# at a B1 vertex. Classes 7 through 10 are the other terminal masks.
def exceptions(empty, threes, two_threes, alternating, j):
    bad = set()
    left = (0, 1)
    weak = (5, 6)
    if empty and j == 3:
        bad.update([(0, 0), (1, 1)])
    if two_threes and j == 2:
        bad.update(product(left, left))
    if (empty and j == 2) or (two_threes and j == 3):
        bad.update(product(left, weak))
    if threes and j == 2:
        bad.update(product(weak, left))
    if threes and j == 3:
        bad.update(product(weak, weak))
    if j == 2:
        bad.update((2 + 2*x, 2 + 2*y) for x, y in alternating)
    return bad

# Each state consists of the vector of exact arriving sets after a
# prefix of pairs (link, B1 bit), plus a short descriptor of that prefix.
initial = (tuple(E), True, True, False, ((0, 1), (1, 0)))
seen = {initial}
todo = [initial]
for v, empty, threes, two_threes, alternating in todo:
    for j in lengths:
        b = tuple(image(x, T[j]) for x in v)
        bad = {(i, k) for i, x in enumerate(b) for k, y in enumerate(E) if not x & y}
        need(bad == exceptions(empty, threes, two_threes, alternating, j))
        for c, a in enumerate(L):
            new = (tuple(image(x, a) for x in b), False, threes and j == 3,
                   (empty and j == 2) or (two_threes and j == 3),
                   tuple((x, 1 - y) for x, y in alternating if j == 2 and c == y))
            if new not in seen:
                seen.add(new)
                todo.append(new)
print("Prefix states", len(seen), "endpoint pairs checked", len(seen) * len(lengths) * len(E)**2)
# Counterexample to removing all restrictions in the split model.
need(O(R, R) == (1 | (1 << 21)) and not image(O(R, R), M) & O(R, R))
print("Two adjacent branch vertices fail under four weak leaf offers.")
print("All finite tests passed.")
