"""A six-cycle that needs the enlarged marked table. Python 3.10+, no dependencies."""
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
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

def wrap(T,A):
    return ext({(i,j) for i,j,k,l in T if (k,l) in A})

def table(file):
    for line in (ROOT/file).read_text().splitlines():
        t,n,*rows = map(int,line.split())
        a = {(i,j) for i,r in enumerate(rows) for j in range(22) if r>>j&1}
        assert len(a) == n
        yield t,a

def whole_graph():
    adj = []
    marks = []
    def atom(label,r):
        base = len(adj)
        for row in frame(label,r,True):
            adj.append([base+j for j in row])
        return tuple(range(base,base+r))
    def one():
        v = len(adj)
        marks.append(v)
        adj.append([])
        return v,v
    def edge(i,j):
        assert i != j and j not in adj[i]
        adj[i].append(j)
        adj[j].append(i)
    def attach(pair,X):
        for v,u in zip(pair,X):
            edge(v,u)
    def fill(label,X):
        i,j,k,l = atom(label,4)
        attach((k,l),X)
        return i,j
    def branch(X):
        i = len(adj)
        adj.extend([[],[]])
        attach((i,i+1),X)
        attach((i,i+1),one())
        return i,i+1
    i,j = atom('MSP@@?QCOS@C@Q@D?',2)
    k,l = atom('MSP@@?QCOS@C@Q@D?',2)
    edge(j,k)
    X = fill('I@aAQGhD_',branch((i,l)))
    assert len(adj) == 41
    J = atom('MqG___IA?J?a?c?P_',2)
    Y = fill('I@aAQGhD_',fill('G?iRIo',branch(J)))
    assert len(adj) == 41+35
    i,j,a,b,c,d = atom('ESXO',6)
    attach((a,b),X)
    attach((c,d),Y)
    attach((i,j),one())
    assert len(adj) == 83 and len(marks) == 3
    for v,row in enumerate(adj):
        assert len(row) == 3 - int(v in marks)
        for u in row:
            assert v in adj[u] and u != v and not set(row)&set(adj[u])
            if v < u:
                seen,todo = {v},[v]
                while todo:
                    i = todo.pop()
                    for j in adj[i]:
                        if j not in seen and {i,j} != {v,u}:
                            seen.add(j)
                            todo.append(j)
                assert len(seen) == 83
    print('Closing singleton yields a simple bridgeless triangle-free block of order',len(adj))

def main():
    C = frame('MSP@@?QCOS@C@Q@D?',2)
    J = frame('MqG___IA?J?a?c?P_',2)
    F = frame('G?iRIo',4)
    H = frame('I@aAQGhD_',4)
    T = frame('ESXO',6)
    single = ext({(i,j) for i,j,k in W if P>>k&1})
    X = wrap(H,parallel(ext(series(C,C)),single))
    Y = wrap(H,wrap(F,parallel(ext(J),single)))
    old,new = list(table('previous.txt')),list(table('basis.txt'))
    assert (33,X) == old[251] and (33,Y) == old[298]
    Z = ext({(i,j) for i,j,a,b,c,d in T if (a,b) in X and (c,d) in Y})
    print('Marked child sizes',len(X),len(Y),'six-cycle output size',len(Z))
    old_hits = [n for n,(t,A) in enumerate(old,1) if t==33 and A<=Z]
    new_hits = [n for n,(t,A) in enumerate(new,1) if t==33 and A<=Z]
    print('Covering rows at tag 33 in the old and new tables',old_hits,new_hits)
    assert len(Z) == 400 and old_hits == [] and new_hits == [310]
    assert len(new[309][1]) == 324
    offer = set().union(*(M[k] for i,j,k in W if (i,j) in new[309][1]))
    assert len(offer) == 22
    whole_graph()
if __name__ == '__main__':
    main()
