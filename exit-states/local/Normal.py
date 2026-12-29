"""Check two direct rooted examples without using the two-terminal relation tables.

Python 3.10 or later. The optional --produce mode alone uses python-sat.
All labels are zero based. For each bit string the two final bits are at t and r.
"""
from itertools import product
from pathlib import Path
from collections import Counter
import sys

here=Path(__file__).resolve().parent
P,N,Y,U=3995577,4122429,4126653,(1<<22)-1
T=(1<<21)+1
S=[(b,d,h) for b in range(2) for d in range(b,b+3)
   for h in range(5 if d%3 else 1)]
def compatible(x,y):
    b,d,h=x
    e,s,k=y
    return b==e and d!=s and (d*s%3==0 or h+k>=5)
M=[sum(1<<j for j,y in enumerate(S) if compatible(x,y))for x in S]
def check_masks():
    # Complementary pairs have one representative with edge bit zero.
    assert len(S)==22
    tally=Counter()
    for code in range(1<<11):
        A=0
        for j,(b,d,h) in enumerate(S[:11]):
            if code>>j&1:
                A |= M[j]|M[S.index((1,3-d,h))]
        sat=bool(code&1)
        mx=[max([h for i,(b,e,h) in enumerate(S[:11]) if code>>i&1 and e==d]+[-1]) for d in (1,2)]
        maj,minor=mx
        mixed=max(mx)>=0
        assert (P&A==P)==((sat and mixed)or(maj==4 and minor>=3))
        assert (N&A==N)==((sat and mixed)or(minor==4 and maj>=3))
        if P&A==P or N&A==N:
            assert A in (P,N,Y,U)
            tally[A]+=1
    print("Complement-symmetric terminal sets:",2048,"passing offers",dict(sorted(tally.items())))
def example74():
    E=[]
    def piece(label,k):
        order=ord(label[0])-63
        data=iter(''.join(format(ord(c)-63,'06b') for c in label[1:]))
        for b in range(order):
            for a in range(b):
                if next(data)=='1':E.append((k+a,k+b))
    for label,k in [('MSP@@?QCOS@C@Q@D?',0),('OqG___GA?H?a?g?a?IOAI',14),
                    ('LqGO_WI@?C_H?L',30),('OqG___GA?H?a?g?a?IOAI',43),
                    ('MSP@@?QCOS@C@Q@D?',59)]:piece(label,k)
    return sorted(E+[(1,14),(15,31),(32,43),(44,59),(60,73),(0,73)])
def graph(n):
    E=[tuple(map(int,s.split())) for s in (here/f'G{n}.txt').read_text('ascii').splitlines()]
    t,r={60:(0,59),74:(30,73)}[n]
    if n==74: assert E==example74()
    assert E==sorted(set(E)) and len(E)==3*n//2-1
    G=[{}for _ in range(n)]
    for k,(a,b) in enumerate(E,1):
        assert 0<=a<b<n
        G[a][b]=G[b][a]=k
    assert all(len(g)==3-(i in (t,r))for i,g in enumerate(G))
    for a,b in E:
        assert not set(G[a])&set(G[b])
        V=[0]
        for v in V:
            for w in G[v]:
                if w not in V and {v,w}!={a,b}:V.append(w)
        assert len(V)==n
    return E,G,t,r
def check_solution(n,mask,goal,s):
    E,G,t,r=graph(n)
    assert set(s)<={'0','1'} and len(s)==len(E)+2
    d=[0]*n
    for (a,b),x in zip(E,s):
        d[a]+=int(x);d[b]+=int(x)
    d[t]+=int(s[-2]);d[r]+=int(s[-1])
    assert all(d[v]!=d[w] for v,w in E)
    def minority(v):
        return int(s[-2 if v==t else -1])==2-d[v]
    demand=0
    if d[t]%3:
        if mask in ('P','N'):
            demand=1+int(minority(t)!=(mask=='P'))
        elif mask in ('1','16'):
            assert (int(s[-2]),d[t],0)==S[int(mask)]
        else:raise AssertionError('mixed input at saturated-only test')
    else:assert mask in ('P','N','T')
    X={v for v,g in enumerate(d)if g%3}
    if goal=='sat':assert r not in X
    else:assert r in X and minority(r)==(goal[0]=='i')
    while X:
        C=[min(X)]
        for v in C:
            for w in G[v]:
                if w in X and w not in C:C.append(w)
        deg={v:len(set(G[v])&set(C))for v in C}
        assert max(deg.values())<=2 and sum(deg.values())==2*(len(C)-1)
        if t in deg and demand: assert deg[t]<=1
        if r in deg:
            assert len(C)==int(goal[1])
            if len(C)==2:assert t not in deg
        assert len(C)+(demand if t in C else 0)<=5
        X.difference_update(C)
