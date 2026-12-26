"""Verify local data in Chain.md using the standard library and Splices.py."""
from itertools import combinations
from Splices import blocks,edges,need,certify,kconnected,matchings,odd_complement

G,A=blocks()[0]
E=edges(G)
def base():
    certify(G,A)
    for cut in combinations(E,3):
        H={u:N.copy()for u,N in G.items()}
        for u,v in cut:H[u].remove(v);H[v].remove(u)
        if all(H.values()):
            kconnected(H,1)
    F=list(matchings(G,set(G)))
    need(len(F)==56 and all(odd_complement(G,M)for M in F))
    print('Base block has 56 perfect matchings and no Tait coloring.')
    print('No nontrivial cut of size at most three.')

def chain(k):
    e=set()
    for i in range(k):
        for u,v in E:
            if i and {u,v}&{0,18}:continue
            if i+1<k and (u,v) in {(3,8),(4,5)}:continue
            e.add(((i,u),(i,v)))
        if i+1<k:
            e.update(((i,u),(i+1,v))for u,v in [(3,16),(8,19),(5,8),(4,12)])
    V=set().union(*e)
    H={u:set()for u in V}
    for u,v in e:H[u].add(v);H[v].add(u)
    return H,{x for x in V if x[1] in A}

def check(k):
    H,X=chain(k)
    V=set(H)
    need(len(H)==24*k+2 and all(len(N)==3 for N in H.values()))
    need(all(not H[u]&X for u in X))
    M={(u,v)for u,v in edges(H) if u not in X and v not in X}
    D=set().union(*M)
    need(len(D)==6*k and len(M)==3*k)
    q={x for x in X if len(H[x]&D)>=2}
    expected=set()
    for i in range(k-1):
        for x in [(i,19),(i,21),(i+1,10),(i+1,13)]:
            expected.add(x)
            touched={e for e in M if H[x].intersection(e)}
            pair=((x[0],24),(x[0],25)) if x[0]==i else ((x[0],22),(x[0],23))
            need(touched=={((i,4),(i+1,12)),pair})
            need(len(H[x]&D)==2)
    need(q==expected)
    L=V-D-q
    for i in range(k):
        C=[22,13,6,15,23]
        need(all((i,u) in H[i,v]for u,v in zip(C,C[1:]+C[:1])))
        S={x for x in L if x[0]==i}
        p={x[1]:{y[1] for y in H[x]&S}for x in S}
        if i:
            back=[16,19] if i==k-1 else [16,8]
            need(all(any(y[0]==i-1 for y in H[i,x]&L) for x in back))
            u,v=back
            need(v not in p[u])
            p[u].add(v);p[v].add(u)
        kconnected(p,2)
        if i+1<k:
            r={(u[1],v[1])for u in S for v in H[u]&L if v[0]==i+1}
            need(r=={(3,16),(8,19) if i+2==k else (5,8)})
    print('k',k,'order',len(V),'matching',len(M),'double contacts',len(q),'backbone',len(L))

if __name__=='__main__':
    base()
    # All block roles and seam types occur by k = 4.
    for k in range(1,5):check(k)
