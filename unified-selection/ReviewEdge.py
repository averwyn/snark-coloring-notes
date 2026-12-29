# SPDX-License-Identifier: MIT
"""Independent checks for check.cpp, carried out on a temporary trace.

Usage: python -B ReviewEdge.py [directory containing check.cpp and run.py]
The proof search is instrumented for witness output, never trusted to identify
the necessary children. Rebuild all required children from each accepted plan.
A witness certificate must occur before any use, except when the child is
impossible by simplicity or triangle-freeness. The only permitted exclusions
are the fully exposed exceptional graphs from the second pass. These are
recognized independently by walking neighborhoods. No trace file is retained.
The mathematical two- and three-position substitution results are assumed.
"""
from collections import Counter
from itertools import product
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile


def chars(t):
    return tuple((ord(c) - 65 for c in t))


def pair(A):
    return list(zip(A[::2], A[1::2]))


def parse(s):
    """Decode a labelled state. Incidence order matters for a witness."""
    p, e, *parts = s.split()
    return (tuple(map(int, p)), pair(chars(e)), [chars(x[1:]) for x in parts if x[0] == '@'], [(int(x[0]), chars(x[1:])) for x in parts if x[0] != '@'])


def key(p, e, f, z):
    """For coverage, edge and component order and the port order are immaterial."""
    return (p, tuple(sorted((tuple(sorted(x)) for x in e))), tuple(sorted((tuple(sorted(x)) for x in f))), tuple(sorted(((a, tuple(sorted(b))) for a, b in z))))


def bad(e):
    adj = {}
    for x, y in e:
        a = adj.setdefault(x, set())
        b = adj.setdefault(y, set())
        if x == y or y in a or a & b:
            return True
        a.add(y)
        b.add(x)
    return False


def literal(v, e):
    return len(v) == 3 and len(set(v)) == 3 and (not any((x in v and y in v for x, y in e)))


def require(p, e, f, z):
    """Demand an earlier certificate for this mathematical child, after normalizing."""
    if bad(e):
        return
    n = len(p)
    zz = []
    ff = f.copy()
    ee = e.copy()
    pp = p
    for j, (a, v) in enumerate(z):
        assert len(v) >= 2 and sum((1 - 2 * p[x] for x in v)) % 3 == 0, (p, e, f, z)
        if len(v) == 2:
            ff.append(v)
            continue
        if literal(v, e):
            side = 1 - p[v[0]]
            if edge and a == side:
                counters['singleton'] += 1
                require(p + (side,), e + [(x, n) for x in v], f, z[:j] + z[j + 1:])
            elif not edge:
                counters['virtual'] += 1
                ee.extend(((x, len(pp)) for x in v))
                pp = pp + (side,)
                continue
        zz.append((a, v))
    k = key(pp, ee, ff, zz)
    if k not in covered:
        raise ValueError(('missing', p, e, f, z, 'normalized', k))


def refine(g, j, S, free=False, unequal=False):
    """Generate splits by labelled subsets. Try both parity assignments. """
    p, e, f, z = g
    a, v = z[j]
    zz = z[:j] + z[j + 1:]
    n = len(p)
    extra = tuple(range(n, n + len(S)))
    sides = tuple((1 - p[v[i]] for i in S))
    a ^= sum(sides) % 2
    E = e + [(v[i], x) for i, x in zip(S, extra)]
    pp = p + sides
    rem = tuple((v[i] for i in range(len(v)) if i not in S))
    if len(S) == 1:
        for i, w in enumerate(rem):
            if v[S[0]] != w and p[w] != sides[0]:
                counters['leaf'] += 1
                require(pp, E + [(w, n)], f, zz + [(a, rem[:i] + rem[i + 1:] + extra)])
        if free:
            counters['free'] += 1
            require(pp, E, f, zz + [(a, rem + extra + extra)])
    if unequal:
        assert len(S) == 2 and len(v) == 4
        counters['adj'] += 1
        require(pp, E + [extra], f, zz + [(a, rem + extra)])
    seen = set()
    for mask in range(1 << len(rem)):
        pieces = tuple((tuple((x for i, x in enumerate(rem) if mask >> i & 1 == b)) + extra for b in [0, 1]))
        if min(map(len, pieces)) < 2:
            continue
        if any((sum((1 - 2 * pp[x] for x in side)) % 3 for side in pieces)):
            continue
        if frozenset(pieces) in seen:
            continue
        seen.add(frozenset(pieces))
        for sig in [0, 1]:
            counters['split' + str(len(S))] += 1
            pair = [(sig, pieces[0]), (sig ^ a, pieces[1])]
            try:
                require(pp, E, f, zz + pair)
            except ValueError:
                require(pp, E, f, zz + pair[::-1])


