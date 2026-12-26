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