def formula(n,mask,goal):
    # Clauses are all necessary. Witnesses are checked outside this encoding.
    E,G,t,r=graph(n)
    u=len(E)+2
    def sat(v):return u+v+1
    def degree(v,k):return u+n+4*v+k+1
    F=[]
    costs=[]
    for v,g in enumerate(G):
        cols=list(g.values())+([u-1]if v==t else [u]if v==r else [])
        for b in product(range(2),repeat=3):
            z=sum(b);mix=z%3!=0
            off=[-i if bit else i for i,bit in zip(cols,b)]
            F.extend([off+[degree(v,z)],off+[-sat(v)if mix else sat(v)]])
            minority=b[-1]==2-z
            if v==t:
                if mask in ('1','16') and (b[-1],z,0)!=S[int(mask)]:F.append(off)
                if mix:
                    if mask=='T':F.append(off)
                    need=(1+int(minority!=(mask=='P'))if mask in ('P','N')
                          else int(not minority)if mask=='U-' else 0)
                    if need:
                        F.append(off+[sat(w)for w in g])
                        costs.append((off,need))
            if v==r:
                if goal=='sat':
                    if z!=0:F.append(off)
                elif not mix or minority!=(goal[0]=='i'):F.append(off)
        F.append([sat(v)]+[sat(w)for w in g])
    if goal!='sat':
        if goal[1]=='1':
            for w in G[r]:F.append([sat(w)])
        else:
            F.append([-sat(w) for w in G[r]])
            F.append([sat(w) for w in G[r]])
            for w in G[r]:
                if w==t:F.append([sat(w)])
                for x in G[w]:
                    if x!=r:F.append([sat(w),sat(x)])
    for v,w in E:
        for k in range(4):F.append([-degree(v,k),-degree(w,k)])
    def walk(p):
        v=p[-1]
        if len(p)==6 or (len(p)>2 and p[0] in G[v]):
            F.append([sat(w)for w in p]);return
        if p[0]==t:
            for off,need in costs:
                if len(p)+need>5:F.append(off+[sat(w)for w in p[1:]])
        for w in G[v]:
            if w not in p:walk(p+[w])
    for v in range(n):walk([v])
    return F
def fmt(C):
    v=max(abs(i)for c in C for i in c)
    return f'p cnf {v} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n'for c in C)
cases=[(74,'T','i1'),(74,'T','a1'),(74,'1','sat'),(74,'16','sat'),
       (60,'P','i1'),(60,'P','a2'),(60,'N','sat')]
fail=[(74,'U-','sat','zero'),(60,'P','a1','isolated'),(60,'P','sat','saturated')]
def produce():
    from pysat.solvers import Glucose4
    (here/'G74.txt').write_bytes(''.join(f'{v} {w}\n' for v,w in example74()).encode())
    records=[]
    for n,mask,goal in cases:
        with Glucose4(bootstrap_with=formula(n,mask,goal))as s:
            assert s.solve(),(n,mask,goal)
            positive=set(s.get_model())
            b=''.join(str(int(i in positive))for i in range(1,3*n//2+2))
            check_solution(n,mask,goal,b)
            records.append(f'{n} {mask} {goal} {b}\n')
    (here/'witness.txt').write_bytes(''.join(records).encode())
    for n,mask,goal,name in fail:
        C=formula(n,mask,goal)
        with Glucose4(bootstrap_with=C,with_proof=True) as s:
            assert not s.solve()
            p=s.get_proof()
            assert p and '0' in p
            (here/(name+'.cnf')).write_bytes(fmt(C).encode())
            (here/(name+'.rup')).write_bytes(('\n'.join(p)+'\n').encode())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check_masks()
    if sys.argv[1:]==['--produce']:produce()
    else:assert len(sys.argv)==1
    rec=[]
    for line in (here/'witness.txt').read_text('ascii').splitlines():
        n,mask,goal,s=line.split()
        check_solution(int(n),mask,goal,s);rec.append((int(n),mask,goal))
    assert rec==cases
    print('Direct edge labels checked:',len(rec))
    for n,mask,goal,name in fail:
        C=formula(n,mask,goal)
        assert fmt(C)==(here/(name+'.cnf')).read_text('ascii')
        print(name,'regenerated',len(C),'clauses')
