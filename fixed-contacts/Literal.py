"""Exhaustive checks at a single ordinary triple on three shared phases."""
from itertools import product
from base import M, W, S

def region(j):
    # p,q,u,v,x,g,0,1,2  with a,p and b,u as dangling ends
    return ['px','xq','uv','p0','q1','q2']+['g'+s for s in '012']+[
        ('u' if k==j else 'v')+str(k) for k in range(3)]

def proof(edges,ends):
    vertices=sorted(set(''.join(edges)))
    adj={v:[i for i,e in enumerate(edges) if v in e] for v in vertices}
    assert all(len(adj[v])+int(v in ends)==3 for v in vertices)
    for w in product((0,1),repeat=len(edges)):
        word={v:tuple(w[i] for i in adj[v])+((ends[v],) if v in ends else ()) for v in vertices}
        d={v:sum(word[v]) for v in vertices}
        if not all(d[u]!=d[v] for u,v in edges):continue
        if any(d[v]%3==0 for v in ends if v!='x'):continue
        if d['x']%3==0:continue
        mixed={v:[t for t in vertices if (t+v in edges or v+t in edges) and d[t]%3] for v in vertices if d[v]%3}
        if max(map(len,mixed.values()))>2:continue
        cap={v:[0,0,0] for v in vertices}
        done=set()
        for v in mixed:
            if len(mixed[v])>1 or v in done:continue
            a=v
            n=0
            while True:
                done.add(a)
                n+=1
                b=next((s for s in mixed[a] if s not in done),None)
                if b is None:
                    if n>5:break
                    k=cap[a].index(0)
                    cap[a][k]=5-n
                    break
                if n>=5:break
                e=next(i for i in adj[a] if b in edges[i])
                cap[a][adj[a].index(e)]=5-n
                cap[b][adj[b].index(e)]=n
                a=b
            if n>5 or b is not None:break
        else:
            if done!=set(mixed):continue
            cert={v:tuple(S.index((x,d[v],y)) for x,y in zip(word[v],cap[v])) for v in vertices}
            assert all(t in W for t in cert.values())
            for k,(u,v) in enumerate(edges):
                assert M[cert[u][adj[u].index(k)]]>>cert[v][adj[v].index(k)]&1
            assert all(M[21*i]>>cert[v][-1]&1 for v,i in ends.items() if v!='x')
            return ''.join(map(str,w))
if __name__=='__main__':
    for j in (0,1):
        print(region(j))
        for a,b,t in product((0,1),repeat=3):
            if t==a:continue
            witness=proof(region(j),dict(p=a,u=b,x=t))
            assert witness
            print(j,a,b,t,witness)

