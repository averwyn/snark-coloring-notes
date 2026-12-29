# SPDX-License-Identifier: MIT
"""Small graph audit of R, independently using 22 states and 74 words.

Usage: python -B CheckR.py 9. Graphs are rooted at the five named vertices.
Permuting i,j and permuting u,v are allowed equivalences of underlying graphs.
Each surviving graph is tested with every ordinary-mark vector.
"""
from collections import Counter, defaultdict, deque
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from sys import argv

STATES = [(b,d,h) for b in (0,1) for d in range(b,b+3)
          for h in (range(5) if d in (1,2) else (0,))]
WORDS = [(a,b,c) for a,b,c in product(range(22),repeat=3)
         if STATES[a][1] == STATES[b][1] == STATES[c][1] ==
            STATES[a][0]+STATES[b][0]+STATES[c][0]
         and (STATES[a][1] in (0,3) or
              (STATES[a][2]+STATES[b][2]+STATES[c][2]==4 and
               min(STATES[a][2],STATES[b][2],STATES[c][2])==0))]
assert len(STATES)==22 and len(WORDS)==74
ALL=(1<<74)-1

def okmark(k,kind):
    b,d,h=STATES[k]
    if d in (0,3):
        return True
    majority = (d==1 and b==0) or (d==2 and b==1)
    return h >= (2 if majority==(kind=='P') else 1)

def compat(a,b):
    x,d,h=STATES[a]
    y,e,k=STATES[b]
    return x==y and e!=d and (d%3==0 or e%3==0 or h+k>=5)

def mask(predicate):
    return sum(1<<j for j,w in enumerate(WORDS) if predicate(w))

OUT=[[mask(lambda w: compat(s,w[k])) for s in range(22)] for k in range(3)]
IS_S=mask(lambda w: STATES[w[0]][1]%3==0)
IS_M=ALL^IS_S
FAR=[mask(lambda w: STATES[w[-1]][0]==b)&IS_M for b in range(2)]
MARKS={kind:[mask(lambda w: okmark(w[k],kind)) for k in range(3)] for kind in 'PN'}

@lru_cache(maxsize=200000)
def image(k,r,D):
    result=0
    while D:
        b=D&-D
        result|=OUT[r][WORDS[b.bit_length()-1][k]]
        D^=b
    return result

def solve(adj,domains,changed):
    queue=deque(changed)
    while queue:
        v=queue.popleft()
        if domains[v]==0:
            return False
        for k,u in enumerate(adj[v]):
            d=domains[u]&image(k,adj[u].index(v),domains[v])
            if not d:
                return False
            if d!=domains[u]:
                domains[u]=d
                queue.append(u)
    v=min((v for v,d in enumerate(domains) if d.bit_count()>1),
          key=lambda v: domains[v].bit_count(), default=None)
    if v is None:
        return True
    d=domains[v]
    while d:
        new=domains.copy()
        new[v]=d&-d
        if solve(adj,new,[v]):
            return True
        d^=new[v]
    return False

def test(adj,k,marks):
    y=k
    ds=[ALL]*len(adj)
    for v,m in marks:
        ds[v]&=MARKS[m][len(adj[v])]
    ds[y]&=FAR[0]
    for a,b in ((IS_M,IS_S),(IS_S,IS_M),(FAR[0],FAR[1]),(FAR[1],FAR[0])):
        init=ds.copy()
        init[0]&=a
        init[1]&=b
        if solve(adj,init,range(len(init))):
            return True
    return False

def reach(adj,skip=(-1,-1)):
    reached={0}
    q=[0]
    while q:
        v=q.pop()
        for u in adj[v]:
            if u not in reached and skip!=(v,u) and skip!=(u,v):
                reached.add(u)
                q.append(u)
    return reached

def graphs(n):
    # A = i,j,...  B = y,u,v,..., with uv the unique exceptional edge.
    for k in range(3,n-2):
        m=n-k
        if 2*k-2>3*m-3 or 2*m-1>3*k-2:
            continue
        moves=[p+q for p in ((0,1),(1,0)) for q in permutations(range(2,k))]
        cols={d:list(combinations(range(k),d)) for d in (1,2,3)}
        def canonical(a):
            return a[0],tuple(sorted(a[1:3])),tuple(sorted(a[3:]))
        def relabel(a,p):
            return canonical([tuple(sorted(p[i] for i in z)) for z in a])
        for y,u,v in product(cols[2],cols[1]+cols[2],cols[2]):
            if set(u)&set(v) or len(u)==2 and u>v:
                continue
            base=(y,u,v)
            orbit={p:relabel(base,p) for p in moves}
            if min(orbit.values())!=canonical(base):
                continue
            group=[p for p in moves if orbit[p]==canonical(base)]
            for tail in combinations_with_replacement(sorted(cols[2]+cols[3]),m-3):
                a=base+tail
                degrees=[sum(i in z for z in a) for i in range(k)]
                if any(not (1<=d<=2 if j<2 else 2<=d<=3) for j,d in enumerate(degrees)):
                    continue
                if min(relabel(a,p) for p in group)!=canonical(a):
                    continue
                adj=[[] for _ in range(n)]
                for j,col in enumerate(a,k):
                    for i in col:
                        adj[i].append(j)
                        adj[j].append(i)
                adj[k+1].append(k+2)
                adj[k+2].append(k+1)
                if len(reach(adj))!=n:
                    continue
                bridged=False
                for i,z in enumerate(adj):
                    for j in z:
                        if i>=j:
                            continue
                        comp=reach(adj,(i,j))
                        if len(comp)<n:
                            bridged=True
                            if 1 in comp:
                                break
                    else:
                        continue
                    break
                else:
                    yield adj,k,bridged

def run(limit):
    total=Counter()
    for n in range(6,limit+1):
        stats=Counter()
        for a,k,b in graphs(n):
            stats['graphs']+=1
            if b:
                group='bridge'
            elif all({k+1,k+2}&set(a[i]) for i in (0,1)):
                group='adjacent'
            else:
                group='other'
            sites=[v for v,t in enumerate(a) if len(t)<(2 if v in (0,1,k) else 3)]
            for letters in product('PN',repeat=len(sites)):
                config=list(zip(sites,letters))
                if not test(a,k,config):
                    raise ValueError((a,k,config))
                stats[group]+=1
        print(n,dict(stats),flush=True)
        total+=stats
    print('totals',dict(total),flush=True)

if __name__=='__main__':
    run(int(argv[1]) if len(argv)>1 else 9)
