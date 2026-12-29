# SPDX-License-Identifier: MIT
"""Direct local state tests and graph checks for Transfer.md (Python 3.10+)."""
from itertools import product

ROWS = {
    'sat':   ('111','100 010 100 001 001 010','333'),
    'free':  ('110','111 111 111 001 100 100','222'),
    'first': ('110','111 111 111 000 000 000','122'),
    'next':  ('110','000 111 111 000 000 111','212'),
    'cut':   ('110','100 010 100 001 001 010','332'),
}
CONTACTS = (0,1,3)


def states():
    return [(b,d,h) for b in range(2) for d in range(b,b+3)
            for h in (range(5) if d in (1,2) else (0,))]


def mixed(d):
    return d in (1,2)


def words():
    for bits in product(range(2),repeat=3):
        d = sum(bits)
        for caps in product(range(5),repeat=3):
            if min(caps) == 0 and sum(caps) == 4*int(mixed(d)):
                yield tuple((b,d,h) for b,h in zip(bits,caps))


def accepts(v,w):
    b,d,h = v
    c,e,k = w
    return b == c and d != e and (not mixed(d) or not mixed(e) or h+k >= 5)


def edge(x,y):
    return tuple(sorted((x,y)))


def sums(colors, extra=None):
    totals = dict(extra or {})
    for (x,y),b in colors.items():
        for v in (x,y):
            totals[v] = totals.get(v,0)+b
    assert all(totals[x] != totals[y] for x,y in colors)
    return totals


def mixed_paths(colors, totals, k):
    adj = {v:[] for v,d in totals.items() if mixed(d)}
    for x,y in colors:
        if x in adj and y in adj:
            adj[x].append(y)
            adj[y].append(x)
    assert all(len(z) <= 2 for z in adj.values())
    seen = set()
    paths = []
    for v,z in adj.items():
        if v in seen or len(z) > 1:
            continue
        p = []
        w = v
        while w is not None:
            seen.add(w)
            p.append(w)
            w = next((u for u in adj[w] if u not in seen),None)
        assert len(p) <= k
        paths.append(p)
    assert seen == set(adj)
    return paths


def table():
    for label,(ext,lines,out) in ROWS.items():
        bits = {v:int(b) for v,b in zip(CONTACTS,ext)}
        colors = {edge(7+j,(j+k)%7):int(b)
                  for j,group in enumerate(lines.split(),1)
                  for k,b in zip((0,1,3),group)}
        assert len(colors) == 18
        d = sums(colors,bits)
        assert ''.join(str(d[v]) for v in CONTACTS) == out
        if label != 'free':
            nontrivial = [p for p in mixed_paths(colors,d,3) if len(p)>1]
            if label == 'cut':
                assert len(nontrivial) == 1
                p, = nontrivial
                assert len(p) == 3 and p[1] == 3
            else:
                assert not nontrivial
    return len(ROWS)


def freeze_exterior():
    omega = states()
    all_words = list(words())
    assert len(omega) == 22 and len(all_words) == 74
    count = 0
    used = set()
    for w in all_words:
        d = w[0][1]
        majority = int(d >= 2)
        start = next(i for i in range(3)
                     if w[i][0] == majority and w[(i+1)%3][0] == majority)
        ids = [(start+i)%3 for i in range(3)]
        flips = not majority
        for out in product(*([s for s in omega if accepts(v,s)] for v in w)):
            if not mixed(d):
                label = 'sat'
            elif not mixed(out[ids[0]][1]):
                label = 'first'
            elif not mixed(out[ids[1]][1]):
                label = 'next'
            else:
                label = 'cut'
                assert not mixed(out[ids[2]][1])
            ext,_,sums_out = ROWS[label]
            for j,i in enumerate(ids):
                b = int(ext[j]) ^ flips
                e = 3-int(sums_out[j]) if flips else int(sums_out[j])
                cap = 4 if mixed(e) and label != 'cut' else 0
                assert b == w[i][0] and accepts((b,e,cap),out[i])
            count += 1
            used.add(label)
    assert used == set(ROWS)-{'free'}
    return count


TAIL = [
    ('SS','100','010 111 100 001 100 010','302'),
    ('SS','111','100 010 100 001 001 010','333'),
    ('SM','100','111 100 010 001 001 010','320'),
    ('SM','110','000 111 000 101 000 110','311'),
    ('MM','100','111 111 111 000 000 000','112'),
    ('MM','110','111 111 111 000 000 000','122')
]


