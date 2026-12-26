"""Self-contained check of a one-sided cut with a connected bridgeless remainder."""
from itertools import product
g6='Y??W?eO?G?GB_A?_g_?C@???_OK??OO?C' + chr(96) + '??A??I?A??@A@G??O??AC_'
side='11142121411221211221214444'

def require(arg):
    if not arg:raise ValueError("failed")

def graph(code):
    n=ord(code[0])-63
    a=[set() for i in range(n)]
    for j,(u,v) in enumerate((x,y) for y in range(n) for x in range(y)):
        if (ord(code[1+j//6])-63)>>(5-j%6)&1:
            a[u].add(v)
            a[v].add(u)
    return a

def connected(a,X,edge=None):
    q=[min(X)]
    for v in q:
        for u in a[v]&X:
            if {u,v}!=edge and u not in q:q.append(u)
    return set(q)==X

def bridgeless(a,X):
    return connected(a,X) and all(connected(a,X,{u,v}) for u in X for v in a[u]&X if u<v)

def matchings(a,X):
    if not X:
        yield []
        return
    v=min(X)
    for u in a[v]&X:
        for subset in matchings(a,X-{u,v}):
            yield [(v,u)]+subset

def odd(a,M):
    r=[x.copy() for x in a]
    for u,v in M:
        r[u].remove(v);r[v].remove(u)
    X=set(range(len(r)))
    while X:
        q=[min(X)]
        for v in q:
            for x in r[v]:
                if x not in q:q.append(x)
        if len(q)%2:return True
        X-=set(q)
    return False

def words(a,E,A):
    for row in product((0,1),repeat=len(A)):
        q=dict(zip(sorted(A),row))
        c={e:q[u] for e in E for u in e if u in A}
        for u,v in E:
            if u not in A and v not in A:
                w=sum(q[i] for i in a[u]-{v})+sum(q[i] for i in a[v]-{u})
                c[u,v]=int(w==1)
        d=[sum(c[min(i,j),max(i,j)] for j in a[i]) for i in range(len(a))]
        if all(d[u]!=d[v] for u,v in E) and A=={v for v in range(len(a)) if d[v]%3==0}:
            yield ''.join(str(c[e]) for e in E)

if __name__=="__main__":
    a=graph(g6);V=set(range(len(a)))
    A={i for i in V if side[i]=='1'}
    D={i for i in V if side[i]=='4'}
    E=[(x,y)for x in sorted(V)for y in sorted(a[x]) if x<y]
    require(len(V)==26 and all(len(t)==3 for t in a) and bridgeless(a,V))
    require(bridgeless(a,V-D) and 12 in a[0] and not {0,12}&D)
    require(all(not(a[u]&a[v]) for u,v in E))
    require({(u,v)for u,v in E if (u in A)==(v in A)}=={(3,8),(22,23),(24,25)})
    require(D=={3,8,22,23,24,25} and 0 in A and 12 not in A)
    m=list(matchings(a,V))
    require(all(odd(a,M) for M in m))
    w=list(words(a,E,A))
    require(w)
    print('A',sorted(A),'perfect matchings',len(m),'P2 words on this A',len(w),'first',w[0])
