"""Checks for Cross.md, Python 3.10+, no third-party modules."""
from itertools import combinations, product, combinations_with_replacement
from functools import lru_cache
from collections import Counter

S = (-1, 1)
CORNERS = tuple(product(S, repeat=2))
AXES = ((-1,), (1,), S)
RECTANGLES = tuple((a, b) for a, b in product(AXES, repeat=2))


def trials(family):
    # For a fixed third input, each internal assignment allows a rectangle of
    # first and second input bits. +1 denotes equal off-pair at the center bit,
    # -1 the opposite equal pair and 0 a split pair.
    out = {}
    for i, spin in product(range(2), S):
        out[i, spin] = {0 if len(pair[1-i]) == 2 else -pair[1-i][0] * spin
                        for pair in family if spin in pair[i]}
    return out


def rectangles():
    families = []
    for k in range(1, 10):
        for family in combinations(RECTANGLES, k):
            covered = set().union(*(set(product(a, b)) for a, b in family))
            missing = set(CORNERS) - covered
            if not missing:
                both_free = all((a == b == S) or (len(a) == len(b) == 1 and a != b)
                                for a, b in family)
                families.append((None, trials(family), both_free))
            elif len(missing) == 1:
                # Three allowed corners, each with equal total incidence count.
                # Besides one-point rectangles, at most two edges occur. If a
                # positive weighting exists, integer weights with corner sum
                # at most three suffice. Put one on each edge and complete
                # singleton weights, except that without a singleton at an end
                # the edge there must already carry the full corner sum.
                edge = [set(product(a, b)) for a,b in family if len(a)*len(b) == 2]
                single = {(a[0],b[0]) for a,b in family if len(a)*len(b) == 1}
                ok = False
                for target in range(1,4):
                    for weights in product(range(1, target+1), repeat=len(edge)):
                        sums = {x: sum(w for w,e in zip(weights,edge) if x in e)
                                for x in covered}
                        if all((n < target if x in single else n == target)
                               for x,n in sums.items()):
                            ok = True
                if ok:
                    forbidden = missing.pop()
                    families.append((forbidden, trials(family), False))
    totals = Counter()
    for (f, a, flags), (g, b, other) in combinations_with_replacement(families, 2):
        if any((1 in a[key] and 1 in b[key]) or
               (-1 in a[key] and 0 in b[key]) or
               (0 in a[key] and -1 in b[key]) for key in a):
            totals["path"] += 1
        elif f is None or g is None:
            assert f is g is None and flags and other
            totals["second decomposition"] += 1
        else:
            assert f[0] == -f[1] and g == (-f[0], -f[1])
            assert any(a[key] == {-1} and b[key] == {-1, 1} or
                       b[key] == {-1} and a[key] == {-1, 1} for key in a)
            totals["removal"] += 1
    print("Abstract rectangle supports:", len(families))
    print("Unordered pairs:", sum(totals.values()), dict(sorted(totals.items())))


def path(rows, edges=None):
    if edges is None:
        return any(path(rows, e) for e in product(S, repeat=len(rows)-1))
    assert len(edges) == len(rows)-1
    assert all(len(row) == 1 + (i in (0,len(edges))) for i,row in enumerate(rows))
    sums = [sum(row) + sum(edges[max(i-1,0):i+1]) for i,row in enumerate(rows)]
    return all(abs(x) == 1 for x in sums) and all(x != y for x,y in zip(sums,sums[1:]))


def local():
    count = 0
    for l in S:
        assert path([(l,l), (l,), (l,l)])
        assert path([(-l,-l), (l,), (l,-l)])
        assert path([(-l,-l), (l,-l)])
        assert path([(l,l), (l,-l)])
        assert path([(-l,-l), (l,), (l,), (l,), (-l,-l)], (l,-l,-l,l))
        count += 5
        for sigma in S:
            assert path([(-sigma*l, -sigma*l), (sigma*l,), (l,-l)])
            count += 1
        for q in product(S, repeat=4):
            a, b = q[:2], q[2:]
            if (-l,-l) in (a,b) or (l,l) not in (a,b):
                continue
            center = l if a == b else -l
            assert path([a, (center,), b])
            count += 1
    print("Signed path and switch checks:", count)


# A tight piece is a list of triples in the original orientation together with
# the ordered ports d,e,z on its variable side. Rows are indexed from zero.
def fano():
    return [(0,3,4), (0,5,6), (1,3,5), (1,4,6), (2,3,6), (2,4,5)]


def split():
    return fano()+[(7,1,2)], (7,0,7)


def invert(piece, which):
    # Replace the selected boundary contact with a split Fano configuration.
    rows, ports = piece
    k = len(rows)+1
    old = ports[which]
    extra = [tuple(k+v for v in r) for r in fano()]
    return rows + extra + [(old,k+1,k+2)], ports[:which]+(k,)+ports[which+1:]


