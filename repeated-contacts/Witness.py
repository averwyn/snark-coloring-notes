"""Construct and check two obstructions to the initial choice of mixed vertices."""
from itertools import product
from OneEdge import piece, nae
from base import M, W, P, N, T, S

def graph(doubled):
    # r,x,y,p,q,u,v,a,b,c. Contacts of W are w,a,b,c and of F are d,b,a,c.
    lines=piece(-1)[0]
    if doubled:
        core=lines[1:]
        lines=core+[(0,8,10)]+[tuple(i+7 for i in row) for row in core]
    n=len(lines)
    g=[set() for _ in range(11+2*n)]
    def edge(i,j):
        assert i!=j and j not in g[i]
        g[i].add(j)
        g[j].add(i)
    for i,j in [(0,1),(0,2),(1,3),(1,4),(2,7),(2,8),(3,11 if doubled else 17),(3,7),(4,8),
                (4,9),(5,17 if doubled else 10),(5,8),(6,7),(6,9),(5,6)]:
        edge(i,j)
    for k,row in enumerate(lines):
        for v in row:edge(10+v,11+n+k)
    return [sorted(z) for z in g], lines

def topology(g):
    assert all(2<=len(row)<=3 for row in g)
    def scan(drop,skip):
        color={1:0}
        order=[1]
        ok=True
        for i in order:
            for j in g[i]:
                if j==drop or (min(i,j),max(i,j))==skip:continue
                if j not in color:
                    order.append(j)
                    color[j]=color[i]^1
                if color[i]==color[j]:ok=False
        assert len(color)==len(g)-int(drop is not None)
        return ok,color
    assert not scan(0,None)[0]
    bip,c=scan(0,(5,6))
    assert bip and c[1]!=c[2] and c[2]==c[5]==c[6]
    for i,row in enumerate(g):
        for j in row:
            if i<j:
                assert set(row).isdisjoint(g[j])
                scan(None,(i,j))
                if i:scan(0,(i,j))

def forward(lines):
    # Ignore the charge at an isolated mark, only weakening the constraints.
    size=0
    for bits in product((0,1),repeat=len(lines)+1):
        if any(not nae(tuple(bits[i] for i in row))for row in lines):continue
        wbit,dbit=(bits[1],bits[7]) if len(lines)==13 else (bits[7],bits[0])
        assert dbit!=wbit
        size+=1
        for a,b,c in product((0,1),repeat=3):
            if (dbit+a+b+c)%2==0:continue
            w=wbit+a+b+c
            assert w%2==0
            if w!=2:
                assert a==b==w//4
    assert size
    return size

def witness(g,saturated,marks):
    n=len(g)
    adj=[[(j,i,g[j].index(v)) for i,j in enumerate(row)] for v,row in enumerate(g)]
    def eligible(v,w):
        return (bool(T>>w[0]&1)==(v in saturated)
                and (v not in marks or (marks[v]>>w[2])&1))
    def solve(dom):
        if not all(dom):return
        changed=True
        while changed:
            changed=False
            for v in range(n):
                for j,i,k in adj[v]:
                    good=0
                    for u in dom[j]:good|=M[u[k]]
                    new=[w for w in dom[v] if good>>w[i]&1]
                    if not new:return
                    if len(new)<len(dom[v]):
                        dom[v]=new
                        changed=True
        v=min((v for v in range(n) if len(dom[v])>1),key=lambda v:len(dom[v]),default=None)
        if v is None:return [x[0] for x in dom]
        for w in dom[v]:
            nxt=dom.copy()
            nxt[v]=[w]
            ans=solve(nxt)
            if ans:return ans
    res=solve([[w for w in W if eligible(v,w)] for v in range(n)])
    assert res and 0 in saturated
    for v,w in enumerate(res):
        assert eligible(v,w)
        b,d,h=zip(*(S[s]for s in w))
        assert all(e==sum(b) for e in d)
        assert (sum(h)==0 if d[0]%3==0 else min(h)==0 and sum(h)==4)
        for j,i,k in adj[v]:
            t,e,l=S[res[j][k]]
            assert t==b[i] and e!=d[i] and (e%3==0 or d[i]%3==0 or h[i]+l>=5)
    return [W.index(w)for w in res]

def main():
    count=0
    for doubled in False,True:
        g,lines=graph(doubled)
        topology(g)
        n=len(lines)
        z=13 if doubled else 17
        assert {i for i,v in enumerate(g) if len(v)==2}=={0,9,z}
        print("Order",len(g),"ordinary assignments in T",forward(lines))
        print("Adjacency",g)
        sat={0,7,8,9}|set(range(11+n,len(g)))
        for tag,other in product("PN","PN"):
            m={"P":P,"N":N}
            choice=sat if doubled or tag=="N" else {0,3,6,8,10,12,14,15,16,18}
            print("Types at",z,9,tag,other,"word indices",witness(g,choice,{z:m[tag],9:m[other]}))
            count+=1
    print(count,"full witnesses checked directly on all edges and marks.")
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Run without -O")
    main()
