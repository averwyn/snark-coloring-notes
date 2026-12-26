"""A six-quadruple obstruction to unrestricted pair-product elimination."""
from itertools import product
from pathlib import Path
import sys
keys=(3,4,13,15,17,18,19,21,25,33,35,37,38,41,55,57,61,81,83,84,99,100,123,127,129,215,216)
source=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'induced'/'fullseeds'/'seed218.txt'
rows=source.read_text('ascii').splitlines()
H={i:tuple(map(int,rows[i-1].split()[3:])) for i in keys}
def need(b):
    if not b:raise ValueError('failed certificate')
def has(i,x,y):return bool(H[i][x]>>y&1)
states=[(b,d,h)for b in [0,1]for d in range(b,b+3) for h in range(5 if d%3 else 1)]
def word(i,j,k):
    (a,d,h),(b,e,m),(c,f,n)=map(states.__getitem__,(i,j,k))
    return d==e==f==a+b+c and (d%3==0 or (min(h,m,n)==0 and h+m+n==4))
def adjacent(i,j):
    a,d,h=states[i]
    b,e,m=states[j]
    return a==b and d!=e and (d%3==0 or e%3==0 or h+m>=5)
words=[w for w in product(range(22),repeat=3) if word(*w)]
need(len(words)==74)
def available(x,y):
    return {z for a,b,z in words if has(25,x,a) and has(25,y,b)}
S=[(0,13,15,18),(0,14,4,12),(0,1,2,9)]
X=[(0,8,13,21),(8,0,21,13),(0,1,1,0)]
for a,b,c,d in S+X:
    L,R=available(a,b),available(c,d)
    need(not any(adjacent(i,j) for i in L for j in R))
    print((a,b,c,d),'left',sorted(L),'right',sorted(R))
for i,j in product(keys,repeat=2):
    need(any(has(i,a,b) and has(j,c,d)for a,b,c,d in S))
    need(any(has(i,a,c) and has(j,b,d)for a,b,c,d in X))
print('All 729 ordered products fail for each pairing, using symmetry for the last pairing.')