def inner(first, second, parallel=False):
    # Use two smaller tight pieces in reverse with all three remaining
    # contact positions attached to d,e,z. The two third endpoints coincide
    # at z, testing the five-vertex switch in the repeated-contact layout.
    cols = []
    offset = 3
    for side,(rows, ports) in enumerate((first, second)):
        nbrs = [[] for _ in range(len(rows)+1)]
        for index, row in enumerate(rows, offset):
            for v in row:
                nbrs[v].append(index)
        for i, v in enumerate(ports):
            nbrs[v].append(side if parallel and i<2 else i)
        cols.extend(map(tuple,nbrs))
        offset += len(rows)
    assert len(cols) + 1 == offset
    return cols, (0,1,2)


def examples():
    pos = (fano(),(0,1,2))
    neg = split()
    rev = (neg[0],(0,7,7))
    inv = invert(pos, 1)
    return {
        "duplicate": ([(0,1,2)]*2, (0,1,2)),
        "positive": pos,
        "negative": neg,
        "negative rev": rev,
        "append": inv,
        "corridor": invert(invert(inv, 1),1),
        "parallel": inner(neg,neg,True),
        "same": inner(neg,neg),
        "opposite": inner(neg,rev),
        "distinct": inner(inv,inv),
    }


def make_piece(first, second):
    g = [[1],[0]]
    ports = []
    def edge(i,j):
        assert i != j and j not in g[i]
        g[i].append(j)
        g[j].append(i)
    for rows, boundary in (first,second):
        n = len(rows)
        assert boundary[0] != boundary[1]
        assert all(len(set(row)) == 3 for row in rows)
        seen = {0}
        for _ in range(n):
            for row in rows:
                if seen.intersection(row):
                    seen.update(row)
        assert seen == set(range(n+1))
        k = len(g)
        g.extend([[] for _ in range(2*n+1)])
        for j, row in enumerate(rows):
            for v in row:
                edge(k+v,k+n+1+j)
        for i,v in enumerate(boundary[:2]):
            edge(i,k+v)
        ports.append(k+boundary[2])
    assert all(len(row) + (i in ports) == 3 for i,row in enumerate(g))
    assert all(not set(g[i]).intersection(g[j]) for i,row in enumerate(g) for j in row)
    return g, ports


def words():
    for bs in product((0,1), repeat=3):
        d = sum(bs)
        if d in (0,3):
            yield ((bs[0],d,0),)*3
        else:
            for capacities in product(range(5),repeat=3):
                if min(capacities) == 0 and sum(capacities) == 4:
                    yield tuple((b,d,h) for b,h in zip(bs,capacities))


def compatible(a,b):
    return a[0] == b[0] and a[1] != b[1] and (
        a[1] in (0,3) or b[1] in (0,3) or a[2]+b[2] >= 5)


WORDS = list(words())
FULL = (1 << len(WORDS))-1


@lru_cache(None)
def neighbors(i,j,w):
    return sum(1 << k for k,v in enumerate(WORDS) if compatible(WORDS[w][i],v[j]))


@lru_cache(80000)
def arc(i,j,mask):
    out = 0
    while mask:
        bit = mask & -mask
        mask ^= bit
        out |= neighbors(i,j,bit.bit_length()-1)
        if out == FULL:
            break
    return out


def solve(g,ports,inputs):
    # Search using only the local 74 words and the edge relation.
    n = len(g)
    adj = [[(u,i,g[u].index(v)) for i,u in enumerate(row)] for v,row in enumerate(g)]
    domains = [FULL]*n
    for v,b in zip(ports,inputs):
        domains[v] = sum(1 << k for k,w in enumerate(WORDS)
                         if w[2][0] == b and w[2][1] in (1,2))

    def visit(state, queue):
        while queue:
            v = queue.pop()
            for u,i,j in adj[v]:
                new = state[u] & arc(i,j,state[v])
                if not new:
                    return None
                if new != state[u]:
                    state[u] = new
                    queue.add(u)
        left = [i for i,mask in enumerate(state) if mask.bit_count()>1]
        if not left:
            choices = [WORDS[m.bit_length()-1] for m in state]
            assert all(compatible(choices[v][i],choices[u][j])
                       for v in range(n) for u,i,j in adj[v])
            assert all(choices[v][2][0] == b and choices[v][2][1] in (1,2)
                       for v,b in zip(ports, inputs))
            return choices
        v = min(left,key=lambda i:state[i].bit_count())
        mask = state[v]
        while mask:
            bit = mask & -mask
            mask ^= bit
            new = state.copy()
            new[v] = bit
            result = visit(new,{v})
            if result is not None:
                return result
        return None
    return visit(domains,set(ports))


def audit():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert len(WORDS) == 74
    rectangles()
    local()
    pieces = examples()
    orders = []
    tests = 0
    for (name1,first),(name2,second) in combinations_with_replacement(pieces.items(),2):
        g,ports = make_piece(first, second)
        orders.append(len(g))
        for inputs in product((0,1),repeat=2):
            assert solve(g,ports,inputs), (name1,name2,inputs)
            tests += 1
    print("Explicit crossed regions:", len(orders), "orders", min(orders), "to", max(orders))
    print("Verified mixed boundary assignments:", tests)


if __name__ == "__main__":
    audit()
