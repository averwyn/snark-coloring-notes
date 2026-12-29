"""Exact checks of the 62-vertex example and local orientation rules."""
from itertools import product
rows="""6,15,18 22,23,29 11,24,27 9,25,29 1,5,17 2,10,16 4,13,28
3,14,21 20,23,26 5,19,25 4,18,21 7,12,22 6,10,14 7,16,17
3,19,20 2,25,28 1,8,27 11,15,23 9,24,26 10,11,12 12,21,26
13,15,16 8,13,22 14,27,29 18,19,24 17,20,28"""
A=set(range(30))
trips={i:tuple(map(int,s.split(',')))for i,s in enumerate(rows.split(),34)}
X=set(trips)
assert X==set(range(34,60))
pair=[(30,31),(32,33)]
direct={30:(0,1),31:(2,3),32:(0,4),33:(5,6),60:(0,7),61:(8,9)}
E={tuple(sorted((i,j))) for i,v in (trips|direct).items()for j in v}|set(pair)
G=[set() for _ in range(62)]
for a,b in E:
    G[a].add(b);G[b].add(a)
assert len(E)==92 and all(len(z)==3-(i>=60) for i,z in enumerate(G))
# Build the suppression of the two ports.
H=[s-{60,61} for s in G[:60]]
for x,y in [direct[60],direct[61]]:
    assert y not in H[x]
    H[x].add(y);H[y].add(x)
assert all(len(z)==3 for z in H)
def conn(T,start,allowed):
    seen={start}
    q=[start]
    for i in q:
        for j in (T[i]&allowed)-seen:
            seen.add(j);q.append(j)
    return seen
assert conn(H,0,set(range(60)))==set(range(60))
assert conn(G,0,A|X)=={0}
assert conn(G,1,A|X)==(A|X)-{0}
assert conn(G,0,A|X|{30,31})==A|X|{30,31}
# 1,2 joined via an even path through triples, opposed by 1-30-31-2.
def girth(T):
    best=len(T)+1
    for root in range(len(T)):
        d={root:0};parent={root:-1}
        q=[root]
        for v in q:
            for u in T[v]:
                if u not in d:
                    d[u]=d[v]+1;parent[u]=v;q.append(u)
                elif u!=parent[v]:
                    best=min(best,d[v]+d[u]+1)
    return best
print('Order', len(G), 'girth', girth(G), 'suppressed girth',girth(H))
assert girth(G)>=7 and girth(H)>=7
def cut_test():
    calls=0
    def rec(v,cut,q):
        nonlocal calls
        calls+=1
        for x in q:
            c=v[x]
            opposite=[]

            for y in H[x]:
                if v[y]<0:continue
                if v[y]!=c:opposite.append(y)
            if len(opposite)>=2:return
            def setbit(z,b):
                nonlocal cut
                cut+=sum(v[w]==1-b for w in H[z])
                v[z]=b;q.append(z)
            for y in H[x]:
                if v[y]<0:
                    if opposite or sum(v[u]==c for u in H[y])>=2:
                        setbit(y,c)
                        if cut>6:return
                elif v[y]!=c:
                    for z in H[y]:
                        if v[z]<0:
                            setbit(z,1-c)
                            if cut>6:return
                        elif v[z]==c and z!=x:return
        if -1 not in v:
            assert 1 not in v
            return
        front=next(i for i in range(len(v)) if v[i]<0 and any(v[y]>=0 for y in H[i]))
        for b in (0,1):
            c=cut+sum(v[w]==1-b for w in H[front])
            if c>6:continue
            copy=v[:];copy[front]=b
            rec(copy,c,[front])
    rec([0]+[-1]*59,0,[0])
    print('Stable cuts of size <=6 excluded, search calls', calls)
cut_test()
S=[(b,d,h)for b in range(2)for d in range(b,b+3)for h in range(5 if d%3 else 1)]
P,N=3995577,4122429
def mask(S0):return sum(1<<S.index(x) for x in set(S0))
def M(x,y):
    b,d,h=x;c,e,k=y
    return b==c and d!=e and (d*e%3==0 or h+k>=5)
