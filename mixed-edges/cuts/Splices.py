"""Self-contained inputs and finite checks for the two families in Splices.md."""
from itertools import combinations

def need(condition):
    if not condition:raise ValueError("invalid construction")

# Each key is a variable of A, followed by its three neighbors on B.
A26={
 0:(8,12,18),1:(11,14,22),2:(17,20,24),5:(3,4,14),7:(3,6,20),
 9:(8,11,17),10:(11,12,23),13:(6,12,22),15:(6,14,23),
 16:(17,18,25),19:(4,18,24),21:(4,20,25)}
A22=dict(enumerate([(11,13,15),(10,11,19),(11,14,21),(12,15,17),
 (10,12,18),(13,14,17),(10,14,20),(13,16,18),(12,19,20),(15,16,21)]))
A20=dict(enumerate([(10,11,12),(9,13,16),(9,12,19),(9,10,15),
 (10,13,19),(11,13,14),(11,15,17),(12,17,18),(14,16,18)]))

def data(A,M):
    E={tuple(sorted((u,v))) for u in A for v in A[u]}|set(M)
    V=set().union(*E)
    G={u:set() for u in V}
    for u,v in E:G[u].add(v);G[v].add(u)
    return G,set(A)
def blocks():
    return [data(A26,[(3,8),(22,23),(24,25)]),
            data(A22,[(16,17),(18,19),(20,21)]),
            data(A20,[(14,15),(16,17),(18,19)])]

def edges(G):return {(u,v)for u in G for v in G[u]if u<v}
def kconnected(G,k):
    E=edges(G)
    for deleted in combinations(E,k-1):
        visit=[min(G)]
        seen=set(visit)
        for u in visit:
            for v in G[u]-seen:
                if (min(u,v),max(u,v)) not in deleted:
                    seen.add(v);visit.append(v)
        need(seen==set(G))

def independent(rows):
    space={0}
    for r in rows:
        if r in space:return False
        space.update([z^r for z in space])
    return True

def certify(G,A):
    need(all(u not in G[u] and len(G[u])==3 and all(u in G[v]for v in G[u])for u in G))
    # Girth at least five, by testing triangles and common-neighbor counts.
    need(all(not(G[u]&G[v]) for u,v in edges(G)))
    need(all(len(G[u]&G[v])<2 for u,v in combinations(G,2)))
    kconnected(G,3)
    need(all(not(A&G[u]) for u in A))
    B=set(G)-A
    M=sorted((u,v)for u,v in edges(G) if u in B and v in B)
    D=set().union(*M)
    need(len(D)==2*len(M))
    counts={x:len(G[x]&D)for x in A}
    rows=[sum(1<<i for i,(u,v) in enumerate(M)if {u,v}&G[x])
          for x in sorted(A) if counts[x]>=2]
    L=(set(G)-D)-{x for x in A if counts[x]>=2}
    kconnected({u:G[u]&L for u in L},2)
    return M,rows,L

def matchings(G,V):
    if not V:
        yield []
        return
    u=min(V)
    for v in G[u]&V:
        for sub in matchings(G,V-{u,v}):
            yield [(u,v)]+sub

def odd_complement(G,M):
    H={u:N.copy()for u,N in G.items()}
    for u,v in M:H[u].remove(v);H[v].remove(u)
    rest=set(G)
    while rest:
        q=[rest.pop()]
        for u in q:
            for v in H[u]&rest:
                q.append(v);rest.remove(v)
        if len(q)%2:return True
    return False

def splice(left,right,u,v):
    G,A=left
    H,B=right
    need(u not in A and v in B and G[u]<=A and H[v].isdisjoint(B))
    j=1+max(G)
    K={x:G[x]-{u}for x in G if x!=u}
    K.update({j+x:{j+y for y in H[x]-{v}}for x in H if x!=v})
    for a,b in zip(sorted(G[u]),sorted(H[v])):
        K[a].add(j+b)
        K[j+b].add(a)
    return K,A|{j+b for b in B-{v}}

def hereditary(rows):
    def split(seq,groups):
        if not seq:return True
        v=seq[0]
        for j,g in enumerate(groups):
            if independent(g+[v]) and split(seq[1:],groups[:j]+[g+[v]]+groups[j+1:]):return True
        return False
    for mask in range(8):
        L=[]
        for r in rows:
            t=r&mask
            if t.bit_count()>=2:L.extend([t]*t.bit_count())
        need(split(L,[[],[],[],[]]))

if __name__=='__main__':
    specs=[(26,None,12,(16,18,19,24,25),[]),
           (22,0,10,(19,8,12,4,18),[3,6,5]),
           (20,0,9,(16,17,7,18,8),[3,6,7])]
    parts=blocks()
    for (G,A),(n,root,exit,cyc,ref) in zip(parts,specs):
        M,rows,L=certify(G,A)
        need(len(G)==n and len(M)==3 and rows==ref)
        hereditary(rows)
        need(root is None or (root in A and G[root]<=L))
        need(exit in L-A and G[exit]<=L and root not in G[exit])
        need(root not in cyc and exit not in cyc and len(set(cyc))==5)
        need(all(y in G[x] for x,y in zip(cyc,cyc[1:]+cyc[:1])))
        print('block',n,'match',M,'rows',rows,'backbone',len(L))
    G,A=parts[0]
    ms=list(matchings(G,set(G)))
    need(len(ms)==56 and all(odd_complement(G,m)for m in ms))
    print('base non-Tait proof checked on',len(ms),'perfect matchings')
    need(independent([3,6]) and independent([5]))
    need(independent([3,6,7]))
    for G,A in (splice(parts[0],part,12,0)for part in parts[1:]):
        M,rows,L=certify(G,A)
        need(len(M)==6 and len(G) in (44,46))
        print('splice',len(G),'3-edge-connected, girth five, backbone',len(L))
