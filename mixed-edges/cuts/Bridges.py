"""Check an example covered by Bridges.md but missing the L hypothesis."""
from itertools import combinations,product
from Chain import chain,G,A
from Splices import kconnected,need,edges

def example():
    H,X=chain(2)
    H.update({(2,x):{(2,y) for y in G[x]}for x in G})
    X.update((2,x)for x in A)
    x,y=(0,19),(2,4)
    need(x in X and y not in X)
    X.remove(x)
    need(sorted(H[x])==[(0,4),(0,18),(0,24)])
    need(sorted(H[y])==[(2,5),(2,19),(2,21)])
    for u,v in zip(sorted(H[x]),sorted(H[y])):
        H[u].remove(x)
        H[v].remove(y)
        H[u].add(v)
        H[v].add(u)
    del H[x],H[y]
    return H,X

def reach(G,v,edge):
    order=[v]
    seen={v}
    for u in order:
        for w in G[u]-seen:
            if {u,w}!=set(edge):
                seen.add(w)
                order.append(w)
    return seen

def forest(F):
    H={}
    for u,v in F:
        H.setdefault(u,set())
        H.setdefault(v,set())
        if v in reach(H,u,()):return False
        H[u].add(v)
        H[v].add(u)
    return True

def check(G,A):
    need(len(G)==74)
    need(all(x not in G[x] and len(G[x])==3 and all(x in G[y]for y in G[x])for x in G))
    need(all(not(G[x]&G[y]) for x,y in edges(G)))
    need(all(len(G[x]&G[y])<2 for x,y in combinations(G,2)))
    C=[(0,i) for i in (22,13,6,15,23)]
    need(all(v in G[u]for u,v in zip(C,C[1:]+C[:1])))
    kconnected(G,3)
    need(all(not(G[x]&A)for x in A))
    B=set(G)-A
    M=sorted((x,y)for x,y in edges(G)if x in B and y in B)
    D=set().union(*M)
    need(len(M)==9 and len(D)==18)
    Q={x:G[x]-D for x in set(G)-D}
    kconnected(Q,1)
    K=[]
    other=[]
    for u,v in sorted(edges(Q)):
        if u not in A:u,v=v,u
        U=reach(Q,u,(u,v))
        if v in U:continue
        V=set(Q)-U
        def r(W):return len(W&A)-len(W-A)
        ports=[j for x in U&A for j,(a,b) in enumerate(M)for y in (a,b)if y in G[x]]
        if r(U)==1 and len(ports)==2:
            need(U=={u} and ports[0]!=ports[1])
            K.append(ports)
        else:
            other.append((u,v,sorted([r(U),r(V)])))
    need(len(K)==5)
    need(any(all(forest([e for i,e in zip(bits,K)if i==j]) for j in (0,1))
             for bits in product((0,1),repeat=len(K))))
    need(sorted(s for u,v,s in other)==[[4,8],[5,7]])
    W=set(Q)-{x for x in A if len(G[x]&D)>=2}
    L={x:Q[x]&W for x in W}
    kconnected(L,1)
    need(all(u in W and v in W and v not in reach(L,u,(u,v))for u,v,s in other))
    print('order',len(G),'girth 5, edge connectivity 3, matching size',len(M))
    print('two-forest edges',K)
    print('other bridges with shore values',other)
    print('both other bridges survive in L')

if __name__=='__main__':
    check(*example())
