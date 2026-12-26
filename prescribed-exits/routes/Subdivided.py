"""Explicit assignments for the subdivision theorem. Standard library only."""
from BipartiteN import S,M,U,edge,word,need
from itertools import combinations, product
from collections import Counter

P,N=3995577,4122429
Z={0,4,9,14,19,21}
need(Z=={i for i,(b,d,h) in enumerate(S) if d%3==0 or h==3})
need(all((P>>i)&(N>>i)&1 for i in Z))
def base(n,offsets):
    return sorted((i,n+(i+t)%n) for i in range(n)for t in offsets)

def neighbors(vertices,edges):
    adj={u:[]for u in vertices}
    for u,v in edges:
        need(u!=v and v not in adj[u])
        adj[u].append(v)
        adj[v].append(u)
    return adj

def certify(n,edges,girth):
    g=neighbors(range(2*n),edges)
    need(all(len(g[u])==3 for u in g))
    need(all(u<n<=v for u,v in edges))
    need((max(len(set(g[u])&set(g[v]))for u,v in combinations(range(n),2))==1)==girth)
    for k in (1,2,3):
        for cut in combinations(edges,k):
            if k==3 and set.intersection(*(set(x)for x in cut)):continue
            order=[0]
            seen={0}
            for u in order:
                for v in g[u]:
                    if v not in seen and (min(u,v),max(u,v)) not in cut:
                        order.append(v)
                        seen.add(v)
            need(len(seen)==2*n)
    return g

def orient(n,g,chosen,root):
    for j in (0,1):
        u=root[j]
        right={e[1-j]for e in chosen}
        if len(right)!=len(chosen):continue
        special={e[1-j]for e in chosen if e[j]==u}
        if right.intersection(g[u])!=special:continue
        p=set(g[u])-special
        if len(chosen)==2 and len(p)==2:
            a,b=p
            if set(g[a])&set(g[b])!={u}:continue
        return j
    raise ValueError("no admissible orientation")

def build(n,edges,chosen):
    h=set(edges)-set(chosen)
    ports={e:2*n+i for i,e in enumerate(chosen)}
    for e,r in ports.items():
        for x in e:h.add((x,r))
    return neighbors(range(2*n+len(ports)),h),ports

def select(g,ports,n,root,side,saturated):
    u,v=root[side],root[1-side]
    A=set(range(side*n,side*n+n))
    extra={p for e,p in ports.items()if u in e}
    k=len(extra)
    if saturated:A=A-{u}|extra
    mixed=set(g)-A
    unseen=mixed.copy()
    chunks=[]
    while unseen:
        q=[unseen.pop()]
        for x in q:
            for y in g[x]:
                if y in unseen:
                    unseen.remove(y)
                    q.append(y)
        need(len(q)<=3)
        chunks.append(q)
    r=ports[root]
    special=saturated and k==1
    unsolved=sorted(A-({r}if special else set()))
    ordinary=[x for x in chunks if len(x)==1]
    # Construct a satisfying bit assignment directly from the local conditions.
    for pattern in product((0,1),repeat=len(unsolved)):
        vals=dict(zip(unsolved,pattern))
        if special:
            p,q=[x for x in g[u]if x!=r]
            h=sum(vals[i]for y in (p,q)for i in g[y]if i!=u)
            if h not in (1,3) or sum(vals[i]for i in g[v]if i!=r)!=1:continue
            vals[r]=int(h==1)
        if any(sum(vals[i]for i in g[x])in (0,3)for x, in ordinary):continue
        if saturated and k==2:
            b,=[x for x in g[u]if x not in extra]
            if sum(vals[i]for h in (u,b)for i in g[h]if i in A)%2!=1:continue
        break
    else:raise ValueError("no assignment to the saturated vertices")
    bits={}
    cap={}
    for a in A:
        for t in g[a]+([None]if len(g[a])==2 else []):
            bits[a,t]=vals[a]
            cap[a,t]=0
            if t is not None:bits[t,a]=vals[a]
    for q in chunks:
        fresh=[(a,b)for a in q for b in g[a]if a<b and b in q]
        ends=[a for a in q if len(g[a])==2]
        need(len(ends)<=1)
        for val in product((0,1),repeat=len(fresh)+len(ends)):
            for (a,b),w in zip(fresh,val):bits[a,b]=bits[b,a]=w
            if ends:bits[ends[0],None]=val[-1]
            sums={a:sum(bits[a,b]for b in g[a])+bits.get((a,None),0) for a in q}
            if all(sums[a]in (1,2)for a in q) and all(sums[a]!=sums[b]for a,b in fresh):break
        else:raise ValueError("no completion on a mixed path")
        for a in q:
            for b in g[a]:cap[a,b]=0
            nb=[x for x in g[a]if x in q]
            if not nb:
                cap[a,g[a][0]]=4
            elif a in ends:
                cap[a,None]=3
                cap[a,nb[0]]=1
            else:
                for x in nb:cap[a,x]=4//len(nb)
    sums={v:sum(bits[v,w]for w in g[v])+bits.get((v,None),0)for v in g}
    state={(v,w):S.index((b,sums[v],cap[v,w]))for (v,w),b in bits.items()}
    for v in g:
        W=[state[v,w]for w in g[v]+([None]if len(g[v])==2 else [])]
        need(word(W))
        if len(g[v])==2:need(state[v,None] in Z)
        for w in g[v]:need(edge(state[v,w],state[w,v]))
    return state[r,None]

def run(n,offsets,twos):
    E=base(n,offsets)
    g=certify(n,E,twos)
    trials=[]
    if twos:
        for chosen in combinations(E,2):
            for output in chosen:trials.append((chosen,output))
    # One-, two- and three-edge stars at each left vertex, with all
    # other right vertices outside its neighborhood covered once.
    for u in range(n):
        off=[(v-n,v)for v in range(n,2*n)if v not in g[u]]
        need(all(e in E for e in off))
        for k in (1,2,3):
            for star in combinations([(u,v)for v in g[u]],k):
                trials.append((tuple(off)+star,star[0]))
    counts=Counter()
    for chosen,root in trials:
        side=orient(n,g,chosen,root)
        G,ports=build(n,E,chosen)
        out=0
        for sat in (False,True):
            j=select(G,ports,n,root,side,sat)
            b,d,h=S[j]
            need((d%3==0)==sat)
            out|=M[j]|M[S.index((1-b,3-d,h))]
        need(out==U)
        counts[sum(root[side]in e for e in chosen)]+=1
    print("Base order",2*n,"offsets",offsets,"output requests",len(trials),
          "centers by size",sorted(counts.items()))
    return len(trials)

if __name__=="__main__":
    total=sum(run(n,(0,1,3),True)for n in (7,8,9))
    total+=sum(run(n,(0,1,-1),False)for n in (6,8))
    print("All requests gave the full parent mask.",total,"requests,",2*total,"explicit assignments.")