def same_side():
    lines = {tuple(sorted((i,(i+1)%7,(i+3)%7))) for i in range(7)}
    for f in ((1,0,2,3,6,5,4),tuple((2*i+1)%7 for i in range(7))):
        assert {tuple(sorted(f[i] for i in line)) for line in lines} == lines
    got = set()
    for status,ext,row,out in TAIL:
        bits = {v:int(b) for v,b in zip(CONTACTS,ext)}
        colors = {edge(7+j,(j+k)%7):int(b)
                  for j,group in enumerate(row.split(),1)
                  for k,b in zip((0,1,3),group)}
        assert len(colors) == 18
        d = sums(colors,bits)
        assert ''.join(str(d[v]) for v in CONTACTS) == out
        assert ''.join('M' if mixed(d[i]) else 'S' for i in (0,1)) == status
        for p in mixed_paths(colors,d,3):
            if 3 in p:
                assert 3 in (p[0],p[-1])
                for tag in ('P','N'):
                    majority = int(d[3]>=2)
                    cost = 1 + int((tag == 'P') == (bits[3] == majority))
                    assert cost + len(p) <= 5
        for flip in (0,1):
            for order in ((0,1),(1,0)):
                got.add(tuple((bits[i]^flip,mixed(d[i])) for i in order))
    assert len(got) == 16
    tested = 0
    for first,second in product(states(), repeat=2):
        assert tuple((b,not mixed(d)) for b,d,_ in (first,second)) in got
        tested += 1
    return tested


def graph_test(colors):
    vtx = {x for e in colors for x in e}
    adj = {x:set() for x in vtx}
    for x,y in colors:
        assert x < y
        adj[x].add(y)
        adj[y].add(x)
    assert all(len(z) == 3 for z in adj.values())
    for x,y in colors:
        assert not (adj[x] & adj[y])
        seen, stack = {x}, [x]
        while stack:
            v = stack.pop()
            for u in adj[v]:
                if u not in seen and edge(u,v) != (x,y):
                    seen.add(u)
                    stack.append(u)
        assert seen == vtx
    return len(vtx)


def proper_three(colors):
    used = {x:set() for e in colors for x in e}
    def visit(remaining):
        if not remaining:
            return True
        v,w = max(remaining,key=lambda e:len(used[e[0]] | used[e[1]]))
        for c in set(range(3))-used[v]-used[w]:
            used[v].add(c)
            used[w].add(c)
            if visit(remaining-{(v,w)}):
                return True
            used[v].remove(c)
            used[w].remove(c)
        return False
    return visit(set(colors))


def example():
    # Petersen is 0..9, q=10, h=11, z=12..14, l=15..17, c=18..20, r=21..23.
    pet = {}
    sat = {0:1,2:0,8:0,9:0}
    for i in range(5):
        for u,v in ((i,(i+1)%5),(i,5+i),(5+i,5+(i+2)%5)):
            pet[edge(u,v)] = sat.get(u,sat.get(v,1))
    assert graph_test(pet) == 10 and not proper_three(pet)
    assert len(mixed_paths(pet,sums(pet),2)) == 3
    g = dict(pet)
    q,h = 10,11
    for i in range(3):
        z,l,c,r = 12+i,15+i,18+i,21+i
        for v,w,b in ((q,c,1),(h,l,1),(z,l,0),(z,r,0),
                      (z,21+(i+1)%3,0),(l,c,0),(c,r,1)):
            g[edge(v,w)] = b
    del g[edge(h,15)],g[edge(0,1)]
    g[edge(h,1)] = g[edge(0,15)] = 1
    assert graph_test(g) == 24
    d = sums(g)
    assert len(mixed_paths(g,d,3)) == 6
    assert [d[x] for x in (18,19,20)] == [2]*3
    for i in range(3):
        del g[edge(q,18+i)]
        g[edge(24+i,18+i)] = 1
    inner = [edge(i,j) for i in (24,25,26) for j in (27,28)]
    g.update(dict.fromkeys(inner,0))
    assert graph_test(g) == 28
    sums(g)
    valid = 0
    for bits in product(range(2),repeat=6):
        g.update(zip(inner,bits))
        try:
            d = sums(g)
        except AssertionError:
            continue
        valid += 1
        assert any(mixed(d[i]) for i in (24,25,26))
        assert any(all(mixed(d[v]) for v in (15+i,18+i,21+i,24+i))
                   for i in range(3))
    assert valid > 0
    return valid


if __name__ == '__main__':
    print('Heawood rows:',table())
    print('Compatible word and exterior-state tests:',freeze_exterior())
    print('Same-side exterior pairs per mark type:',same_side())
    print('Legal exterior-preserving colorings out of 64:',example())
    print('Of these, mixed linear forests:',0)
