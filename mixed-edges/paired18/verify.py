"""Two-sided extension on ordinary subpaths. No dependencies."""
from itertools import product
from pathlib import Path
from functools import lru_cache
def need(x):
    if not x:raise ValueError('failed check')
def subset(m,n):return all(not x&~y for x,y in zip(m,n))
def transpose(m):
    return tuple(sum(1<<i for i,x in enumerate(m)if x>>j&1)for j in range(22))
data=Path(__file__).with_name('seed218.txt').read_text('ascii').splitlines()
A={i:tuple(map(int,s.split()[3:]))for i,s in enumerate(data,1)}
need(len(A)==218 and all(len(m)==22 and all(0<=x<(1<<22)for x in m)for m in A.values()))
G=(3,4,13,15,17,18,19,21,25,37,38,41,57,61,123,215,216)
R={i:A[i]for i in G}
need(all(transpose(m) in R.values()for m in R.values()))
need(transpose(R[25])==R[25])
need(all(m[x]>>y&1 for m in R.values()for x,y in product((0,21),repeat=2)))
B=[17,38,61]
need(all(any(not R[k][0]&~m[0]and not R[k][21]&~m[21]for k in B)for m in R.values()))
print('Compatible saturated pairs and three boundary pairs verified.')
missing=[i for i,m in A.items()if not any(subset(n,m)for n in R.values())]
need(len(missing)==30)
print('Covered',len(A)-len(missing),'of 218, omitting',missing)
states=[(b,d,h)for b in (0,1)for d in range(b,b+3)for h in range(5 if d%3 else 1)]
words=[]
for x in product(range(22),repeat=3):
    (a,d,h),(b,e,k),(c,f,t)=(states[s]for s in x)
    if d==e==f==a+b+c and (not d%3 or (h+k+t==4 and min(h,k,t)==0)):words.append(x)
need(len(words)==74)
q=[sum(1<<j for j,(a,d,h)in enumerate(states)if a==x and d in (1,2))for x in (0,1)]
@lru_cache(None)
def out(x,t):
    return sum(1<<k for k in {k for i,j,k in words if x>>i&1 and q[t]>>j&1})
@lru_cache(None)
def image(x,t):
    y=0
    for j,v in enumerate(R[t]):
        if x>>j&1:y|=v
    return y
def allowed(l,p,r,c):
    x=R[l][c[0]*21]
    for i,k in enumerate(p,1):x=image(out(x,c[i]),k)
    return bool(out(x,c[-2])&R[r][c[-1]*21])
for n in range(3):
    total=0
    for p in product(G,repeat=n):
        if p==(25,25):continue
        for l,r in product(B,repeat=2):
            bad=[c for c in product((0,1),repeat=n+3)if not allowed(l,p,r,c)]
            if not n:need(not bad)
            for a,b in [(0,1),(-1,-2)]:
                need(any(all((c[a]^c[b])!=t for c in bad)for t in (0,1)))
            total+=1
    print('Path vertices',n+1,'boundary and interior combinations verified',total)
    need(allowed(25,(25,)*n,25,(0,)*(n+3)))
print('Uniform row 25 passes all three lengths with zero bits.')
