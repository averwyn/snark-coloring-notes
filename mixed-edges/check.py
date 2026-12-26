"""Finite parts of the mixed-edge extension theorems. No dependencies."""
from pathlib import Path
from functools import lru_cache
from itertools import product, combinations_with_replacement as pairs
from collections import Counter
from sys import argv
here=Path(__file__).resolve().parent

def need(ok,reason="test failed"):
    if not ok:raise ValueError(reason)
def bits(x):
    while x:
        y=x&-x
        yield y.bit_length()-1
        x-=y

S=[(c,s,a)for c in range(2) for s in range(c,c+3)
   for a in range(5 if s%3 else 1)]
N=range(22)
flip=[S.index((1-c,3-s,a)) for c,s,a in S]
def dual(x):return sum(1<<flip[i]for i in bits(x))
def link(x,y):
    c,s,a=S[x]
    b,t,h=S[y]
    return c==b and s!=t and (s*t%3==0 or a+h>=5)
M=tuple(sum(1<<j for j in N if link(i,j))for i in N)
W=[]
for i,j,k in product(N,repeat=3):
    a,b,c=S[i],S[j],S[k]
    u,v,w=a[2],b[2],c[2]
    if a[1]==b[1]==c[1]==a[0]+b[0]+c[0] and (not a[1]%3 or (u+v+w==4 and min(u,v,w)==0)):
        W.append((i,j,k))
need(len(S)==22 and len(W)==74 and M[0]==2046)
@lru_cache(None)
def O(a,b):
    y=0
    for i,j,k in W:
        if a>>i & b>>j & 1:y|=1<<k
    return y
def image(a,m):
    y=0
    for i in bits(a):y|=m[i]
    return y
def sub(a,b):return a&~b==0
def has(y,family):return any(sub(x,y)for x in family)
def transpose(r):
    return tuple(sum(1<<i for i in N if r[i]>>j&1) for j in N)
def read(path,n):
    table={};nt=set()
    for ix,line in enumerate(path.read_text("ascii").splitlines(),1):
        flag,name,size,*data=line.split()
        r=tuple(map(int,data))
        need(len(r)==22 and all(0<=z<2**22 for z in r))
        need(sum(z.bit_count()for z in r)==int(size))
        need(all(dual(r[i])==r[flip[i]] for i in N))
        need(flag in ('0','1'))
        if flag=='0':nt.add(ix)
        table[ix]=r
    need(len(table)==n)
    for ix,r in table.items():
        need(any(transpose(r)==m and (ix in nt)==(j in nt)for j,m in table.items()))
    return table,nt

# The offers in the paper. The first three allow exceptions at an isolated
# vertex. The remaining five always give all eight words in any such triple.
A=(2046,3733377,4192317,2096897,2148351,2160573,4193793,2097150)
D=[(x,dual(x)) for x in A]
U=(3989504,2156289,2046,2095104)
Z=(2131967,4193281,4126593,4065279,4192317,2097151,4194302)
V=U+Z
def forbidden(a,b,c):
    return tuple(2*i+j for i,j in product(range(2),repeat=2)if not O(a[0],b[i])&c[j])
def triple_checks():
    need(all(has(x,V)for p in D for x in p))
    bad={(i,j,k):forbidden(D[i],D[j],D[k]) for i,j,k in pairs(range(8),3)
         if forbidden(D[i],D[j],D[k])}
    need(bad=={(0,0,0):(0,), (0,0,2):(1,), (0,1,1):(0,)},str(bad))
    need(all(O(a,b)&c for a,b,c in product(Z,Z,V)))
    print("Exceptional triples modulo complement:",bad)
    print("Root tests:",len(Z)**2*len(V))

def rectangle(r):
    return any(all(sub(b,r[i]) for i in bits(a))for a,b in product(V,repeat=2))
def moves(r):
    return all(has(image(O(x,y),r),Z) for x,y in pairs(V,2))
def strong(r):
    return rectangle(r)and moves(r)and moves(transpose(r))
def optional(r):
    return (r[0]&2097153)==2097153
def responsive(r):
    return has(r[0],A[3:])and has(transpose(r)[0],A[3:])
def star(r):
    return has(r[0],A)
