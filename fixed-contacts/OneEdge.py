"""Exact, standalone checks for OneEdge.md. Run with Python 3.10+."""
from itertools import product
from functools import lru_cache
from collections import Counter

BITS = (0, 1)
TRI = list(product(BITS, repeat=3))


def nae(xs):
    return len(set(xs)) == 2


@lru_cache(None)
def words(bits):
    d = sum(bits)
    if d in (0, 3):
        return ((0, 0, 0),)
    return tuple(c for c in product(range(5), repeat=3) if sum(c) == 4 and min(c) == 0)


def charge(tag, b, d):
    assert tag in "PN"
    return 1 + int((b == d-1) == (tag == "P"))


def path(contacts, tags):
    """Enumerate the common internal bits and permissible words of the path."""
    n = len(contacts)
    for edge_bits in product(BITS, repeat=n-1):
        triples = [(edge_bits[i-1:i] if i else ()) + edge_bits[i:i+1] + x
                   for i,x in enumerate(contacts)]
        sums = list(map(sum, triples))
        if not all(d in (1, 2) for d in sums):
            continue
        if any(d == e for d,e in zip(sums, sums[1:])):
            continue
        states = set([5])
        for i,(bits,tag) in enumerate(zip(triples,tags)):
            assert len(bits) == 3
            s = max(states, default=-1)
            states = set()
            for c in words(bits):
                if tag and c[-1] < charge(tag,bits[-1],sums[i]):
                    continue
                if i and c[0] + s < 5:
                    continue
                states.add(c[int(i>0)] if i < n-1 else 0)
            if not states:
                break
        if states:
            return True
    return False


def local_checks():
    assert sum(len(words(b)) for b in TRI) == 74
    for a,b in product(BITS, repeat=2):
        assert any(sum((a,b,c)) in (1,2) and (0,0,4) in words((a,b,c)) for c in BITS)
        for p,q in product("PN",repeat=2):
            assert any(path(((a,i),(b,j)),(p,q)) for i,j in product(BITS,repeat=2)) == (
                a != b or p != "P" or q != "P")
    for a,b,c in TRI:
        for p in "PN":
            assert any(path(((a,i),(b,c)),(p,None)) for i in BITS)
    for a,b,c,d in product(BITS,repeat=4):
        s = a+b+c+d
        assert path(((a,b),(c,d)),(None,None)) == (s % 2 == 1)
        for t in BITS:
            triples = ((a,b),(t,),(c,d))
            req = s != 2 and t == (int(s>2) ^ (s%2))
            assert path(triples,(None,None,None)) == req
            for p in "PN":
                assert path(triples,(p,None,None)) == req
                assert path(triples,(None,None,p)) == req
    print("All 74 words and local edge and three-vertex path cases passed.")


def piece(sign):
    """A split Fano incidence graph and a two-copy variant."""
    lines = [(i, (i+1)%7, (i+3)%7) for i in range(7)]
    split = [(7, 1, 3)] + lines[1:]
    if sign == -1:
        return split, (7, 0, 7)
    # Substitute variable 0 of the first graph for the degree-one
    # variable in a new split Fano graph. Its other exposed contact is 8.
    return split + [(0,9,11)] + [tuple(8+i for i in row) for row in lines[1:]], (7,8,7)


@lru_cache(None)
def forward(sign):
    edges, target = piece(sign)
    n = len(edges)
    out = []
    for bits in product(BITS, repeat=n+1):
        if all(bits[i]+bits[j]+bits[k] in (1,2) for i,j,k in edges):
            out.append(bits)
    assert len(out)
    assert {(1 if b[target[0]] == b[target[1]] else -1) for b in out} == {sign}
    return out


