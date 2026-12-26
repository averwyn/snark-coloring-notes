"""Independent verification of the marked two-port obstruction. Python 3.10+."""
from pathlib import Path
from itertools import product
from functools import lru_cache

def need(x):
    if not x:raise ValueError("check failed")
S=[(b,d,h)for b in range(2)for d in range(b,b+3)for h in range(5 if d%3 else 1)]
N=range(22)
P=3995577
M=tuple(sum(1<<j for j,(c,e,k)in enumerate(S)
            if b==c and d!=e and (not d*e%3 or h+k>=5))for b,d,h in S)
W=[(i,j,k)for i,j,k in product(N,repeat=3)
   for (a,d,h),(b,e,u),(c,f,v)in [(S[i],S[j],S[k])]
   if d==e==f==a+b+c and (not d%3 or (h+u+v==4 and min(h,u,v)==0))]
need(len(W)==74 and [M[j]for j in (0,3,7)]==[2046,1537,33])
C="MSP@@?QCOS@C@Q@D?"
F="G?iRIo"
O="OqG___GA?H?a?g?a?IOAI"
def edges(s,h=0):
    n=ord(s[0])-63
    need(len(s)==1+(n*(n-1)//2+5)//6)
    E=[]
    for j in range(1,n):
        for i in range(j):
            p=j*(j-1)//2+i
            if (ord(s[1+p//6])-63)>>(5-p%6)&1:E.append((h+i,h+j))
    return E
def graph60():
    E=edges(C,1)+edges(C,15)+[(2,15),(0,29),(0,30),(1,29),(16,30),(31,29),(32,30),(31,32)]
    E+=edges(F,33)+[(35,31),(36,32)]
    E+=edges(O,41)+[(57,33),(58,34),(57,41),(58,42),(59,57),(59,58)]
    return sorted(tuple(sorted(e))for e in E)
def adjacency(E,n):
    A=[set()for _ in range(n)]
    for x,y in E:
        need(x!=y and y not in A[x]and not A[x]&A[y])
        A[x].add(y)
        A[y].add(x)
    return A
def validate(E,n,p,r):
    A=adjacency(E,n)
    need(all(len(z)==3-(i in (p,r))for i,z in enumerate(A)))
    for x,y in E:
        seen={0}
        queue=[0]
        for u in queue:
            for v in A[u]-seen:
                if {u,v}!={x,y}:seen.add(v);queue.append(v)
        need(len(seen)==n)

def bits(x):
    while x:
        q=x&-x
        yield q.bit_length()-1
        x-=q
def image(r,x):
    z=0
    for i in bits(x):z|=r[i]
    return z
def mul(a,b):
    return tuple(image(b,x)for x in a)
def exterior(i):
    return mul(M,mul(i,M))
def project(i,x):
    return sum(1<<j for j in N if i[j]&x)
def rel(pairs):
    r=[0]*22
    for i,j in pairs:r[i]|=1<<j
    return tuple(r)
def star(x):
    return rel((i,j)for i,j,k in W if x>>k&1)
def parallel(a,b):
    return rel((k,z)for i,j,k in W for u,v,z in W
               if a[i]>>u & b[j]>>v & 1)

@lru_cache(None)
def assignments(s,ports,bound=5):
    # Enumerate all compatible bit triples. Keep maximal terminal capacities.
    n=ord(s[0])-63
    A=adjacency(edges(s),n)
    need(all(len(z)==3-(i<ports)for i,z in enumerate(A)))
    order=[]
    while len(order)<n:
        order.append(max((i for i in range(n)if i not in order),
                         key=lambda i:(len(A[i]&set(order)),-i)))
    result=set()
    d={}
    vals={}
    def rec(k):
        if k<n:
            x=order[k]
            for w in product((0,1),repeat=3):
                z=sum(w)
                p=dict(zip(sorted(A[x]|({-1}if x<ports else set())),w))
                if any(d[y]==z or vals[y][x]!=p[y]for y in A[x]if y in d):continue
                d[x]=z
                vals[x]=p
                rec(k+1)
                del vals[x],d[x]
            return
        mixed={i for i in d if d[i]%3}
        seen=set()
        plans=[[0]*ports]
        for x in mixed:
            if x in seen:continue
            L=[x];seen.add(x);degree=0
            for u in L:
                adj=A[u]&mixed
                if len(adj)>2:return
                degree+=len(adj)
                for y in adj-seen:
                    L.append(y)
                    seen.add(y)
            if len(L)>bound or degree!=2*(len(L)-1):return
            endpoints=[u for u in L if u<ports and len(A[u]&mixed)<=1]
            budget=bound-len(L)
            if len(endpoints)==1:
                for plan in plans:plan[endpoints[0]]=budget
            elif len(endpoints)==2:
                new=[]
                for plan in plans:
                    for h in range(budget+1):
                        v=plan.copy()
                        v[endpoints[0]]=h
                        v[endpoints[1]]=budget-h
                        new.append(v)
                plans=new
            else:need(not endpoints)
        for plan in plans:
            result.add(tuple(S.index((vals[i][-1],d[i],plan[i]))for i in range(ports)))
    rec(0)
    return sorted(result)

def frame(s,a):
    return rel((x,y)for x,y,i,j in assignments(s,4)if a[i]>>j&1)

def response(x):
    # x acts on free incidence 0. The return mask is at free incidence 59.
    c=rel(assignments(C,2))
    chain=mul(c,mul(M,c))
    a=parallel(exterior(star(x)),exterior(chain))
    b=parallel(exterior(a),M)
    f=frame(F,exterior(b))
    g=parallel(exterior(f),exterior(rel(assignments(O,2))))
    y=exterior(g)
    return sum(1<<k for k in {k for i,j,k in W if y[i]>>j&1})

def tait_edges(E):
    used=[0]*60
    def rec(i):
        if i==len(E):return True
        a,b=E[i]
        for c in (1,2,4):
            if (used[a]|used[b])&c:continue
            used[a]|=c
            used[b]|=c
            if rec(i+1):return True
            used[a]^=c
            used[b]^=c
        return False
    return rec(0)

def closed(E):
    # An even shore of a cubic graph with exactly two outgoing edges forces equal colors.
    V={0,*range(29,41),57,58,59}
    K=sorted([(a,b)for a,b in E if a in V and b in V]+[(29,30),(57,58)])
    print('reduced',len(K),tait_edges(K))
    need(not tait_edges(K))
    bitsword='110001110110011000011011010110111000000111010010000111110100001011110100100111000111000100'
    E=E+[(0,59)]
    A=adjacency(E,60)
    need(len(E)==len(bitsword)==90)
    d=[0]*60
    for (a,b),t in zip(E,bitsword):
        d[a]+=int(t)
        d[b]+=int(t)
    need(all(d[a]!=d[b]for a,b in E))
    mix={v for v in range(60)if d[v]%3}
    seen=set()
    paths=[]
    for x in mix:
        if x in seen:continue
        seen.add(x)
        L=[x]
        excess=0
        for y in L:
            nbr=A[y]&mix
            need(len(nbr)<=2)
            excess+=len(nbr)
            for v in nbr-seen:L.append(v);seen.add(v)
        need(len(L)<=4 and excess==2*(len(L)-1))
        paths.append(len(L))
    print('Closing edge 0-59 gives a snark with path orders',sorted(paths))

def check():
    E=graph60()
    need(E==[tuple(map(int,l.split())) for l in
            (Path(__file__).parent/'G60.txt').read_text('ascii').splitlines()])
    validate(E,60,0,59)
    print('G60 checked, 60 vertices, 89 edges, ports 0 and 59, bridgeless and triangle-free.')
    for s,p in [(C,2),(F,4),(O,2)]:
        print(s,'maximal state tuples retained',len(assignments(s,p)))
    r=response(P)
    q=image(M,r)
    print('Inner states at 59 for offer P at 0',list(bits(r)))
    need(r==2097150-(1<<5)-(1<<20) and q==4122429)
    print('Exterior offer at 59',q,list(bits(q)))
    for i in [0,3,7]:
        print('trial',i,'intersection',list(bits(r&M[i])))
        need(bool(r&M[i])==(i!=7))
    T=tuple(image(M,response(M[i]))for i in N)
    need(all(T[i]==((1<<22)-1 if i in (0,10,15,21)else 4122429)for i in N))
    print('Exact exterior rows from 0 to 59',T)
    need(project(T,2063358)==(1<<22)-1)
    print('Reverse offer',project(T,2063358))
    need(bool(P&r))
    print('P,P feasible',bool(P&r))
    closed(E)
if __name__=='__main__':check()