def problems(r):
    # For each tuple of external offer types, enumerate all eight inputs
    # modulo complementation. Cache the images of endpoint offers.
    cache={}
    def push(x,y):
        if (x,y)not in cache:cache[x,y]=image(O(x,y),r)
        return cache[x,y]
    for (i,j),(k,h) in product(pairs(range(8),2),repeat=2):
        a,b,c,d=D[i],D[j],D[k],D[h]
        bad=tuple(4*x+2*y+z for x,y,z in product(range(2),repeat=3)
                  if not (push(a[0],b[x]) & O(c[y],d[z])))
        if bad: yield (i,j,k,h),bad

def check_table(R,nt,n):
    AA=set();AB=set();BB=set();good=set();parity=set()
    for idx,r in R.items():
        if optional(r):AA.add(idx)
        if star(r):AB.add(idx)
        if responsive(r):good.add(idx)
        if strong(r):BB.add(idx)
    allkeys=set(R)
    # Each seed row is the exterior relation in the orientation specified
    # by its position. Two rows per named seed, odd first and even reversed.
    if n==218:
        need(all(transpose(R[i])==R[i+1]for i in range(1,n,2)))
        need(len(nt)==80 and nt<=good)
        need(nt-BB=={87,88})
        need(nt-AA=={43,44,211,212})
        need(allkeys-AB=={81,82,84,85})
        need(15 in AA&good&BB)
    for i,r in [(0,M),*R.items()]:
        parity_ok=True
        for ijkh,w in problems(r):
            if 1 not in ijkh and len({q.bit_count()%2 for q in w})>1:parity_ok=False
            if i in BB:need(len(w)==1,('strong pair',i,ijkh,w))
        if parity_ok:parity.add(i)
    need(len(parity)==n+1,('parity',allkeys-parity))
    print(n,'records. Interior of A:',len(AA),'crossing:',len(AB),'free in both orders:',len(good))
    print('Strong internal records:',len(BB),'unconditional on the three placements:',len(AA&BB&good))
    print('All four-contact parity tests without type 1 passed:',(n+1)*28**2)
    print('Three-placement list',sorted(AA&BB&good))
    print('Checked all',len(BB)*36**2,'two-vertex tests on strong records.')
    return AA,AB,BB,good

def graph(s):
    n=ord(s[0])-63
    w=''.join(f'{ord(t)-63:06b}'for t in s[1:])
    edges=[(i,j)for i,j in ((i,j)for j in range(n)for i in range(j))if w[(j*(j-1))//2+i]=='1']
    deg=[sum(v in p for p in edges)for v in range(n)]
    need(deg==[2,2]+[3]*(n-2))
    return n,edges
def tait(s):
    n,edges=graph(s)
    used=[0]*n
    used[0]=used[1]=1
    def rec(j):
        if j==len(edges):return True
        u,v=edges[j]
        for bit in (1,2,4):
            if not ((used[u]|used[v])&bit):
                used[u]|=bit
                used[v]|=bit
                if rec(j+1):return True
                used[u]^=bit
                used[v]^=bit
        return False
    return rec(0)
def exceptions():
    counts=Counter()
    totals=[]
    for z in (here/'projected.txt').read_text('ascii').splitlines():
        if ' leaves ' in z:
            n,l,a,v,b,e,c=z.split()
            need((l,v,e)==('leaves','valid','exceptional'))
            totals.append(tuple(map(int,(n,a,b,c))))
            continue
        graph6,offer=z.split()
        need(tait(graph6),'non-Tait exception '+graph6)
        counts[int(offer)]+=1
    need(totals==[(4,0,0,0),(6,1,1,0),(8,5,5,0),(10,38,38,0),(12,383,382,1),
                  (14,4700,4685,9),(16,65802,65637,0),(18,1034896,1032945,0),
                  (20,18075179,18049933,1)])
    need(counts=={4192317:1,2156289:4,3733377:4,2160513:1,1849:1})
    print('Eligible leaves through order 20:',sum(t[2]for t in totals))
    print('All listed exceptions admit proper 3-edge-colorings:',dict(counts))
    return counts

if __name__=='__main__':
    triple_checks()
    a,b=read(here/'seed/seed218.txt',218)
    c,d=read(here/'profiles.txt',131)
    need(a[15]==c[25])
    check_table(a,b,218)
    check_table(c,d,131)
    exceptions()
    print('Local tests passed.')
