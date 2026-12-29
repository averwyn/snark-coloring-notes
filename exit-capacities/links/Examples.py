"""Single-port obstructions and a two-input example. Python 3.10+.
The path tuple routine is adapted from Example.py of the PN package.
"""
from itertools import product
P = 3995577
S = [(b, d, h) for b in range(2) for d in range(b, b+3)
     for h in range(5 if d % 3 else 1)]
M = [{j for j, (a, e, k) in enumerate(S) if b == a and d != e
      and (not (d * e % 3) or h + k >= 5)} for b, d, h in S]
W = [(i, j, k) for i, (a, d, x) in enumerate(S)
     for j, (b, e, y) in enumerate(S) for k, (c, f, z) in enumerate(S)
     if d == e == f == a+b+c and (not d % 3 or (x+y+z == 4 and min(x,y,z) == 0))]
assert len(S) == 22 and len(W) == 74

def frame(label, r, graph=False):
    n = ord(label[0])-63
    adj = [[] for _ in range(n)]
    bits = iter(''.join(format(ord(c)-63, '06b') for c in label[1:]))
    for i in range(n):
        for j in range(i):
            if next(bits) == '1':
                adj[i].append(j)
                adj[j].append(i)
    assert not any(set(adj[i]) & set(adj[j]) for i in range(n) for j in adj[i])
    assert [len(a) for a in adj] == [2]*r + [3]*(n-r)
    def connected(deleted=None):
        seen, todo = {0}, [0]
        while todo:
            v = todo.pop()
            extra = []
            if deleted is not None and v < r:
                extra = [0,1,2] if r == 3 else [v ^ 1]
            for u in [w for w in adj[v] if {v,w} != deleted] + extra:
                if u not in seen:
                    todo.append(u)
                    seen.add(u)
        return len(seen) == n
    assert connected() and all(connected({v,u}) for v in range(n) for u in adj[v] if v < u)
    if graph:
        return adj
    words = [None]*n
    degree = [None]*n
    out = set()
    def record():
        mixed = {v for v in range(n) if degree[v] in (1,2)}
        nbr = {v:set(adj[v])&mixed for v in mixed}
        if any(len(a) > 2 for a in nbr.values()):
            return
        base = [S.index((words[i][2],degree[i],0)) for i in range(r)]
        choices = []
        while mixed:
            first = next(iter(mixed))
            comp, todo = {first}, [first]
            while todo:
                u = todo.pop()
                todo.extend(nbr[u]-comp)
                comp |= nbr[u]
            p = len(comp)
            if p > 5 or sum(len(nbr[v]) for v in comp) != 2*(p-1):
                return
            mixed -= comp
            ends = [v for v in comp if len(nbr[v]) < 2 and v < r]
            if len(ends) == 1:
                base[ends[0]] += 5-p
            if len(ends) == 2:
                i, j = ends
                choices.append([(i,j,h,5-p-h) for h in range(6-p)])
        for allocations in product(*choices):
            t = base[:]
            for i,j,h,k in allocations:
                t[i] += h
                t[j] += k
            out.add(tuple(t))
    def visit(left):
        if not left:
            record()
            return
        v = max(left, key=lambda i:sum(j not in left for j in adj[i]))
        links = [(i,j,adj[j].index(v)) for i,j in enumerate(adj[v]) if j not in left]
        for word in product((0,1), repeat=3):
            d = sum(word)
            if all(word[i] == words[j][t] and d != degree[j] for i,j,t in links):
                words[v], degree[v] = word,d
                visit(left-{v})
    visit(set(range(n)))
    return out

def ext(I):
    return {(a,b) for i,j in I for a in M[i] for b in M[j]}

def series(I,J):
    return {(i,j) for i,a in I for b,j in J if b in M[a]}

def parallel(A,B):
    return ext({(i,j) for a,b,i in W for p,q,j in W if (a,p) in A and (b,q) in B})

N,Y,U=4122429,4126653,(1<<22)-1
G7=[(0,3),(0,4),(1,3),(1,4),(2,3),(2,4),(0,6),(1,5),(2,5),(5,6)]
G11=[(0,3),(0,4),(1,3),(1,5),(2,4),(2,6),(3,7),(4,8),(5,6),(5,8),(6,7),(7,8),(0,10),(1,9),(2,9),(9,10)]
def check_graph(a,ports):
    n=len(a)
    assert all(len(g)==len(set(g))==3-(i in ports)for i,g in enumerate(a))
    for i,g in enumerate(a):
        for j in g:
            assert i!=j and i in a[j] and not set(g)&set(a[j])
            V=[0]
            for u in V:
                for v in a[u]:
                    if v not in V and {u,v}!={i,j}:V.append(v)
            assert len(V)==n
def exact(G,n):
    r=n-1
    a=[[]for _ in range(n)]
    for i,j in G:a[i].append(j);a[j].append(i)
    check_graph(a,{r})
    result=set()
    for bits in product((0,1),repeat=len(G)):
        d=[0]*n
        for (i,j),b in zip(G,bits):
            d[i]+=b;d[j]+=b
        if any(d[i]==d[j]for i,j in G):continue
        mixed={v for v in range(n)if d[v]in(1,2)}
        witnesses=set()
        if r not in mixed:witnesses.add(0)
        while mixed:
            L=[min(mixed)]
            for i in L:
                for j in a[i]:
                    if j in mixed and j not in L:L.append(j)
            deg={i:len(set(a[i])&set(L))for i in L}
            if max(deg.values())>2 or sum(deg.values())!=2*(len(L)-1)or len(L)>5:break
            if r in deg:
                h=5-len(L)if deg[r]<=1 else 0
                witnesses.update(S.index((0,d[r],k))for k in range(h+1))
            mixed.difference_update(L)
        else:result.update(witnesses)
    return result|{S.index((1,3-S[i][1],S[i][2]))for i in result}
def offer(z):
    return sum(1<<i for i in set().union(*(M[x]for x in z)))
def main():
    assert __debug__
    for g,n,v in ((G7,7,3991353),(G11,11,2156289)):
        z=exact(g,n)
        print('Order',n,'internal',sorted(z),'exterior',offer(z))
        assert offer(z)==v and not z&{0,21}
    # Sharpness for two singleton inputs and one nontrivial junction.
    L='LCO___IAOK_kw?'
    h=frame('HC'+chr(96)+'QPck',3,True)
    a=frame(L,3,True)
    check_graph(a,{0,1,2})
    assert len(a)==13
    for i in range(3):assert set(a[i])=={i+3,12}
    for i in range(9):assert {v-3 for v in a[i+3]if v>=3}==set(h[i])
    rows=frame(L,3)
    for p,q in product((P,N),repeat=2):
        z={i for i,j,k in rows if p>>j&q>>k&1}
        print('Order 13, inputs',p,q,'exterior',offer(z))
        assert offer(z)==(Y if p==q==P else U)
    # Two series branches between the two neighbors of the exit.
    C0='MSP@@?QCOS@C@Q@D?'
    O0='OqG___GA?H?a?g?a?IOAI'
    for name in (C0,O0):check_graph(frame(name,2,True),{0,1})
    C,O=frame(C0,2),frame(O0,2)
    CC=series(C,C)
    assert ext(series(CC,C))==ext(C)
    E=parallel(ext(CC),ext(O))
    z={k for i,j,k in W if (i,j)in E}
    print('Order 47+28j, internal',sorted(z),'exterior',offer(z))
    assert z==exact(G11,11) and offer(z)==2156289
    print('All direct examples passed.')
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    main()
