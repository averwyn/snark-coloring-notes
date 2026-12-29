# SPDX-License-Identifier: MIT
"""Independent audit of the index-four layout file, with no generator imports.

Run python -B check_four.py layouts.txt.  The file is read, never modified.
The optional --mutations flag checks rejection of several deliberately bad lists.
"""

from bisect import bisect_left
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def relabelings():
    # Recover the group as all permutations preserving mates and preserving
    # the unordered partition into two sides. In particular the sides may swap.
    for p in permutations(range(8)):
        if len({p[i] // 4 for i in range(4)}) != 1:
            continue
        if all(p[j] // 2 == p[j+1] // 2 for j in (0, 2, 4, 6)):
            yield p


def matchings():
    # Pick the occupied vertices on the left, then an injection into the right.
    for n in range(5):
        for left in combinations(range(4), n):
            for right in permutations(range(4, 8), n):
                yield tuple(zip(left, right))


# Use two bits per label. Digits 0,1,2 count incidences, so a vector sum
# within the available inventory is ordinary addition without interdigit carry.
DOUBLE = 0xAAAA
LOW = 0xFFFF


def unit(i):
    return 1 << (2*i)


def occupied(w):
    # Turn 00,01,10 into 00,01,11 for simultaneous incidence counts.
    return w | ((w & DOUBLE) >> 1)


def size(w):
    return occupied(w).bit_count()


def rank(w):
    # Zero means forbidden. All legal keys sort by length then multiplicities.
    t = size(w)
    if t < 2 or (size(w & 255) - size(w >> 8)) % 3:
        return 0
    if t == 3 and (w & DOUBLE):
        return 0
    return (t << 16) + w


@lru_cache(None)
def choices(inventory):
    # Produce every subinventory that could be the first of two or more
    # remaining words, without prescribing any sequence of shapes.
    digits = [range(1 + ((inventory >> (2*i)) & 3)) for i in range(8)]
    half = size(inventory) // 2
    result = []
    for parts in product(*digits):
        if sum(parts) <= half:
            key = rank(sum(n * unit(i) for i, n in enumerate(parts)))
            if key:
                result.append(key)
    return sorted(result)


def partitions(inventory, lower=1):
    # Enumerate each multiset once. In a nondecreasing list the first word
    # has length at most half the total unless the remainder is one word.
    if rank(inventory) >= lower:
        yield (inventory,)
    possible = choices(inventory)
    for k in range(bisect_left(possible, lower), len(possible)):
        key = possible[k]
        w = key & LOW
        for tail in partitions(inventory - w, key):
            yield (w,) + tail


def crossing_count(edges, switched):
    return sum(((switched >> i) ^ (switched >> j)) & 1 for i, j in edges)


def cut_checker(edges, inventory):
    # Fix switched pieces first. Their combined incidence vector suffices.
    # For each possible switch of explicit endpoints d, test q>=m and
    # q+m>=2. The two trivial switches are excluded. Here m counts split
    # mates, q counts crossing edges lost, including exits of all pieces.
    tests = []
    for d in range(256):
        m = ((d ^ (d >> 1)) & 0x55).bit_count()
        needed = max(m, 2-m) - crossing_count(edges, d)
        if needed > 0:
            assigned = sum((3 * unit(i)) for i in range(8) if (d >> i) & 1)
            tests.append((assigned & occupied(inventory), needed))

    @lru_cache(None)
    def fails(z):
        # We omit the last word by complementation, so z never equals the
        # whole inventory. The empty switch on D matters only when z!=0.
        if z == 0:
            return any(a and a.bit_count() < b for a, b in tests)
        slots = occupied(z)
        return any((a ^ slots).bit_count() < b for a, b in tests)

    def allowed(words):
        if fails(0):
            return False
        sums = [0]
        for w in words[:-1]:
            added = [z + w for z in sums]
            if any(map(fails, added)):
                return False
            sums.extend(added)
        return True

    return allowed


def possible_twos(edges):
    # A two-terminal piece cannot be suppressed only if its exterior
    # vertices are adjacent or have a common neighbor. In a maximum cut,
    # opposite-side vertices sharing a neighbor use one uncut edge.
    adj = [set() for _ in range(8)]
    for i, j in (*edges, (0, 1), (2, 3), (4, 5), (6, 7)):
        adj[i].add(j)
        adj[j].add(i)
    return {unit(i) + unit(j) for i in range(4) for j in range(4, 8)
            if j in adj[i] or adj[i] & adj[j]}


def audit_target():
    # Use the FULL labeled set, without fixing any representative of E.
    # Each row is represented by its crossing matching and sorted words.
    target = set()
    stats = [[0] * 5 for _ in range(5)]
    for edges in matchings():
        c = len(edges)
        a = stats[c]
        a[0] += 1
        inventory = DOUBLE - sum(unit(i) + unit(j) for i, j in edges)
        twos = possible_twos(edges)
        allowed = cut_checker(edges, inventory)
        for words in partitions(inventory):
            a[1] += 1
            if any(size(w) == 2 and w not in twos for w in words):
                continue
            a[2] += 1
            if allowed(words):
                a[3] += 1
                a[4] += 1 << sum(size(w) > 2 for w in words)
                target.add((edges, tuple(sorted(words))))
    require(sum(row[0] for row in stats) == 209, "wrong matching count")
    require(sum(row[3] for row in stats) == len(target), "repeated labeled row")
    return target, stats


def expand(lines, group, target):
    # Parse independently from the recursive checker. The full labeled
    # orbit of each representative must be new and contained in target.
    seen = set()
    counts = [[0, 0, 0] for _ in range(5)]
    for line in lines:
        first, *tail = line.split()
        e = "" if first == "-" else first
        require(len(e) % 2 == 0 and all(ch in "01234567" for ch in e),
                "bad crossing code")
        edges = tuple(zip(map(int, e[::2]), map(int, e[1::2])))
        require(len(set(e)) == len(e) and all(i < 4 <= j for i, j in edges),
                "not a crossing matching")
        require(tail and all(all(ch in "01234567" for ch in w) for w in tail),
                "bad word code")
        words = [tuple(map(int, w)) for w in tail]
        demand = [2 - e.count(str(i)) for i in range(8)]
        # Check demand before encoding. This also rules out base-four carry.
        require([sum(w.count(i) for w in words) for i in range(8)] == demand,
                "incorrect incidence demand")
        orbit = set()
        for p in group:
            x = tuple(sorted(tuple(sorted((p[i], p[j]))) for i, j in edges))
            y = tuple(sorted(sum(unit(p[i]) for i in w) for w in words))
            orbit.add((x, y))
        require(orbit <= target, "invalid orbit")
        require(orbit.isdisjoint(seen), "repeated orbit")
        seen.update(orbit)
        # A distinct triple on one side of four vertices contains mates.
        # A singleton would create a triangle. Every t>2 is therefore free.
        roots = 1 << sum(len(w) > 2 for w in words)
        box = counts[len(edges)]
        box[0] += 1
        box[1] += roots
        box[2] += roots * len(orbit)
    require(seen == target, "missing orbit")
    return counts


def mutations(lines, group, target, expected):
    require(expand(reversed(lines), group, target) == expected,
            "wrong order dependence")
    tests = [
        (lines[1:], "missing orbit"),
        ([lines[0]] + lines, "repeated orbit"),
        (["0405 01234567"], "not a crossing matching"),
        (["- 1234567"], "incorrect incidence demand"),
        (["- 04 01122334556677"], "invalid orbit"),
        (["- 00114455 22336677"], "invalid orbit"),
    ]
    for entries, message in tests:
        try:
            expand(entries, group, target)
        except ValueError as ex:
            require(str(ex) == message, "unexpected reason for rejection")
        else:
            raise RuntimeError("undetected mutation")
    print("Reversal and six rejection tests passed.")


def main():
    require(len(sys.argv) == 2 or (len(sys.argv) == 3 and sys.argv[2] == "--mutations"),
            "usage: python -B check_four.py layouts.txt [--mutations]")
    lines = [s for s in Path(sys.argv[1]).read_text(encoding="ascii").splitlines() if s.strip()]
    group = tuple(relabelings())
    require(len(set(group)) == len(group) == 128, "incorrect permutation group")
    target, stats = audit_target()
    counts = expand(lines, group, target)
    print("crossings matchings raw after_two labeled labeled_roots orbits roots")
    for c, (row, box) in enumerate(zip(stats, counts)):
        require(row[4] == box[2], "incorrect root multiplicities")
        print(c, *row, *box[:2])
    total = sum(row[0] for row in counts)
    roots = sum(row[1] for row in counts)
    require(total == 833 and roots == 6170, "unexpected coverage counts")
    print(f"Verified {total} layout orbits and {roots} root masks.")
    if len(sys.argv) == 3:
        mutations(lines, group, target, counts)


if __name__ == "__main__":
    main()