def audit(g, op, a, b):
    """Recompute every incidence, parity target, pin and relevant child."""
    p, e, f, z = g
    assert not bad(e)
    if op == 'P':
        refine(g, a, [b], True)
        return
    if op == 'X':
        assert edge and (not z) and (not f) and (len(p) == 10)
        adj = [set() for _ in p]
        for x, y in e:
            adj[x].add(y)
            adj[y].add(x)
        X, Y = (2, 3)
        A, B = (0, 1)
        U, = adj[X] - {A}
        V, = adj[Y] - {B}
        L, = adj[A] - {B, X}
        R, = adj[B] - {A, Y}
        P, = adj[U] & adj[V]
        Q, = adj[L] & adj[R]
        assert len({A, B, X, Y, U, V, L, R, P, Q}) == 10
        assert adj[X] == {A, U} and adj[Y] == {B, V} and (adj[A] == {X, B, L}) and (adj[B] == {Y, A, R})
        assert adj[L] == {A, U, Q} and adj[R] == {B, V, Q}
        assert adj[P] == {U, V, Q} and adj[Q] == {L, R, P}
        assert adj[U] == {X, L, P} and adj[V] == {Y, R, P}
        return
    assert op == 'W' and len(b) == len(p)
    d = [int(w).bit_count() for w in b]
    bits = [[int(w) >> i & 1 for i in (2, 1, 0)] for w in b]
    for u, v in e:
        assert bits[u].pop() == bits[v].pop() and d[u] != d[v]
    for u, v in f:
        assert (d[u], bits[u].pop()) != (d[v], bits[v].pop())
    for j, (par, v) in enumerate(z):
        h = a >> j & 1
        fields = [bits[u].pop() for u in v]
        assert (sum(fields) + h * len(v)) % 2 == par
        pins = {}
        for i, u in enumerate(v):
            if d[u] % 2 == p[u] ^ 1 ^ h:
                assert d[u] - fields[i] in [0, 2]
                pins[i] = (p[u], 1 - (d[u] - fields[i]) // 2)
                refine(g, j, [i])
        assert len(pins) <= 2
        if len(pins) == 2:
            (p1, d1), (p2, d2) = pins.values()
            refine(g, j, list(pins), unequal=p1 != p2 and d1 != d2)
    for u, r in zip([2, 3], demands):
        c, s = divmod(r, 3)
        assert bits[u].pop() == c and d[u] != s + c
    assert all((not w for w in bits))


def root(s):
    _, a, b, e, *parts = s.split()
    return ((int(a), int(b)), ((0, 0, 1, 1), pair(tuple(map(int, e))), [], [(int(w[0]), tuple(map(int, w[1:]))) for w in parts]))


def expected(edge):
    """Independently enumerate all nine direct patterns and their restricted-growth-string partitions."""
    layouts = set()

    def enumerate_rgs(L, W=()):
        if len(L) == 0:
            yield W
            return
        for i in range(len(W)):
            yield from enumerate_rgs(L[1:], W[:i] + (W[i] + (L[0],),) + W[i + 1:])
        yield from enumerate_rgs(L[1:], W + ((L[0],),))
    for x, y in product([-1, 0, 1], repeat=2):
        es = tuple(((u, v) for u, v in [(x, 2), (y, 3)] if u >= 0))
        arms = [0, 0, 1, 1, 2, 2, 3, 3]
        for u, v in es:
            arms.remove(u)
            arms.remove(v)
        for W in enumerate_rgs(arms):
            if any((sum((1 if i <= 1 else -1 for i in c)) % 3 for c in W)):
                continue
            perms = [(i, 1 - i, 2 + j, 3 - j) for i, j in product([0, 1], repeat=2)]
            canon = min((tuple(sorted(((P[u], P[v]) for u, v in es))) for P in perms))
            P = next((P for P in perms if tuple(sorted(((P[u], P[v]) for u, v in es))) == canon))
            for par in product(*[[0, 1] if len(w) > 2 else [0] for w in W]):
                layouts.add((canon, tuple(sorted(((a, tuple(sorted((P[u] for u in w)))) for a, w in zip(par, W))))))
    need = set()
    for es, z in layouts:
        for i, j in product(range(3), range(6)):
            k = key((0, 0, 1, 1), [(0, 1), *es], [], z)
            if (i, j) == (1, 4) and len(es) == 0 and (z == ((0, (0, 0, 2, 3)), (0, (1, 1, 2, 3)))):
                continue
            if (i, j) == (1, 4) and len(es) == 2 and (len(z) == 1) and (z[0][0] == 0):
                continue
            extra = (i, j) in [(0, 1), (1, 0)] and es == ((0, 2), (1, 3)) and (z == ((1, (0, 1, 2, 3)),))
            if edge == extra:
                need.add(((i, j), k))
    return need


def verify(fn, is_edge):
    global counters, covered, demands, edge
    edge = is_edge
    covered = set()
    roots = set()
    counters = Counter()
    target = None
    for num, row in enumerate(open(fn), 1):
        if row.startswith('R '):
            if target:
                require(*target)
            demands, target = root(row)
            roots.add((demands, key(*target)))
            covered.clear()
        elif row[:2] in ('W ', 'P ', 'X '):
            if row[0] == 'X':
                op, a, b, s = ('X', 0, 0, row[2:])
            else:
                op, a, b, s = row.split(maxsplit=3)
                a = int(a)
                b = int(b) if op == 'P' else b
            g = parse(s)
            try:
                audit(g, op, a, b)
            except Exception:
                print('failed', fn, num, row)
                raise
            covered.add(key(*g))
            counters[op] += 1
    if target:
        require(*target)
    need = expected(edge)
    print(fn.name, 'distinct normalized roots', len(roots), 'expected', len(need), dict(counters), flush=True)
    assert roots == need, (list(roots - need)[:1], list(need - roots)[:1])


def instrument(s):
    def sub(a, b):
        nonlocal s
        assert s.count(a) == 1, (a, s.count(a))
        s = s.replace(a, b)
    sub('    eng.proven.clear();', '    eng.proven.clear(); cout<<"R "<<line<<"\\n";')
    sub('        ++exceptions;', '        ++exceptions; cout<<"X "<<g.name()<<"\\n";')
    sub('        if (!check(H, depth + 1))\n          continue;\n        return true;', '        if (!check(H, depth + 1))\n          continue;\n        cout<<"P "<<j<<" "<<i<<" "<<g.name()<<"\\n"; return true;')
    sub('    if (done)\n      ++settled;', '    if (done)\n      ++settled;\n    cout<<"W "<<s.selected.orient<<" ";\n    for(int v:s.selected.words)cout<<v;\n    cout<<" "<<g.name()<<"\\n";')
    return s


def main():
    if not __debug__:
        raise RuntimeError("Assertions are required. Do not use Python -O.")
    here = Path(__file__).resolve().parent
    base = Path(sys.argv[1]) if len(sys.argv) > 1 else here
    source = instrument((base / "check.cpp").read_text(encoding="utf-8"))
    all_roots = list(runpy.run_path(str(base / "run.py"))["roots"]())
    assert len(all_roots) == 1939
    secondary = ["0 1 010213 10123", "1 0 010213 10123"]
    with tempfile.TemporaryDirectory(dir=here) as td:
        path = Path(td)
        cpp = path / "instrumented.cpp"
        exe = path / ("checker.exe" if os.name=="nt" else "checker")
        cpp.write_text(source, encoding="utf-8")
        subprocess.run([os.getenv("CXX","g++"), "-std=c++20", "-O3", 
                        str(cpp), "-o", str(exe)], check=True)
        for name, cases, opts in [("edge", secondary, ["--edge"]),
                                  ("main", all_roots, [])]:
            trace = path / (name + ".trace")
            with trace.open("w") as out:
                subprocess.run([str(exe), *opts], text=True, stdout=out,
                               input="\n".join(cases)+"\n", check=True)
            verify(trace, bool(opts))


if __name__ == "__main__":
    main()
