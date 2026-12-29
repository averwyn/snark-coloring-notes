"""Graph and full-state verification routines."""
from base import M,W,S,T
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


