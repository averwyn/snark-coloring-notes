"""Extra finite checks for SwitchLeaves.md. Uses PathRanks.py and check.py."""
from PathRanks import (
    N, M, O, S, T, R, Y, U, Q, E, L, image, need, require, compose, terminals, lengths,
    exceptions, product
)
positive = sum(1 << i for i in N if S[i][2] >= 1)
at_most_three = sum(1 << i for i in N if S[i][2] <= 3)
tight = [tuple(O(1 << i, require[x] & positive) for i in N) for x in (0, 1)]
step_types = [(x, m[x]) for m in (L, tight) for x in (0, 1)]
end = E[:2] + [u & at_most_three for u in E[2:5]] + E[5:]
end += [image(t, m) for t in terminals for m in tight] + [Q]
# The terminal indices 5,6 come from unrestricted B1 with weak R.
# The indices 11..14 come from restricted B1 with R or Y.
weak = {5, 6, 11, 12, 13, 14}
need(len(end) == 18)
need(all(u & t for u in end[:5] + [Q] for t in terminals))
need(all(bool(image(x, a) & y) == (x == U or y == U)
         for x, y in product(terminals, repeat=2) for a in tight))
need(all(T[3][i] & Q == Q for i in (0, 21)))
need(T[3][9] == U and (Q >> 9) & 1)
need(all(O(1 << i, Q) & Q for i in N if (Q >> i) & 1))

steps = {compose(a, T[j]) for c, a in step_types for j in lengths}
cycles = steps.copy()
while True:
    need(all(any(row >> i & 1 for i, row in enumerate(z)) for z in cycles))
    larger = cycles | {compose(x, y) for x in cycles for y in steps}
    if larger == cycles:
        break
    cycles = larger
print("Modified cycle steps", len(steps), "products at closure", len(cycles))

initial = (tuple(end), True, True, False, ((0, 1), (1, 0)))
seen = {initial}
todo = [initial]
for v, empty, threes, two_threes, alternating in todo:
    for j in lengths:
        b = tuple(image(x, T[j]) for x in v)
        bad = {(i, k) for i, x in enumerate(b) for k, y in enumerate(end) if not x & y}
        model = exceptions(empty, threes, two_threes, alternating, j)
        lift = lambda i: weak if i == 5 or i == 6 else {i}
        expected = {(x, y) for i, k in model for x in lift(i) for y in lift(k)}
        need(bad == expected)
        for c, a in step_types:
            new = (tuple(image(x, a) for x in b), False, threes and j == 3,
                   (empty and j == 2) or (two_threes and j == 3),
                   tuple((x, 1 - y) for x, y in alternating if j == 2 and c == y))
            if new not in seen:
                seen.add(new)
                todo.append(new)
print("Modified prefix states", len(seen),
      "endpoint pairs checked", len(seen) * len(lengths) * len(end)**2)
print("Switching tests passed.")
