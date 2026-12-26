"""Small independent verifier. Uses just Python's standard library."""
from itertools import product
from pathlib import Path
from collections import Counter
from sys import argv
from paths.check import states, load, out, transpose, words, require, bits

HERE=Path(__file__).resolve().parent
T=load(HERE/'profiles.txt')
S=range(22)
def compatible(i,j):
    b,d,c=states[i]
    a,f,h=states[j]
    return a==b and d!=f and (not d%3 or not f%3 or c+h>=5)
N=[[j for j in S if compatible(i,j)] for i in S]

def graph(txt):
    n=ord(txt[0])-63
    bb=''.join(f'{ord(z)-63:06b}' for z in txt[1:])
    edges=[p for p,b in zip(((i,j) for j in range(n) for i in range(j)),bb) if b=='1']
    require([sum(v in p for p in edges)for v in range(n)]==[2,2]+[3]*(n-2))
    return n,edges

C=graph('MSP@@?QCOS@C@Q@D?')
P=graph('ISP@PGXD_')
def uv(a,b):return (a,b) if a<b else (b,a)
q=[0,4,1,5,3,9,2,6,8,7]
require({uv(q[a],q[b]) for a,b in P[1]+[(0,1)]}==
        {edge for i in range(5) for edge in
         (uv(i,(i+1)%5),uv(i,5+i),uv(5+i,5+(i+2)%5))})
require(all(T[25][x]&2099129==2099129 for x in bits(2099005)))
require(all(T[25][x]&2099005==2099005 for x in bits(2099129)))

def components(n,edges,d):
    adj={v:set() for v in range(n) if d[v]%3}
    for a,b in edges:
        if a in adj and b in adj:
            adj[a].add(b)
            adj[b].add(a)
    if any(len(x)>2 for x in adj.values()):return None
    rest=set(adj)
    sizes=[]
    budget=[0]*n
    group=[-1]*n
    while rest:
        todo=[rest.pop()]
        comp=set(todo)
        while todo:
            u=todo.pop()
            for v in adj[u]&rest:
                todo.append(v)
                comp.add(v)
                rest.remove(v)
        h=len(comp)
        if h>5 or sum(len(adj[v]) for v in comp)!=2*(h-1):return None
        for v in comp:
            if len(adj[v])<2:budget[v]=5-h
            group[v]=len(sizes)
        sizes.append(h)
    return sizes,budget,group

# Enumerate only binary words, never the 74 capacity words. Earlier
# vertex bits and incident sums are the only pruning in this recursion.
def intrinsic(piece):
    n,edges=piece
    nxt=[[] for _ in range(n)]
    prev=[[] for _ in range(n)]
    for a,b in edges:
        nxt[a].append(b)
        prev[b].append(a)
    labels={}
    d=[0]*n
    I={}
    count=0
    def rec(v):
        nonlocal count
        if v<n:
            future=nxt[v]+([-1] if v<2 else [])
            start=sum(labels[u,v] for u in prev[v])
            for w in product([0,1],repeat=len(future)):
                d[v]=start+sum(w)
                if any(d[u]==d[v]for u in prev[v]):continue
                for a,c in zip(future,w):labels[v,a]=c
                rec(v+1)
            return
        ans=components(n,edges,d)
        if ans is None:return
        count+=1
        _,h,g=ans
        caps=[h[:2]]
        if g[0]==g[1] and h[0] and h[1]:
            require(h[0]==h[1])
            caps=[(x,h[0]-x)for x in range(h[0]+1)]
        for a,b in caps:
            i=states.index((labels[0,-1],d[0],a))
            j=states.index((labels[1,-1],d[1],b))
            I[i,j]=labels.copy()
    rec(0)
    print('order',n,'valid bit assignments',count,'maximal port pairs before pruning',len(I))
    return I
def exterior(I):
    return {(u,v):w for (a,b),w in I.items() for u in N[a]for v in N[b]}
def matrix(E):
    return tuple(sum(1<<j for j in S if (i,j)in E) for i in S)
IC=intrinsic(C)
IP=intrinsic(P)
ECC=exterior({(i,j):(l,r) for (i,k),l in IC.items()for (h,j),r in IC.items() if compatible(k,h)})
EC=exterior(IC)
EP=exterior(IP)
require(matrix(EC)==T[111] and matrix(ECC)==T[20] and matrix(EP)==T[25])
r=sum(1<<i for i in (0,8,9,10,13,14,15,21))
require(T[111]==transpose(T[111]) and T[111][0]==T[111][21]==r)
require(out(r,r)==(1<<21)+1)
require(T[20][0]==T[20][21]==(1<<21)-2)
print('Exact exterior sizes for C, S(C,C), P:',len(EC),len(ECC),len(EP))

# Two interchangeable edge classes for arbitrary cubic cores.
def has(m, pairs):
    return all(m[i]>>j&1 and m[j]>>i&1 for i,j in pairs)
U={i for i,m in T.items() if has(m,[(1,1),(1,15),(15,15)])}
V={i for i,m in T.items() if has(m,[(0,1),(0,15),(1,15)])}
require((1,1,15)in words and (0,0,0)in words)
require((len(U),len(V),len(U|V))==(26,28,51) and {20,72,110,131}<=U|V)
print('Flexible:',sorted(U))
print('Oriented:',sorted(V))

