"""Build and label explicit members of the unbounded family in Routing.md.
The direct rank certificates suffice here. No cycle-cut oracle is needed.
Run alongside TwoSides.py. Python 3.10+.
"""
from itertools import combinations
from TwoSides import teststar,solve
if not __debug__:raise RuntimeError('Enable assertions')
def choices(F,L):
    # A fixed representation for expressing a candidate via the current basis.
    def mask(row):
        r=0
        for i in row:r^=1<<i
        return r
    def reduce(row):
        x=mask(row);v=0
        while x:
            i=x.bit_length()-1
            if i not in basis:break
            y,w=basis[i]
            x^=y;v^=w
        return x,v
    def insert(row,k):
        x,v=reduce(row)
        assert x
        basis[x.bit_length()-1]=(x,k^v)
    P=[]
    for root in range(len(L)):
        basis={}
        for row in F:insert(row,0)
        for i,row in enumerate(P):insert(row,1<<i)
        todo=[root];source={root:None}
        for f in todo:
            for row in combinations(L[f],2):
                x,v=reduce(row)
                if x:
                    P.append(None)
                    while True:
                        P[f]=row
                        if f==root:break
                        f,row=source[f]
                    break
                while v:
                    bit=v&-v
                    i=bit.bit_length()-1
                    v^=bit
                    if i not in source:
                        source[i]=(f,row)
                        todo.append(i)
            else:continue
            break
        else:raise AssertionError('No augmenting path.')
    return P
def family(n):
    assert n>=7 and n%2
    q=n*n
    a=(q-5)//4;b=a+3
    m=3*q
    G={v:set()for v in range(7*q-3)}
    def edge(v,w):
        assert v!=w and w not in G[v]
        G[v].add(w);G[w].add(v)
    for p in range(n):
        for z in range(n):
            i=p*n+z
            for j,(u,v)in enumerate([(p,z),(p+1,z),(p,z+1)]):
                edge(3*i+j,m+i)
                edge(3*i+j,m+q+(u%n)*n+v%n)
    S=[3*i for i in range(4*a)]
    T=[x+1 for x in S]
    spare=iter(sorted(set(range(m))-set(S)-set(T)))
    A=5*q;B=A+6*a;r=B+2*b
    L=[sorted(G[i])for i in range(m,A)]
    F=[]
    markers=[]
    for k in range(a):
        v=A+6*k
        edge(v,v+1)
        halves=[]
        for j in range(4):
            arm=v+2+j
            edge(v+j//2,arm)
            pair=[S[4*k+j],next(spare)]
            for h in pair:edge(h,arm)
            halves+=pair
        L.extend([halves[:4],halves[4:]])
        F.append(halves)
    TT=T+[next(spare)for _ in range(12)]
    for k in range(b):
        v=B+2*k
        edge(v,v+1)
        for j in range(4):edge(v+j//2,TT[4*k+j])
        F.append(TT[4*k:4*k+4])
    edge(r,next(spare));edge(r,next(spare));F.append(sorted(G[r]))
    t=next(spare)
    assert next(spare,None)is None
    assert all(len(G[v])==3-(v in (r,t))for v in G)
    assert not G[t]&G[r]
    assert all(not G[v]&G[w] for v in G for w in G[v])
    P=choices(F,L)
    assert len(P)+len(F)==m-1
    for parity in (0,1):
        rows=[(row,1)for row in F[:-1]]+[(F[-1],parity)]
        for i,(row,l)in enumerate(zip(P,L,strict=True)):
            assert len(row)==2 and set(row)<set(l)
            rows.append((row,1^(i>=2*q and len(set(row)&set(l[2:]))%2)))
        bits=solve(rows,m)
        Y={(x,y):bits[x]for x in range(m)for y in G[x]}
        for k in range(a):
            v=A+6*k
            c,J=teststar([bits[z]for z in F[k]])
            Y[v,v+1]=c
            for j in range(4):
                Y[v+j//2,v+2+j]=J[j//2][j%2]
        for k in range(b):
            v=B+2*k
            i,j,g,h=(bits[z]for z in F[a+k])
            assert (i+j+g+h)%2
            Y[v,v+1]=1-(i if i==j else g)
        R=[bits[z]for z in F[-1]]
        assert sum(R)%2==parity
        extra={r:bits[t]if parity else 1-R[0],t:bits[t]}
        d={v:sum(Y[min(v,w),max(v,w)]for w in G[v])+extra.get(v,0) for v in G}
        assert all(d[v]!=d[w]for v in G for w in G[v])
        assert d[t] in (0,3)and d[r] in (1,2)
        assert (extra[r]==d[r]-1)==bool(parity)
        if parity:assert extra[t]==extra[r]and d[t]!=d[r]
        M={v for v in G if d[v]in(1,2)}
        assert not M&G[r]
        while M:
            C=[M.pop()]
            for v in C:
                for w in G[v]:
                    if w in M:
                        M.remove(w);C.append(w)
            assert len(C)<=3
    print(f'n={n}, order {len(G)}, defects {a} and {b}, rank {m-1}, both isolated types and closure passed.')
def petersen():
    bits=iter(''.join(format(ord(z)-63,'06b')for z in 'SP@PGXD_'))
    E=[(i,j)for j in range(10)for i in range(j)if next(bits)=='1']
    G=[set()for _ in range(10)]
    for i,j in E:G[i].add(j);G[j].add(i)
    assert [len(s)for s in G]==[2,2]+8*[3]
    for i,j in E:
        assert not G[i]&G[j]
        todo=[i]
        for v in todo:
            for w in G[v]:
                if w not in todo and {v,w}!={i,j}:todo.append(w)
        assert len(todo)==10
    for p in (0,1):
        d=[p,p]+8*[0]
        for x,(i,j)in zip('01000101000111',E,strict=True):
            d[i]+=int(x)^p;d[j]+=int(x)^p
        assert d[0]in(1,2)and d[1]==3*p
        assert all(d[i]!=d[j]for i,j in E)
        M={i for i in range(10)if d[i]%3}
        assert all(len(G[i]&M)<=1 for i in M)
    def color(edges,free):
        if not edges:return True
        i,j=min(edges,key=lambda e:(free[e[0]]&free[e[1]]).bit_count())
        for c in (1,2,4):
            if c&free[i]&free[j]:
                free[i]^=c;free[j]^=c
                if color(edges-{(i,j)},free):return True
                free[i]^=c;free[j]^=c
        return False
    assert not color(set(E)|{(0,1)},[7]*10)
    print('Petersen closure verified, both bits, internal mixed matching and non-Tait.')
if __name__=='__main__':
    petersen()
    for n in (7,9,11):family(n)