@lru_cache(None)
def reverse(sign,swap,L):
    edges, target = piece(sign)
    i,j,k = target
    if swap:
        i,j = j,i
    n = len(edges)
    checks = [tuple(t for t,row in enumerate(edges) if v in row) for v in range(n+1)]
    out = []
    products = Counter()
    for bits in product(BITS, repeat=n+1):
        # First n bits are on the old triple vertices. The last bit
        # is the third spare position of the piece.
        lists = [tuple(bits[t] for t in row) for row in checks]
        lists[i] += (L,)
        lists[k] += (bits[-1],)
        if any(not nae(xs) for v,xs in enumerate(lists) if v!=j):
            continue
        pair = lists[j]
        assert len(pair) == 2
        out.append((bits, pair))
        for x in BITS:
            if nae(pair+(x,)):
                products[1 if x == L else -1] += 1
    assert out and 3*(products[1]-products[-1]) == -sign*sum(products.values())
    return out


def build(kind,sign,swap):
    A,B = 0,1
    g = [set(),set()]
    sat = []
    vars_ = []
    marks = []
    def node():
        g.append(set())
        return len(g)-1
    def add(i,j):
        assert i != j and i not in g[j]
        g[i].add(j)
        g[j].add(i)
    add(A,B)
    for side in (BITS if kind != "marked" else (0,)):
        rows,target = piece(sign)
        i,j,k = target
        if swap and side:
            i,j = j,i
        u = [node() for _ in range(len(rows)+1)]
        t = [node() for _ in rows]
        for z,row in zip(t,rows):
            for x in row:
                add(z,u[x])
        sat.append(t)
        vars_.append(u)
        if kind == "marked":
            assert sign == 1
            add(A,u[i])
            add(B,u[j])
        elif kind in ("cross","outer"):
            add(A,u[i])
            add(B,u[j])
        else:
            add(side,u[i])
            add(side,u[j])
        marks.append(u[k])
    if kind == "same":
        h,k,r,s = (node() for _ in range(4))
        add(h,marks[0])
        add(k,marks[1])
        for i in (h,k):
            for j in (r,s):
                add(i,j)
        marks = [r,s]
    if kind == "outer":
        h,k,r,l,x,m = (node() for _ in range(6))
        add(h,marks[0])
        add(k,marks[1])
        cycle=[h,l,r,x,k,m]
        for i,j in zip(cycle,cycle[1:]+cycle[:1]):
            add(i,j)
        marks=[r,l,x,m]
    return g,sat,vars_,marks


def check_graph(g,r,nonbipartite=True):
    def scan(skip=None,removed=None):
        root = int(removed == 0)
        color = {root: 0}
        order = [root]
        bip = True
        for i in order:
            for j in g[i]:
                if j==removed or (min(i,j),max(i,j))==skip:
                    continue
                if j not in color:
                    color[j] = 1-color[i]
                    order.append(j)
                if color[j]==color[i]:
                    bip=False
        assert len(order)==len(g)-int(removed is not None)
        return bip
    assert scan(skip=(0,1))
    assert scan(removed=r) != nonbipartite
    assert all(len(row) in (2,3) for row in g)
    assert sum(len(row)==2 for row in g)>=2
    for i,row in enumerate(g):
        for j in row:
            if i<j:
                assert not row & g[j]
                scan(skip=(i,j))


