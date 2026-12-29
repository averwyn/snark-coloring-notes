# SPDX-License-Identifier: MIT
"""Finite checks used by AdjacentEnds.md. Standard-library Python 3."""
from itertools import product
from collections import Counter

SPINS = (-1, 1)
PAIRS = ((1, 1), (-1, 1), (-1, -1))
ONE = ((1,), (-1,))
COUNTS = Counter()


def check_capacity_words(edges, vertices, variables, ports, incident, bits):
    """Independently fit actual capacity words to the selected spins."""
    words = {}
    for v in vertices:
        positions = list(incident[v])
        spins = tuple(bits[k] for k in positions) + ports.get(v, ())
        total = sum(spins)
        choices = []
        for h in product(range(5) if abs(total) == 1 else (0,), repeat=3):
            if abs(total) == 1 and (min(h) != 0 or sum(h) != 4):
                continue
            if abs(total) == 1:
                for k, (u, mark) in enumerate(variables):
                    if u == v and mark in ('P', 'N'):
                        r = positions.index(len(edges)+k)
                        required = {'P': (1, 2), 'N': (2, 1)}[mark][spins[r] == total]
                        if h[r] < required:
                            break
                else:
                    choices.append(h)
            else:
                choices.append(h)
        words[v] = (total, choices)
    # A witness is a collection of words compatible at each internal edge.
    ordered = sorted(vertices, key=lambda v: len(words[v][1]))
    used = {}

    def extend():
        if len(used) == len(vertices):
            return True
        v = ordered[len(used)]
        total, choices = words[v]
        for choice in choices:
            for r, k in enumerate(incident[v]):
                if k >= len(edges):
                    continue
                other = edges[k].replace(v, '')
                if other not in used:
                    continue
                if total == words[other][0]:
                    break
                if abs(total) == abs(words[other][0]) == 1:
                    if choice[r] + used[other][incident[other].index(k)] < 5:
                        break
            else:
                used[v] = choice
                if extend():
                    return True
                del used[v]
        return False

    if not extend():
        raise ValueError(('word check', edges, variables, ports, bits))


def admissible(edges, vertices, variables, ports, incident, required):
    """Check all words in spin notation, including stationary external spins."""
    for bits in product(SPINS, repeat=len(edges) + len(variables)):
        totals = {v: sum(bits[k] for k in incident[v]) + sum(ports.get(v, ())) for v in vertices}
        mixed = {v for v in vertices if abs(totals[v]) == 1}
        if 'i' not in mixed and 'j' not in mixed:
            continue
        if ('i' in mixed and 'j' in mixed and bits[len(edges)] == bits[len(edges)+1]):
            continue
        if any((v in mixed) != (needed == 'M') for v, needed in required.items()):
            continue
        if any(totals[v] == totals[w] for v, w in edges):
            continue
        # Saturated endpoints sharing an edge already have the same spin.
        charges = {}
        for k, (v, mark) in enumerate(variables):
            if v in mixed and mark in ('P', 'N'):
                assert v not in charges
                majority = bits[len(edges)+k] == totals[v]
                charges[v] = 1 if majority == (mark == 'N') else 2
        adj = {v: [] for v in mixed}
        for v, w in edges:
            if v in mixed and w in mixed:
                adj[v].append(w)
                adj[w].append(v)
        if any(len(adj[v]) + int(v in charges) > 2 for v in mixed):
            continue
        seen = set()
        for v in mixed:
            if v in seen:
                continue
            todo, part = [v], set()
            while todo:
                a = todo.pop()
                if a not in part:
                    part.add(a)
                    todo.extend(adj[a])
            if sum(len(adj[a]) for a in part) >= 2 * len(part):
                break
            if sum(1 + charges.get(a, 0) for a in part) > 5:
                break
            seen |= part
        else:
            check_capacity_words(edges, vertices, variables, ports, incident, bits)
            return True
    return False


def check(label, internal, ports, marks, mixed, saturated=''):
    edges = internal.split()
    vertices = sorted(set(''.join(edges)))
    variables = [('i', '*'), ('j', '*')] + [(v, mark) for v, mark in marks if mark]
    incident = {v: [k for k, e in enumerate(edges) if v in e]
                   + [len(edges)+k for k, (w, _) in enumerate(variables) if v == w]
                for v in vertices}
    required = {v: 'M' for v in mixed}
    required.update({v: 'S' for v in saturated})
    assert set(ports) <= set(mixed)
    assert all(len(incident[v]) + len(ports.get(v, ())) == 3 for v in vertices)
    if not admissible(edges, vertices, variables, ports, incident, required):
        raise ValueError((label, edges, ports, variables, required))
    COUNTS[label] += 1


def parity(pair):
    return pair[0] * pair[1]


def different_ends():
    for d in SPINS:
        for c in SPINS:
            check('same cubic g', 'gi gj iu jv uv',
                  {'g': (c,), 'u': (d,), 'v': (-d,)}, [], 'guv')
        for mark in 'PN':
            check('same marked g', 'gi gj iu jv uv',
                  {'u': (d,), 'v': (-d,)}, [('g', mark)], 'uv', 'g')
    for a, b in [('', ''), ('', 'N'), ('N', 'N'), ('N', 'P'), ('', 'P'), ('P', 'P')]:
        for left, right, d, e in product(ONE if a else PAIRS, ONE if b else PAIRS, SPINS, SPINS):
            if not a and not b:
                keep = (parity(left) != parity(right)
                        or (left == right and (parity(left) == 1 or d != e)))
            elif 'N' in (a, b):
                keep = True
            elif not a:
                keep = parity(left) * d * e == 1 or left == (d, d)
            else:
                keep = d != e and (left[0] == d or right[0] == e)
            if keep:
                check('distinct branches', 'gi hj iu jv uv',
                      {'g': left, 'h': right, 'u': (d,), 'v': (e,)},
                      [('g', a), ('h', b)], 'ghuv')
    # The physically crossed case r=e, s=d. Free z,w may use the N tests.
    core = 'gi hj iu jv uv ud ve ge hd '
    initial = [('g', 'P'), ('h', 'P')]
    for a, b in product(('', 'P', 'N'), repeat=2):
        for left, right in product(ONE if a else PAIRS, ONE if b else PAIRS):
            check('physical crossings', core + 'dz ew', {'z': left, 'w': right},
                  initial + [('z', a), ('w', b)], 'zw')
    check('common y', core + 'dz ez', {}, initial + [('z', '*')], 'z')


def common_end():
    for mark in ('', 'P', 'N'):
        for left, z in product(PAIRS, ONE if mark else PAIRS):
            if parity(left) == 1:
                right = tuple(-x for x in left)
            elif mark or parity(z) == -1:
                continue
            else:
                right = left
            check('common end path', 'gi hj iu ju uv',
                  {'g': left, 'h': right, 'v': z}, [('v', mark)], 'ghuv')
    for left, right, d, mark in product(PAIRS, PAIRS, SPINS, 'PN'):
        if parity(left) != parity(right):
            check('two repeated vertices', 'gi hj iu ju uv ga ha gb hb az bw',
                  {'z': left, 'w': right, 'v': (d,)}, [('v', mark)], 'zwv')


if __name__ == '__main__':
    different_ends()
    common_end()
    for key, value in sorted(COUNTS.items()):
        print(key, value)
    print('verified', sum(COUNTS.values()))
