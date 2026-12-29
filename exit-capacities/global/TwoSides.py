"""Self-contained checks for TwoSides.md. Python 3.10 or later, no packages."""
from itertools import product,combinations
if not __debug__:raise RuntimeError("Enable assertions.")
def shape(q):
    a,b,c,d=q
    repeated=([a]if a==b else [])+([c] if c==d else [])
    if not repeated:return 'D',None
    if len(repeated)==1:return 'E',repeated[0]
    if repeated[0]==repeated[1]:return 'F',repeated[0]
    return 'bad',None
def teststar(w):
    P=[w[:4],w[4:]]
    types=[shape(q)for q in P]
    if sum(w)%2==0 or any(t=='bad'for t,e in types):return None
    E=next(j for j in (0,1) if types[j][0]=='E')
    e=types[E][1]
    S=E if types[1-E]==('F',1-e)else 1-E
    M=1-S
    t=1-e
    assert types[S]==('D',None)or types[S][1]==1-t
    if M==E:
        q=P[M]
        b,c=(1-e,e)if q[0]==q[1]else(e,1-e)
    else:
        assert types[M]==('F',t)
        b=c=1-t
    J=[None,None]
    J[S]=(t,t)
    J[M]=(b,c)
    sums=[sum(row)+t for row in J]
    assert sums[S] in(0,3)and sums[M]in(1,2)
    for i in (0,1):
        for j in (0,1):
            d=J[i][j]+sum(P[i][2*j:2*j+2])
            assert d in (1,2)and d!=sums[i]
    return t,J
def local():
    tests=0
    for w in product(range(2),repeat=8):
        good=sum(w)%2==1 and all(q not in [(0,0,1,1),(1,1,0,0)]for q in (w[:4],w[4:]))
        assert good==(teststar(w)is not None)
        tests+=int(good)
    print('Four arms:',tests,'admissible tests among 256 words.')
def matching_partition(G):
    # Label 1 = independent side, label 0 = induced degree at most one.
    # At each vertex at least one of it and any two neighbors must be 1.
    C=[(-v-1,-w-1)for v in G for w in G[v]if v<w]
    C += [(v+1,x+1,y+1)for v in G for x,y in combinations(G[v],2)]
    def branch(F):
        if not F:return True
        a=min(F,key=len)
        if not a:return False
        for x in ((a[0],)if len(a)==1 else (a[0],-a[0])):
            if branch([tuple(v for v in row if v!=-x)for row in F if x not in row]):return True
        return False
    return branch(C)
def solve(rows,n):
    pivot={}
    for indices,b in rows:
        x=0
        for i in indices:x^=1<<i
        while x:
            j=x.bit_length()-1
            if j not in pivot:
                pivot[j]=(x,b);break
            m,y=pivot[j]
            x^=m;b^=y
        else:raise AssertionError('dependent rows')
    answer=0
    for j in range(n):
        if j in pivot:
            x,b=pivot[j]
            answer|=(((answer&x).bit_count()^b)&1)<<j
    bits=[(answer>>i)&1 for i in range(n)]
    assert all(sum(bits[i]for i in indices)%2==b for indices,b in rows)
    return bits
def example():
    # Subdivide all 21 edges of a cubic graph on labels 21..34.
    graph=[(0,8),(0,12),(0,13),(1,3),(1,5),(1,10),(2,3),(2,10),(2,13),(3,4),(4,6),
           (4,11),(5,7),(5,8),(6,7),(6,11),(7,9),(8,11),(9,10),(9,12),(12,13)]
    h=[11,6,10,0,13,14,18,15,8,5,1,9,3,16,17,7,19,2,20,12,4]
    E=[(i,j+21)for i,g in enumerate(graph)for j in g]
    E.extend([(35,36),(35,37),(35,38),(36,39),(36,40),(41,42),(43,44)])
    E.extend((h[i],37+i//2)for i in range(20))
    G={i:set()for i in range(47)}
    for v,w in E:
        assert v!=w and w not in G[v]
        G[v].add(w);G[w].add(v)
    ports={4,45,46}
    assert all(len(G[v])==3-(v in ports)for v in G)
    dist=[]
    for v,w in E:
        todo=[v];d={v:0}
        for z in todo:
            for y in G[z]:
                if {y,z}!={v,w}and y not in d:
                    todo.append(y);d[y]=d[z]+1
        assert len(todo)==len(G)
        dist.append(d[w]+1)
    assert min(dist)==6 and not matching_partition(G)
    print('Order 47, girth six, bridgeless, no independent set leaving maximum degree one.')
    F=[h[:8],h[8:12],h[12:16],h[16:18]]
    pairs=[[0,2],[5,4],[8,7],[3,9],[9,11],[13,4],[10,15],[12,14],
           [17,13],[16,18],[18,7],[15,11],[1,20],[2,20],[6,0],[13,14]]
    lists=[sorted(G[i])for i in range(21,35)]+[h[:4],h[4:8]]
    assert all(set(p)<=set(L)for p,L in zip(pairs,lists,strict=True))
    checks=0
    for parity in (0,1):
        rows=list(zip(F,[1,1,1,parity]))
        for i,(p,L) in enumerate(zip(pairs,lists,strict=True)):
            rows.append((p,1^(i>=14 and len(set(p)&set(L[2:]))%2)))
        for flip in (0,1):
            U=[x^flip for x in solve(rows,21)]
            def bits(indices):return tuple(U[i]for i in indices)
            label={(i,j):U[i]for i in range(21)for j in G[i]}
            t,J=teststar(bits(h[:8]))
            label[35,36]=t
            for i in range(4):label[35+i//2,37+i]=J[i//2][i%2]
            for v in (41,43):
                z=bits(sorted(G[v]-{v+1})+sorted(G[v+1]-{v}))
                label[v,v+1]=1-(z[0]if z[0]==z[1]else z[2])
            assert len(label)==len(E)
            for c in (0,1):
                free={4:U[4]}
                for v in (45,46):
                    x,y=bits(sorted(G[v]))
                    free[v]=c if x!=y else 1-x
                D=[sum(label[min(i,j),max(i,j)]for j in G[i])+free.get(i,0)for i in G]
                assert all(D[i]!=D[j]for i,j in E)
                R={v for v in G if D[v]%3}
                assert {45,46}<=R and not(R&(G[45]|G[46]))
                assert (free[45]==D[45]-1)==bool(parity)
                while R:
                    part=[R.pop()]
                    for v in part:
                        for u in G[v]:
                            if u in R:part.append(u);R.remove(u)
                    assert len(part)<=3
                # At both mixed ports give four to the free incidence.
                # This admits either input there, and both types at the exit.
                checks+=1
    print('Exit 45, 20 independent rows,',checks,'word constructions including complements and both types.')
if __name__=='__main__':
    local()
    example()