def complete(g, sat, ports):
    """Check final witnesses using only vertex words and edge compatibility."""
    assert all(not g[i].intersection(sat) for i in sat)
    r,tags = ports
    assert {r,*tags} == {i for i,row in enumerate(g) if len(row)==2}
    assert r in sat or g[r].issubset(sat)
    mixed = set(range(len(g))) - set(sat)
    internal = [(i,j) for i in mixed for j in g[i] if j in mixed and i<j]
    assert len(internal)<=2
    inputs = [i for i in (r,*tags) if i in mixed]
    for vals in product(BITS,repeat=len(internal)+len(inputs)):
        labels = {(i,j):b for (i,j),b in zip(internal,vals)}
        free = dict(zip(inputs,vals[len(internal):]))
        active = {}
        sums = {}
        for i in mixed:
            neighbors = sorted(g[i])
            bits = tuple(sat[j] if j in sat else labels[min(i,j),max(i,j)] for j in neighbors)
            if i in free:
                bits += (free[i],)
            d = sums[i] = sum(bits)
            if d not in (1,2):
                break
            choices = words(bits)
            if i == r:
                choices = [x for x in choices if x[2]==4]
            if i in tags:
                choices = [x for x in choices if x[2]>=charge(tags[i],free[i],d)]
            if not choices:
                break
            if not g[i].issubset(sat):
                active[i] = [dict(zip(neighbors,x)) for x in choices]
        else:
            if any(sums[i]==sums[j] for i,j in internal):
                continue
            for row in product(*active.values()):
                c = dict(zip(active,row))
                if all(c[i][j]+c[j][i]>=5 for i,j in internal):
                    return True
    return False


def examples():
    count=0
    for sign in (-1,1):
        f=forward(sign)
        for swap in BITS:
            g, inner, old, (r,other) = build("cross",sign,swap)
            check_graph(g,r)
            for tag,L in product("PN",BITS):
                left=reverse(sign,0,L)
                right=reverse(sign,swap,L)
                for (lb,z),(rb,w) in product(left,right):
                    if not path((z,(L,),w), (None,None,tag if swap else None)):
                        continue
                    sat = {0:L, **dict(zip(inner[0],lb)), **dict(zip(inner[1],rb))}
                    if complete(g,sat,(r,{other:tag})):
                        count+=1
                        break
                else:
                    raise AssertionError((sign,swap,L,tag))
        g,inner,old,(r,other) = build("same",sign,0)
        check_graph(g,r)
        rows,target = piece(sign)
        # At a, use the reversed assignment. At b, keep the old variables.
        for tag in "PN":
            for bits in product(BITS,repeat=len(rows)+1):
                if bits[0] == f[0][target[0]] == f[0][target[1]]:
                    continue
                sat={0:bits[0], **dict(zip(inner[0],bits[1:])), **dict(zip(old[1],f[0]))}
                sat[other]=1-f[0][target[-1]]
                z=old[0][target[-1]]
                p,q=(sat[v] for v in g[z] if v in sat)
                sat[r] = 1 ^ sat[other] ^ p ^ q
                if complete(g,sat,(r,{other:tag})):
                    count+=1
                    break
            else:
                raise AssertionError((sign,"same",tag))
        print("Forward contact product",sign,"cross order",len(g)-4,
              "same-end order",len(g),"ordinary assignments",len(f))
        g,inner,old,(r,*others) = build("outer",sign,1)
        check_graph(g,r)
        h,k = len(g)-6,len(g)-5
        for L in BITS:
            for (lb,z),(rb,w) in product(reverse(sign,0,L),reverse(sign,1,L)):
                if not path((z,(L,),w), (None,None,None)):
                    continue
                sat = {0:L, h:lb[-1], k:rb[-1], r:0,
                       **dict(zip(inner[0],lb)), **dict(zip(inner[1],rb))}
                for marks in product("PN",repeat=len(others)):
                    assert complete(g,sat,(r,dict(zip(others,marks))))
                    count+=1
                break
            else:
                raise AssertionError((sign,L,"outer"))
        print("Exterior case with the exit in A, order",len(g))
    assert count==52
    g,inner,old,(r,) = build("marked",1,0)
    check_graph(g,r,nonbipartite=False)
    for inputs in product("PN",repeat=2):
        for bits in product(BITS,repeat=len(inner[0])+1):
            sat={0:bits[0], **dict(zip(inner[0],bits[1:]))}
            if complete(g,sat,(r,dict(enumerate(inputs)))):
                count+=1
                break
        else:
            raise AssertionError(("two marks",inputs))
    print("Marked pair, bipartite exit deletion, order",len(g))
    assert count==56
    print("Full-graph witness checks passed:",count)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    local_checks()
    examples()
