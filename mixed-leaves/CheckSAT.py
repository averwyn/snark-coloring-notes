# SPDX-License-Identifier: MIT
"""Optional direct tests. Does not import the graph generator or parity solver."""
from pathlib import Path
from itertools import product, combinations
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
import pysat

if not __debug__:
    raise RuntimeError('run without -O')

lines = (Path(__file__).resolve().parent / 'Example70.txt').read_text('ascii').splitlines()
n, m, k, l, j = map(int, lines[0].split())
p = list(map(int, lines[1]))
E = [tuple(map(int, s.split()[:2])) for s in lines[2:]]
assert (n,m,k,l,j) == (70,105,0,0,0)
assert len(E) == m == len(set(E)) and len(p) == n
assert all(0 <= u < v < n for u,v in E) and set(p) == {0,1}
A = [[] for _ in p]
for i,(u,v) in enumerate(E,1):
    A[u].append(i)
    A[v].append(i)
assert all(len(r) == 3 for r in A)

def exclude(ids,bits):
    return [(-i if b else i) for i,b in zip(ids,bits)]

# Compare two sums by cancelling their common edge. Forbid every tie.
clauses = []
for i,(u,v) in enumerate(E,1):
    rest = [k for x in (u,v) for k in A[x] if k != i]
    assert len(set(rest)) == 4
    for bits in product((0,1), repeat=4):
        if sum(bits[:2]) == sum(bits[2:]):
            clauses.append(exclude(rest,bits))
for v,inc in enumerate(A):
    for bits in product((0,1), repeat=3):
        flag = m + 1 + v
        changed = (sum(bits) % 2 != p[v])
        clauses.append(exclude(inc,bits) + [flag if changed else -flag])
print('python-sat', pysat.__version__, 'solver cadical195')
for k in (2,3):
    cnf = CardEnc.atmost(lits=list(range(m+1,m+n+1)),bound=k,encoding=EncType.seqcounter)
    with Solver(name='cadical195',bootstrap_with=clauses + cnf.clauses) as s:
        ok = s.solve()
        print('order', n, 'at most', k, 'exceptions:', 'SAT' if ok else 'UNSAT')
        assert ok == (k == 3)
        if ok:
            positive = {i for i in s.get_model() if i>0}
            d = [sum(i in positive for i in row) for row in A]
            assert sum(d[v]%2!=p[v] for v in range(n)) == k
            assert all(d[u]!=d[v] for u,v in E)
            print('model checked using integer sums')

# Independent proper three-edge-colorability query on all 105 edges.
clauses = []
def color(i,c):
    return 3*i-2+c
for i in range(1,m+1):
    row = [color(i,c) for c in range(3)]
    clauses.append(row)
    clauses.extend([-a,-b] for a,b in combinations(row,2))
for inc in A:
    for a,b in combinations(inc,2):
        for c in range(3):
            clauses.append([-color(a,c),-color(b,c)])
with Solver(name='cadical195',bootstrap_with=clauses) as s:
    assert not s.solve()
print('proper three-edge coloring: UNSAT')