# Assemble an explicit coloring of the expanded K3,3.
n=6
E={}
def add(a,b,c):
    p=uv(a,b)
    require(a!=b and p not in E)
    E[p]=c
def block(piece,lab):
    global n
    base=n
    n+=piece[0]
    for a,b in piece[1]:add(base+a,base+b,lab[a,b])
    return (base,base+1,lab[0,-1],lab[1,-1])
for i,j in product(range(3),repeat=2):
    if i==j==0:
        l,r=ECC[15,15]
        a,b,s,t=block(C,l)
        c,f,g,h=block(C,r)
        require(t==g)
        add(b,c,t)
    elif i==j:
        a,f,s,h=block(P,EP[15,15])
    else:
        a,f,s,h=block(C,EC[1,1])
    add(i,a,s)
    add(j+3,f,h)
require(n==138 and len(E)==207)
adj=[{y for p in E if x in p for y in p if y!=x}for x in range(n)]
require(all(len(a)==3 for a in adj))
require(all(not (adj[a]&adj[b]) for a,b in E))
for forbidden in E:
    seen={0}
    todo=[0]
    while todo:
        u=todo.pop()
        for v in adj[u]-seen:
            if uv(u,v)==forbidden:continue
            seen.add(v)
            todo.append(v)
    require(len(seen)==n)
d=[sum(E[uv(x,y)] for y in adj[x])for x in range(n)]
require(d[:6]==[1]*6 and all(d[a]!=d[b] for a,b in E))
sizes,_,_=components(n,E,d)
print('G138: cubic, simple, connected, bridgeless, triangle-free. Path counts',dict(sorted(Counter(sizes).items())))
data=''.join(f'{a} {b} {E[a,b]}\n' for a,b in sorted(E))
if '--write' in argv:(HERE/'G138.txt').write_bytes(data.encode('ascii'))
else:require(data==(HERE/'G138.txt').read_text('ascii'))
print('G138 witness verified.')

# An independent four-vertex witness, followed by an infeasibility proof at three.
def check_short():
    lines=(HERE/'G138P4.txt').read_text('ascii').splitlines()
    lab={(u,v):c for u,v,c in (map(int,z.split()) for z in lines)}
    require(len(lines)==len(E) and E.keys()==lab.keys() and set(lab.values())=={0,1})
    f=[sum(lab[uv(x,y)] for y in adj[x]) for x in range(n)]
    require(all(f[a]!=f[b] for a,b in E))
    s,_,_=components(n,E,f)
    require(max(s)==4)
    print('G138 with four-vertex bound:',dict(sorted(Counter(s).items())))

from itertools import combinations
def setup(n,E,k):
    g=[sorted(x) for x in adj]
    I={e:i for i,e in enumerate(E)}
    def idx(u,v):return I[min(u,v),max(u,v)]
    Q=[]
    m=len(E)
    def d(v,c):return 1+m+4*v+c
    def sat(v):return 1+m+4*len(g)+v
    for v in range(n):
        X=[1+idx(v,u) for u in g[v]]
        for z in product(range(2),repeat=3):
            a=[-x if i else x for i,x in zip(z,X)]
            Q.append(a+[d(v,sum(z))])
            Q.append(a+[(1 if sum(z) in [0,3] else -1)*sat(v)])
        if k>0:Q.append([sat(v)]+[sat(u) for u in g[v]])
    for u,v in E:
        for i in range(4):Q.append([-d(u,i),-d(v,i)])
    if k>=2:
        banned=set()
        def dfs(p):
            if (len(p)>2 and p[0] in g[p[-1]]) or len(p)>k:
                banned.add(tuple(sorted(p)))
                return
            for v in g[p[-1]]:
                if v not in p:dfs(p+[v])
        for v in range(n):dfs([v])
        for p in sorted(banned):Q.append([sat(v) for v in p])
    return Q


def dimacs(q):
    count=max(abs(x) for r in q for x in r)
    return f'p cnf {count} {len(q)}\n'+''.join(' '.join(map(str,r))+' 0\n' for r in q)

def refutation():
    from collections import defaultdict
    q=setup(n,sorted(E),3)
    require(dimacs(q)==(HERE/'G138P3.cnf').read_text('ascii'))
    loc=defaultdict(list)
    units=[]
    def add_clause(c):
        c=tuple(set(c))
        if len(c)==1:units.append(c[0])
        for x in c:loc[x].append(c)
    for c in q:add_clause(c)
    def conflict(c):
        pending=units+[-x for x in c]
        true=set()
        while pending:
            v=pending.pop()
            if v in true:continue
            if -v in true:return True
            true.add(v)
            for cl in loc[-v]:
                last=0
                for u in cl:
                    if u in true:break
                    if -u not in true:
                        if last:break
                        last=u
                else:
                    if not last:return True
                    pending.append(last)
        return False
    proof=(HERE/'G138P3.rup').read_text('ascii').splitlines()
    for j,line in enumerate(proof,1):
        *c,end=map(int,line.split())
        require(end==0 and all(0<abs(u)<=897 for u in c))
        require(conflict(c))
        require(bool(c)==(j<len(proof)))
        add_clause(c)
    require(len(proof)==3775 and len(q)==4002)
    print('G138: bound three impossible,',len(q),'clauses,',len(proof),'RUP additions.')
check_short()
refutation()
