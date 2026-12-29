# SPDX-License-Identifier: MIT
"""Generate all admissible root descriptions, build check.cpp, and replay."""
from itertools import combinations, product
from pathlib import Path
import os
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent


def partitions(items):
    # Fix the least labelled occurrence in the first block.  Treat identical
    # occurrences as distinct until a final deduplication by sorted words.
    if not items:
        yield ()
        return
    for size in range(2, len(items) + 1):
        for rest in combinations(range(1, len(items)), size - 1):
            first = {0, *rest}
            word = tuple(v for k, v in enumerate(items) if k in first)
            if sum(1 if v < 2 else -1 for v in word) % 3:
                continue
            rem = tuple(v for k, v in enumerate(items) if k not in first)
            for tail in partitions(rem):
                yield tuple(sorted((word, *tail)))


def roots():
    # Vertices 0,1 are a,b.  Vertices 2,3 are x,y.  An edge from x or y
    # to both a and b would complete a triangle.  Use the four orbits.
    for adj in [(), ((0, 2),), ((0, 2), (1, 3)), ((0, 2), (0, 3))]:
        edges = '01' + ''.join(str(a) + str(b) for a, b in adj)
        arms = tuple(v for v in range(4)
                     for _ in range(2 - sum(v in pair for pair in adj)))
        for split in sorted(set(partitions(arms))):
            # A two-position block is handled without reference to its parity.
            flags = [[0] if len(w) == 2 else [0, 1] for w in split]
            for labels in product(*flags):
                words = [str(z) + ''.join(map(str, w)) for z, w in zip(labels, split)]
                # Each exceptional statement below has a single residual block
                # of size four or two size-four blocks. No parity was dropped.
                for a, b in product(range(3), range(6)):
                    if (a, b) == (1, 4) and (edges, words) in (
                            ('01', ['00023', '01123']),
                            ('010213', ['00123']),
                            ('010203', ['01123'])):
                        continue
                    if ((a, b) in {(0, 1), (1, 0)}
                            and edges == '010213' and words == ['10123']):
                        continue
                    yield ' '.join([str(a), str(b), edges, *words])


def example(n, edges, terminals, special, missing):
    assert all(0 <= x < n and 0 <= y < n and x != y for x, y in edges)
    assert len({tuple(sorted(e)) for e in edges}) == len(edges)
    adj = [set() for _ in range(n)]
    for x, y in edges:
        adj[x].add(y)
        adj[y].add(x)
    assert all(len(a) == 3 - (i in terminals) for i, a in enumerate(adj))
    assert all(not (adj[x] & adj[y]) for x, y in edges)
    part = {0: 0}
    q = [0]
    for x in q:
        for y in adj[x]:
            if {x, y} == set(special):
                continue
            if y not in part:
                part[y] = 1 - part[x]
                q.append(y)
            assert part[x] != part[y]
    assert len(q) == n and part[special[0]] == part[special[1]]
    # The closure is simple, triangle-free and bridgeless.
    x, y = terminals
    assert y not in adj[x] and not (adj[x] & adj[y])
    closed = edges + [terminals]
    for skip in closed:
        reached = {0}
        for _ in range(n):
            for e in closed:
                if e != skip and reached.intersection(e):
                    reached.update(e)
        assert len(reached) == n
    accepted = set()
    for bits in product(range(2), repeat=len(edges) + 2):
        d = [0] * n
        d[x], d[y] = bits[-2:]
        for w, (u, v) in zip(bits, edges):
            d[u] += w
            d[v] += w
        if any(d[u] == d[v] for u, v in edges):
            continue
        for i, j in product(range(3), repeat=2):
            c, f = bits[-2:]
            if i + c != d[x] and j + f != d[y]:
                accepted.add((i + 3*c, j + 3*f))
    assert set(product(range(6), repeat=2)) - accepted == missing
    print(f'Example {n} accepts {len(accepted)}/36, missing {sorted(missing)}', flush=True)


def main():
    assert __debug__, 'Run Python without -O'
    example(8, [(2, 0), (3, 1), (4, 0), (5, 1), (6, 2), (6, 4),
                (6, 5), (7, 3), (7, 4), (7, 5), (2, 3)], (0, 1), (2, 3),
            {(1, 4), (4, 1)})
    example(10, [(2, 0), (3, 1), (4, 0), (5, 1), (6, 2), (6, 4), (7, 3),
                 (7, 5), (8, 4), (8, 5), (9, 6), (9, 7), (9, 8), (2, 3)],
            (0, 1), (2, 3), {(0, 1), (1, 0), (4, 5), (5, 4)})
    cases = list(roots())
    assert len(cases) == len(set(cases)) == 1939
    with tempfile.TemporaryDirectory(dir=HERE) as td:
        exe = Path(td) / ('check.exe' if os.name == 'nt' else 'check')
        subprocess.run([os.getenv('CXX', 'g++'), '-std=c++20', '-O3',
                        str(HERE/'check.cpp'), '-o', str(exe)], check=True)
        subprocess.run([str(exe)], text=True, input='\n'.join(cases) + '\n',
                       check=True)
        # Deal with the only two remaining same-bit demands. No virtual
        # three-position replacement is allowed in this pass.
        edge_cases = ['0 1 010213 10123', '1 0 010213 10123']
        subprocess.run([str(exe), '--edge'], text=True,
                       input='\n'.join(edge_cases) + '\n', check=True)


if __name__ == '__main__':
    main()