def word(ws):
    d=sum(w[0]for w in ws)
    h=[w[2]for w in ws]
    return (len(ws)==3 and all(w in S and w[1]==d for w in ws)
            and (d%3==0 or min(h)==0 and sum(h)==4))
Q=[s for s in S if s[1]%3]
assert mask(x for x in S if any(M(x,y)for y in Q))==P|N
assert all((P&N)>>S.index(s)&1 for s in S if s[1]%3==0 or s[2]>=2)
for x,y in product((0,1),repeat=2):
    # Two ports on a pair, with the first mask N.
    a=x;b=1-x if x==y else x;e=1-x
    u=x+a+e;v=y+b+e
    assert word([(x,u,0),(a,u,1),(e,u,3)])
    assert word([(y,v,0),(b,v,2),(e,v,2)])
    assert M((e,u,3),(e,v,2)) and N>>S.index((a,u,1))&1
for x,y,z in product((0,1),repeat=3):
    # One port on a pair.
    p=1^x^y^z;e=1-(x if x==p else y)
    u=x+p+e;v=y+z+e
    assert word([(x,u,0),(p,u,3),(e,u,1)])
    assert word([(y,v,0),(z,v,0),(e,v,4)])
    assert M((e,u,1),(e,v,4))
for i,j,k,l in product((0,1),repeat=4):
    if (i+j+k+l)%2==0:continue
    x=i+j;y=k+l;s=(1+x+y)//2
    p=s-x;q=s-y;w=2-s
    assert word([(i,s,0),(j,s,0),(p,s,4)])
    assert word([(k,s,0),(l,s,0),(q,s,4)])
    assert word([(p,3-s,2),(q,3-s,2),(w,3-s,0)])
    assert M((p,s,4),(p,3-s,2)) and M((q,s,4),(q,3-s,2))
    assert M((w,3-s,0),(w,3*w,0))
    for z in (0,1):
        assert word([(w,1+z,0),(z,1+z,0),(1-w,1+z,4)])
print('All mixed output rows and local cases passed.')
W={(60,0):'010010001010101111010001111000',(60,1):'010010011010001110010101111010',
   (61,0):'010010001110101111010001100010',(61,1):'010010001010101111010001111010'}
def check(r,mask_in,target):
    b,d,h=target
    parity=(d-b)%2
    bits=list(map(int,W[r,parity]))
    if sum(bits[i] for i in G[r])!=d-b:
        bits=[1-x for x in bits]
    at={}
    for i in A:
        for j in G[i]:at[i,j]=(bits[i],3*bits[i],0)
    for i in X:
        s=sum(bits[j]for j in G[i])
        assert s in (1,2)
        for k,j in enumerate(sorted(G[i])):at[i,j]=(bits[j],s,4 if k==0 else 0)
    for u,v in pair:
        a,c=(bits[i] for i in direct[u])
        e=1-(a if a==c else bits[direct[v][0]])
        for i,j in ((u,v),(v,u)):
            s=e+sum(bits[x]for x in direct[i])
            at[i,j]=(e,s,4)
            for x in direct[i]:at[i,x]=(bits[x],s,0)
    for i in (60,61):
        x,y=direct[i]
        p=b if i==r else 1-bits[x]
        t=h if i==r else 4
        s=bits[x]+bits[y]+p
        at[i,x]=(bits[x],s,4-t);at[i,y]=(bits[y],s,0);at[i,-1]=(p,s,t)
    assert at[r,-1]==target
    assert mask_in>>S.index(at[121-r,-1])&1
    for i,z in enumerate(G):
        assert word([at[i,j]for j in z]+([at[i,-1]]if i>59 else []))
    assert all(M(at[i,j],at[j,i]) for i,j in E)
for r,t,y in product((60,61),(P,N),Q):check(r,t,y)
print('80 complete word assignments for 2 exits, 2 input masks and 20 mixed states each.')
