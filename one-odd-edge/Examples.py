"""Four nonbipartite deletions with cyclic cuts of size at least six."""
from itertools import product
from base import M,S,P,N,W

edges=[(i,7+j) for i in range(7) for j in range(7) if (i-j)%7 in (0,1,3)]
f=(0,7)

def cyclic(shore):
    remaining=set(shore)
    while remaining:
        v=remaining.pop()
        seen=[v]
        deg=0
        for i in seen:
            for a,b in edges:
                if i not in (a,b):continue
                j=a+b-i
                if j not in shore:continue
                deg+=1
                if j in remaining:
                    remaining.remove(j)
                    seen.append(j)
        if deg>=2*len(seen):return True
    return False

def cuts():
    whole=set(range(14))
    best=21
    for mask in range(1,1<<13):
        shore={i for i in whole if mask>>i&1}
        cut=sum((i in shore)!=(j in shore)for i,j in edges)
        assert cut>=3
        if cut<best and cyclic(shore) and cyclic(whole-shore):best=cut
    assert best==6
    print('Minimum cyclic boundary on the cubic core:',best)

def choose():
    seen=set()
    for m in sorted(range(1<<14),key=int.bit_count):
        c=[(m>>i&1)^(i>=7) for i in range(14)]
        if c[0]!=1 or c[7]!=1:continue
        split=[e for e in edges if e!=f and c[e[0]]==c[e[1]]]
        if len(split)<6 or len(split)>9:continue
        for a,b in edges:
            if c[a]==c[b]:continue
            x,y=(a,b) if c[a]==0 else (b,a)
            if y in f:continue
            n={i+j-x for i,j in edges if x in (i,j)}-{y}
            typ='adjacent'if n.intersection(f) else 'marked'+str(sum(c[i]==0 for i in n))
            if typ in seen:continue
            seen.add(typ)
            g=[[]for _ in range(14)]
            def add(i,j):
                g[i].append(j)
                g[j].append(i)
            for i,j in edges:
                if (i,j)in split or (i,j)==(a,b):
                    v=len(g)
                    g.append([])
                    add(i,v)
                    add(v,j)
                else:add(i,j)
            r=next(k for k in range(14,len(g)) if set(g[k])=={a,b})
            yield typ,split,g,r,x,y
            if len(seen)==4:return
    raise AssertionError('missing type')

def check(g,r,x,y):
    def color(skip):
        d={0:0}
        todo=[0]
        bip=True
        for v in todo:
            for w in g[v]:
                if w==r or (min(v,w),max(v,w))==skip:continue
                if w not in d:
                    d[w]=1-d[v]
                    todo.append(w)
                if d[w]==d[v]:bip=False
        assert len(d)==len(g)-1
        return d if bip else {}
    assert not color(None)
    for i,nb in enumerate(g):
        for j in nb:
            assert not set(nb).intersection(g[j])
            if i<j and r not in (i,j):
                d=color((i,j))
                if d:assert d[x]!=d[y]
                if (i,j)==f:assert d
    # A witness accepting both P and N independently at every mark.
    rows=[[w for w in W if len(g[i])==3 or i==r or (P&N)>>w[2]&1] for i in range(len(g))]
    rows[r]=[w for w in W if S[w[2]][1] in (0,3) or S[w[2]][2]==4]
    slots=[[g[j].index(i)for j in nb]for i,nb in enumerate(g)]
    conn=[(i,k,j,slots[i][k]) for i,nb in enumerate(g)for k,j in enumerate(nb)]
    def search(D):
        while True:
            changed=False
            for a,i,b,j in conn:
                ok=0
                for w in D[b]:ok|=M[w[j]]
                q=[w for w in D[a] if ok>>w[i]&1]
                if not q:return
                if len(q)!=len(D[a]):
                    D[a]=q
                    changed=True
            if not changed:break
        v=min((i for i,d in enumerate(D)if len(d)>1),
              key=lambda i:(len(D[i]),i),default=None)
        if v is None:return [d[0]for d in D]
        for w in D[v]:
            t=D.copy()
            t[v]=[w]
            sol=search(t)
            if sol:return sol
    sol=search(rows.copy())
    assert sol and all(w in rows[i] for i,w in enumerate(sol))
    assert all(M[sol[a][i]]>>sol[b][j]&1 for a,i,b,j in conn)
    print('root',r,'state',sol[r][2],'words',','.join(str(W.index(w))for w in sol))

if __name__=='__main__':
    cuts()
    for typ,split,g,r,x,y in choose():
        print(typ,'order',len(g),'terminals',x,y,'marks',split)
        check(g,r,x,y)
