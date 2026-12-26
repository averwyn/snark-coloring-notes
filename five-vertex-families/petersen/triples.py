"""Verify P5 for substitutions at any three Petersen edges, without a SAT solver."""
from itertools import combinations, permutations
from pathlib import Path
import sys
from check import check, edges, slots, states, direct


def relation_masks(path):
    result = [[int(direct(i, j)) for j in range(22)] for i in range(22)]
    matrices = set()
    for k, line in enumerate(path.read_text(encoding="ascii").splitlines(), start=1):
        t, _, size, *entries = line.split()
        M = tuple(map(int, entries))
        check(len(M) == 22 and all(0 <= x < 2**22 for x in M))
        check(sum(x.bit_count() for x in M) == int(size))
        matrices.add((t, M))
        for i, row in enumerate(M):
            for j in range(22):
                if row & (1 << j):
                    result[i][j] |= 1 << k
    check(len(matrices) == k == 77)
    for t, M in matrices:
        transpose = tuple(sum(((row >> j) & 1) << i for i, row in enumerate(M))
                          for j in range(22))
        check((t, transpose) in matrices)
    return result


def automorphisms():
    pairs = [frozenset(map(int, s)) for s in "12 34 13 24 45 35 25 15 23 14".split()]
    for p in permutations(range(1, 6)):
        h = [pairs.index(frozenset(p[i-1] for i in pair)) for pair in pairs]
        image = {e: tuple(sorted(h[v] for v in e)) for e in edges}
        check(set(image.values()) == set(edges))
        yield image


def rectangle(triple, labels, masks):
    check(len(labels) == 10)
    port = {}
    for v, word in enumerate(labels):
        check(len(word) == 6)
        b = list(map(int, word[:3]))
        c = list(map(int, word[3:]))
        d = sum(b)
        check(set(b) <= {0, 1} and min(c) == 0)
        check(sum(c) == (4 if d == 1 or d == 2 else 0))
        for e, x, h in zip(slots[v], b, c):
            port[v, e] = states.index((x, d, h))
    box = []
    for e in edges:
        i, j = (port[v, e] for v in e)
        if e in triple:
            box.append(masks[i][j])
        else:
            check(direct(i, j))
    return tuple(box)


def verify(path):
    masks = relation_masks(path)
    data = {}
    for line in Path(__file__).with_name("triples.txt").read_text().splitlines():
        row = line.split()
        t = tuple(tuple(map(int, edge)) for edge in row[:3])
        check(len(set(t)) == 3 and set(t) <= set(edges) and sorted(t) == list(t))
        data.setdefault(t, []).append(rectangle(t, row[3:], masks))
    group = list(automorphisms())
    covered = set()
    for triple, boxes in data.items():
        for i in range(78):
            for j in range(78):
                options = 0
                for x, y, z in boxes:
                    if (x >> i) & 1 and (y >> j) & 1:
                        options |= z
                check(options == (1 << 78)-1)
        orbit = {tuple(sorted(h[e] for e in triple)) for h in group}
        check(covered.isdisjoint(orbit))
        covered.update(orbit)
        print(" ".join(str(a)+str(b) for a, b in triple), len(orbit), "triples,",
              len(boxes), "templates")
    check(covered == set(combinations(edges, 3)))
    print(f"Verified {len(data)} orbits and {sum(map(len,data.values()))} templates "
          f"covering all {len(covered)} triples and all {78**3} assignments per triple.")


if __name__ == "__main__":
    default = Path(__file__).resolve().parent.parent / "profiles.txt"
    verify(Path(sys.argv[1]) if len(sys.argv) > 1 else default)
