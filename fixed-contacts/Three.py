"""Check all incidence patterns and explicit spin words in Three.md."""
from itertools import permutations, product

core = ('xp', 'xq', 'uv', 'bu', 'bh', '1h', '2h', 'bg')
cases = [
    ('q1 q2 v1 v2 pw uf', '+---++++-----+'),
    ('q1 q2 u1 v2 pw vf', '+---++++--+---'),
    ('p1 q2 v1 v2 qw uf', '+---++++-----+'),
    ('p1 q2 u1 v2 qw vf', '-+-+++-++++-+-'),
    ('p1 q2 u2 v1 qw vf', '-+++-+-++++++-'),
]


def canonical(edges):
    swap = str.maketrans('12', '21')
    return min(tuple(sorted(edges)), tuple(sorted(e.translate(swap) for e in edges)))


def coverage():
    # p,u already see a,b. Each may support just one of the three shared contacts.
    target = set()
    for order1 in permutations('12w'):
        for order2 in permutations('12f'):
            edges = [x+y for x,y in zip('pqq', order1)] + [
                x+y for x,y in zip('uvv', order2)]
            target.add(canonical(edges))
    covered = {canonical(row.split()) for row, _ in cases}
    assert target == covered and len(target) == len(cases)


def verify(case, W, F):
    tail, word = case
    edges = core + tuple(tail.split())
    assert len(edges) == len(word) == 14
    assert set(word) == set('+-')
    boundary = {'p':[1], 'x':[-1], 'g':[-1,-1], 'w':[W,-W], 'f':[F,-F]}
    bits = {k:list(boundary.get(k, ())) for k in 'xpquvbh12gwf'}
    for (a,b), z in zip(edges,word):
        for k in a,b:
            bits[k].append(1 if z=='+' else -1)
    assert all(len(L)==3 for L in bits.values())
    totals = {k:sum(L) for k,L in bits.items()}
    mixed = {k:set() for k,t in totals.items() if abs(t)==1}
    assert set(boundary) <= set(mixed)
    for a,b in edges:
        assert totals[a]!=totals[b] and (a in mixed or b in mixed)
        if a in mixed and b in mixed:
            mixed[a].add(b)
            mixed[b].add(a)
    assert all(len(N)<=2 for N in mixed.values())
    unseen = set(mixed)
    longest = 0
    while unseen:
        todo = {next(iter(unseen))}
        component = set()
        while todo:
            k = todo.pop()
            component.add(k)
            todo |= mixed[k]-component
        assert sum(len(mixed[k]) for k in component)==2*(len(component)-1)
        longest = max(longest,len(component))
        unseen -= component
    return longest


def path(contacts, fixed=None):
    n = len(contacts)
    for edges in (product((-1,1),repeat=n-1) if fixed is None else [fixed]):
        assert len(edges) == n-1
        sums = [sum(row)+sum(edges[max(i-1,0):i+1]) for i,row in enumerate(contacts)]
        if all(abs(x)==1 for x in sums) and all(x!=y for x,y in zip(sums,sums[1:])):
            return True
    return False


def extra():
    count = 0
    for s,a in product((-1,1),repeat=2):
        # Replacement of the new closure vertex in the local change.
        assert path([(s,s),(s,),(s,s)],(-s,-s))
        # The four-phase obstruction, saturated terminals.
        assert path([(a,a),(-s,s)])
        assert path([(-s,-s),(s,),(s,),(s,s)],(s,-s,-s))
        assert len({-s,s,s})==2
        count += 4
    for a,b,d in product((-1,1),repeat=3):
        s = -d*b
        assert path([(a,s),(a,),(s,s)])
        assert b*d*s**3 == -1
        count += 2
    for b,eps in product((-1,1),repeat=2):
        for s in set(permutations((b,eps,-eps))):
            assert path([(b,s[0]),(-b,),(s[1],s[2])])
            assert path([(b,s[0]),(s[1],s[2])])
            count += 2
    return count


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    coverage()
    lengths = [verify(case,W,F) for case,W,F in product(cases,(-1,1),(-1,1))]
    assert max(lengths)==4
    print(len(cases), "layouts covered.", len(lengths),
          "signed off-pair checks passed. Maximum mixed path order:",max(lengths))
    print(extra(), "alignment, replacement and four-phase checks passed.")
