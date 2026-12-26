"""Exhaustive, capacity-free check for the mixed-substitution obstruction."""
from itertools import product
from collections import Counter

def require(ok):
    if not ok:raise ValueError("odd-ring certificate failed")

def check(s,kind):
    n=ord(s[0])-63
    adj=[set()for _ in range(n)]
    bits=''.join(f'{ord(c)-63:06b}' for c in s[1:])
    idx=0
    for v in range(n):
        for u in range(v):
            if bits[idx]=='1':
                adj[u].add(v)
                adj[v].add(u)
            idx+=1
    require([len(m)for m in adj]==[2,2]+[3]*(n-2))
    E=sorted((i,j)for i in range(n)for j in adj[i] if i<j)
    for u,v in E:
        require(not adj[u]&adj[v])
        seen={0};queue=[0]
        for i in queue:
            for j in adj[i]-seen:
                if (min(i,j),max(i,j))!=(u,v):
                    seen.add(j);queue.append(j)
        require(len(seen)==n)
    # Proper three-edge-coloring, putting color 0 on both half-edges.
    used=[{0} if i<2 else set()for i in range(n)]
    def color(e):
        if e==len(E):return ''
        u,v=E[e]
        for c in (0,1,2):
            if c in used[u] or c in used[v]:continue
            used[u].add(c);used[v].add(c)
            t=color(e+1)
            used[u].remove(c);used[v].remove(c)
            if t!=None:return str(c)+t
    t=color(0)
    require(t is not None)
    print(kind,'Tait witness',t)
    # Every bit assignment with unequal neighboring sums. No assumptions on
    # the mixed graph. Complementation lets us prescribe the first bit.
    d={};words={};table=Counter();witness={}
    order=[]
    while len(order)<n:
        j=max(set(range(n))-set(order),key=lambda v:(len(adj[v]&set(order)),-v))
        order.append(j)
    def visit(i):
        if i<n:
            x=order[i]
            for b in product((0,1),repeat=3):
                word=dict(zip(sorted(adj[x]|({-1} if x<2 else set())),b))
                if x==0 and word[-1]:continue
                if any(sum(b)==d[y] or word[y]!=words[y][x]for y in adj[x] if y in d):continue
                d[x]=sum(b);words[x]=word
                visit(i+1)
                del d[x],words[x]
            return
        key=(words[0][-1],d[0],words[1][-1],d[1])
        table[key]+=1
        for i in [0,1]:
            require(d[i]%3==0 or d[i]==words[i][-1]+1)
        require(((d[0]%3==0)^(kind=='K' and words[0][-1]))==
                ((d[1]%3==0)^(kind=='K' and words[1][-1])))
        # Retain a short-path witness for the even core when applicable.
        mixed={x for x in d if d[x]%3}
        covered=set()
        for x in mixed:
            if x in covered:continue
            seen={x};q=[x];count=0
            for y in q:
                z=adj[y]&mixed
                if len(z)>2:return
                count+=len(z)
                for v in z-seen:
                    q.append(v);seen.add(v)
            if count!=2*len(seen)-2 or len(seen)>(2 if kind=='K' else 4):return
            covered|=seen
        witness[key]=''.join(str(words[u][v])for u,v in E)
    visit(0)
    if kind=='K':
        require(table=={(0,0,0,0):4,(0,0,1,2):4,(0,1,0,1):8,(0,1,1,3):4})
        want=[(0,0,1,2)]
    else:
        require(table=={(0,0,0,0):2,(0,0,1,3):2,(0,1,0,1):8,(0,1,1,2):8})
        want=[(0,0,0,0),(0,1,0,1)]
    print(kind, 'normalized count',sum(table.values()),sorted(table.items()))
    for key in want:print('Even ring witness',key,witness[key])
check('KSP@P?UCOQ?b','K')
check('MSP@@?QCOS@C@Q@D?','C')
print("Odd-ring obstruction and even-ring witnesses verified.")
