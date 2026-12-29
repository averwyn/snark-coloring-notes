"""Check the cubic polynomial and a 20-vertex certificate. Python 3.10+."""
from itertools import product,combinations
from TwoSides import shape,matching_partition
if not __debug__:raise RuntimeError("Enable assertions")
def polynomial(x):
    q=sum(x[i]*x[j]for i,j in combinations(range(4),2))
    return ((x[4]^x[5])&(1^q^(x[6]*sum(x[:4]))))
def pattern(x):
    assert polynomial(x)
    e=x[6]
    left,right=shape(x[:4]),shape(x[4:])
    assert right in [('D',None),('E',e)]
    assert left==('E',e)or left[0]=='F'
    M=int(left==('F',e) and right==('E',e))
    typ,k=[left,right][M]
    t=(1-k)if typ=='E'else k
    orders=[(t,t),(t,t)]
    pairs=x[4*M:4*M+4]
    orders[M]=tuple(1-k if pairs[i]==pairs[i+1]else k for i in(0,2))
    D=[t+sum(s)for s in orders]
    assert D[M]in (1,2) and D[1-M]in (0,3)
    for i in range(4):
        d=sum(x[2*i:2*i+2])+orders[i//2][i%2]
        assert d in (1,2)and d!=D[i//2]
    return t,orders
def multiply(A,B):
    # Top-degree multiplication in the algebra with square-zero generators.
    out=set()
    for u in A:
        for v in B:
            if not (u&v):out.symmetric_difference_update({u|v})
    return out
def linear(C):
    return {1<<i for i in C}
def certificate():
    quadratic={sum(linear(q))for q in combinations([0,1,2,3,6],2)}
    poly=multiply(linear([4,5]),quadratic)
    for r in ([0,1,2,4],[3,5,6,7],[0,3],[2,5]):poly=multiply(poly,linear(r))
    assert poly=={255^(1<<i)for i in range(8)}
    # In particular the cubic factor has no factor equal to total parity.
    assert multiply(multiply(linear([4,5]),quadratic),linear(range(8)))
    print('All eight square-free degree-seven monomials occur.')
def example():
    contacts=[[0,1],[2,3],[4,5],[6,7],[0,2],[1,4],[3,6],[5,7],[0,3],[2,5,6]]
    G={i:set()for i in range(20)}
    E=[(8,9),(8,10),(8,11),(9,12),(9,13),(14,15),(16,17)]
    E.extend((z,10+i)for i,L in enumerate(contacts)for z in L)
    for v,j in E:
        assert v!=j and j not in G[v]
        G[v].add(j);G[j].add(v)
    ports={1,4,7,18}
    assert all(len(G[v])==3-(v in ports)for v in G)
    sizes=[]
    for v,w in E:
        d={v:0}
        todo=[v]
        for a in todo:
            for b in G[a]:
                if b not in d and {a,b}!={v,w}:todo.append(b);d[b]=d[a]+1
        assert len(todo)==20
        sizes.append(d[w]+1)
    assert min(sizes)==5 and not matching_partition(G)
    print('Order 20, girth five, bridgeless and no independent set leaving maximum degree one.')
    counts=[0,0]
    bases={}
    support=0
    for x in product(range(2),repeat=8):
        if not polynomial(x):continue
        support+=1
        t,orders=pattern(x)
        if x[2]==x[5]:continue
        if not all(sum(x[z]for L in contacts[i:i+2]for z in L)%2 for i in (4,6)):continue
        assert sum(x)%2==0
        parity=x[0]^x[3]
        counts[parity]+=1
        label={(v,w):x[v]for v,w in E if v<8}
        label[8,9]=t
        for i in range(4):label[8+i//2,10+i]=orders[i//2][i%2]
        for i in (4,6):
            a,b,c,d=[x[z]for L in contacts[i:i+2]for z in L]
            label[10+i,11+i]=1-(a if a==b else c)
        for bit in ((0,1)if parity else (1-x[0],)):
            extra={1:x[1],4:x[4],7:x[7],18:bit}
            sums={v:sum(label[min(v,w),max(v,w)]for w in G[v])+extra.get(v,0)for v in G}
            assert all(sums[v]!=sums[w]for v,w in E)
            M={v for v in G if sums[v]%3}
            assert 18 in M and not G[18]&M and not M&{1,4,7}
            assert (bit==sums[18]-1)==bool(parity)
            bases[parity]=label.copy(),extra.copy()
            while M:
                L=[M.pop()]
                for v in L:
                    for w in G[v]:
                        if w in M:M.remove(w);L.append(w)
                assert len(L)<=3
    assert support==48 and all(counts)
    print('48 accepted words verified, assignment counts for the two root parities:',*counts)
    for m in (1,2,3):chain(m,bases)
def chain(m,bases):
    n=3*m
    triples=[]
    for k in range(m):
        for first,slot in [(3*k,4),(3*k+2,7)]:
            triples.append((slot,[(first+j)%n for j in range(3)]))
    for parity in (0,1):
        base=[bases[1]]*(n-1)+[bases[parity]]
        links=[[]for i in range(n)]
        for s,(i,j,_)in triples:
            t=base[i][1][s]^base[j][1][s]^1
            links[i].append((j,t));links[j].append((i,t))
        flip={}
        for i in range(n):
            if i in flip:continue
            flip[i]=0
            queue=[i]
            for a in queue:
                for b,t in links[a]:
                    if b not in flip:
                        flip[b]=flip[a]^t;queue.append(b)
                    assert flip[b]==flip[a]^t
            assert len(queue)==3
        labels={}
        for i,(inside,free)in enumerate(base):
            for (u,v),t in inside.items():
                labels[20*i+u,20*i+v]=t^flip[i]
            if i:labels[20*i-2,20*i+1]=free[1]^flip[i]
        for j,(s,ids)in enumerate(triples):
            for i in ids:labels[20*i+s,20*n+j]=base[i][1][s]^flip[i]
        r=20*n-2
        d=[0]*(62*m)
        d[1]=base[0][1][1]^flip[0]
        d[r]=d[1]if parity else base[-1][1][18]^flip[n-1]
        G=[set()for _ in d]
        for (v,u),b in labels.items():
            assert v<u
            G[v].add(u);G[u].add(v)
            d[v]+=b;d[u]+=b
        assert all(len(v)==3-(j in (1,r))for j,v in enumerate(G))
        assert d[1]in(0,3)and d[r]in(1,2)
        assert all(d[v]!=d[u] and not G[v]&G[u]for v,u in labels)
        for v,w in labels:
            todo=[v];seen={v}
            for i in todo:
                for j in G[i]:
                    if j not in seen and {i,j}!={v,w}:
                        seen.add(j);todo.append(j)
            assert len(seen)==len(G)
        M={v for v,t in enumerate(d)if t in(1,2)}
        assert not (G[r]&M)
        assert (labels[20*(n-1),r]!=labels[20*(n-1)+3,r])==bool(parity)
        while M:
            L=[M.pop()]
            for v in L:
                for u in G[v]:
                    if u in M:M.remove(u);L.append(u)
            assert len(L)<=3
    print('Order',62*m,'both isolated types verified on the chain with shifted triples.')
def rank(rows):
    pivots={}
    for x in rows:
        while x:
            j=x.bit_length()-1
            if j not in pivots:
                pivots[j]=x
                break
            x^=pivots[j]
    return len(pivots)
def admissible(x):
    for m,t in product(range(2),repeat=2):
        for u in product(range(2),repeat=4):
            D=[t+sum(u[:2]),t+sum(u[2:])]
            if D[m]%3==0 or D[1-m]%3!=0:continue
            arms=[u[i]+x[2*i]+x[2*i+1]for i in range(4)]
            if all(d%3 and d!=D[i//2]for i,d in enumerate(arms)):
                return True
    return False
def complete():
    words=list(product(range(2),repeat=8))
    def table(f):
        return sum(int(f(x))<<i for i,x in enumerate(words))
    W=table(admissible)
    assert W.bit_count()==146
    forbidden=[x for i,x in enumerate(words)if not W>>i&1]
    dimensions=[]
    for d in (2,3):
        monomials=[J for k in range(d+1)for J in combinations(range(8),k)]
        v=rank(sum(int(all(x[j]for j in J))<<i for i,J in enumerate(monomials))
               for x in forbidden)
        dimensions.append((len(monomials),v))
    assert dimensions==[(37,37),(93,81)]
    linear_rules=[]
    for i,j in combinations(range(4),2):
        for a,b in combinations(range(4,8),2):
            linear_rules.append(table(lambda x:(sum(x)%2)&
              (x[i]^x[j]^(i//2!=j//2))&(x[a]^x[b]^(a//2!=b//2))))
    cuts=[]
    for v in product(range(2),repeat=4):
        J=[2*i+k for i,k in enumerate(v)]
        cuts.append(table(lambda x:(len({x[j]for j in J})==1)^
                                   (len({x[j^1]for j in J})==1)))
    assert all(not y&~W for y in linear_rules+cuts+[table(polynomial)])
    assert rank(linear_rules)==8 and rank(linear_rules+cuts)==12
    print('Local support 146 of 256, degree 2/3 nullities 0 and 12, spans 8 and 12.')
if __name__=='__main__':
    complete()
    certificate()
    example()
