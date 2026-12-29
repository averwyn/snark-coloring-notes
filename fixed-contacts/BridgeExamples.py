"""Test exceptional bridged deletions without prescribing a saturation pattern."""
from base import S,W,M,T,P,N
from itertools import product
from functools import lru_cache

def graph(code,square):
    g=[set() for _ in range(3)] # 0 exit, 1--2 defect
    def add():
        g.append(set())
        return len(g)-1
    def edge(i,j):
        assert i!=j and j not in g[i]
        g[i].add(j)
        g[j].add(i)
    def path(i,j,k):
        p=[i]+[add() for _ in range(k-1)]+[j]
        for u,v in zip(p,p[1:]):edge(u,v)
        return p
    edge(1,2)
    X=path(1,2,code[0])
    Y=path(1,2,code[1])
    if len(code)==4:
        a=X[code[2]]
        b=(Y if code[3]>0 else X)[abs(code[3])]
    else:
        Z=path(Y[1],X[code[2]],code[3])
        a=Z[2]
        b=Z[4] if code[4] else Y[3]
    n=len(g)
    edge(0,a)
    h=add()
    edge(b,h)
    if square:
        c=add()
        path(h,c,2)
        path(h,c,2)
        edge(0,c)
    else:edge(0,h)
    g=[sorted(r) for r in g]
    assert all(len(r) in (2,3) for r in g)
    assert all(not set(g[i]).intersection(g[j]) for i in range(len(g)) for j in g[i])
    def scan(del0=False,cut=None):
        todo=[1]
        cls={1:0}
        ok=True
        for i in todo:
            for j in g[i]:
                if (del0 and j==0) or (min(i,j),max(i,j))==cut:continue
                if j not in cls:
                    cls[j]=1-cls[i]
                    todo.append(j)
                if cls[i]==cls[j]:ok=False
        return len(todo)==len(g)-del0, ok,cls
    assert scan(True)[:2]==(True,False)
    connected,bipartite,c=scan(True,(1,2))
    assert connected and bipartite and c[a]==c[b]==1 and c[2]==0
    assert all(scan(False,(i,j))[0] for i in range(len(g)) for j in g[i] if i<j)
    assert [(i,j) for i in range(1,len(g)) for j in g[i] if i<j and not scan(True,(i,j))[0]]==[(b,h)]
    return g,n,a,b

def mask(pred):
    return sum(1<<i for i,w in enumerate(W) if pred(w))
free=(1<<len(W))-1
goal=mask(lambda w:T>>w[-1]&1 or S[w[-1]][2]==4)
mark={k:mask(lambda w:k>>w[-1]&1) for k in (P,N)}
def indices(dom):
    while dom:
        yield (dom&-dom).bit_length()-1
        dom&=dom-1
compat={(i,j):[mask(lambda t:M[w[i]]>>t[j]&1) for w in W]
        for i,j in product(range(3),repeat=2)}
@lru_cache(maxsize=100000)
def offer(i,j,d):
    p=0
    for a in indices(d):p|=compat[i,j][a]
    return p

def solve(g,tags):
    dom=[goal]+[mark[tags[k]] if k in tags else free for k in range(1,len(g))]
    def recurse(ds,q):
        while q:
            u=q.pop()
            for i,v in enumerate(g[u]):
                j=g[v].index(u)
                d=ds[v]&offer(i,j,ds[u])
                if not d:return
                if d!=ds[v]:
                    ds[v]=d
                    q.append(v)
        x=min((i for i,d in enumerate(ds) if d.bit_count()>1),key=lambda v:ds[v].bit_count(),default=None)
        if x is None:return [d.bit_length()-1 for d in ds]
        for s in indices(ds[x]):
            nex=ds.copy()
            nex[x]=1<<s
            ans=recurse(nex,[x])
            if ans:return ans
    ans=recurse(dom,list(range(len(g))))
    assert ans
    return ans

def check(g,words,tags):
    assert len(words)==len(g)
    for i,k in enumerate(words):
        w=W[k]
        b,d,h=zip(*(S[q] for q in w))
        assert all(e==sum(b) for e in d)
        assert (not any(h)) if d[0]%3==0 else (min(h)==0 and sum(h)==4)
        if not i:
            assert d[0]%3==0 or h[2]==4
        elif len(g[i])==2 and d[0]%3:
            majority=b[2]==d[0]-1
            assert h[2]>=1+(majority==(tags[i]==P))
        for r,j in enumerate(g[i]):
            t,e,c=S[W[words[j]][g[j].index(i)]]
            assert b[r]==t and d[r]!=e
            if d[r]%3 and e%3:assert h[r]+c>=5

def main():
    total=0
    graphs=0
    certs=0
    cases=[(4,4,1,1),(4,4,1,3),(6,4,3,1),(4,6,1,3),(6,6,3,3),(10,4,3,-7),
           (4,4,1,4,0),(4,4,1,6,1),(4,4,2,7,1),(4,4,2,5,0)]
    for code,square in product(cases,(False,True)):
        g,n,a,b=graph(code,square)
        ports=[j for j,row in enumerate(g) if j and len(row)==2]
        inner=[j for j in ports if j<n or not square]
        print("Case",code,"square" if square else "singleton","terminals",a,b)
        print("Adjacency",g,"marked positions",ports)
        pool=[]
        count=0
        for labels in product((P,N),repeat=len(inner)):
            tags={j:P for j in ports}
            tags.update(zip(inner,labels))
            for words in pool:
                if all((mark[tag]>>words[j])&1 for j,tag in tags.items()):break
            else:
                words=solve(g,tags)
                print("Certificate",words)
                pool.append(words)
            check(g,words,tags)
            count+=1
        print("Inputs",count,"certificates",len(pool))
        total+=count
        graphs+=1
        certs+=len(pool)
    print("Bridged instances",graphs,"checked inputs",total,"certificates",certs)

if __name__=="__main__":
    main()
