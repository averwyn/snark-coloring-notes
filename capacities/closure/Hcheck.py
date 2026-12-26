"""Optional direct edge-bit check of the 20-vertex piece, using only Python."""
from itertools import product
from collections import Counter
from pathlib import Path

def require(ok):
    if not ok:raise ValueError("20-vertex check failed")

s=Path(__file__).with_name('extra.txt').read_text('ascii').strip()
n=ord(s[0])-63
require(n==20 and len(s)==33)
adj=[set() for _ in range(n)]
idx=0
for v in range(n):
    for u in range(v):
        if (ord(s[1+idx//6])-63)&(32>>(idx%6)):
            adj[u].add(v)
            adj[v].add(u)
        idx+=1
require([len(x) for x in adj]==[2,2]+[3]*(n-2))
order=[]
while len(order)<n:
    j=max(set(range(n))-set(order),key=lambda v:(len(adj[v]&set(order)),-v))
    order.append(j)
d={}
words={}
table=Counter()
def visit(i):
    if i<n:
        x=order[i]
        for b in product((0,1),repeat=3):
            word=dict(zip(sorted(adj[x]|({-1} if x<2 else set())),b))
            if x==0 and word[-1]:continue
            if any(sum(b)==d[y] or word[y]!=words[y][x] for y in adj[x] if y in d):continue
            d[x]=sum(b)
            words[x]=word
            visit(i+1)
            del d[x],words[x]
        return
    mixed={x for x in d if d[x] in (1,2)}
    comps={}
    for x in mixed:
        if x in comps:continue
        seen={x}
        q=[x]
        count=0
        for y in q:
            z=adj[y]&mixed
            if len(z)>2:return
            count+=len(z)
            for v in z-seen:
                q.append(v)
                seen.add(v)
        if count!=2*len(seen)-2 or len(seen)>5:return
        for v in seen:comps[v]=seen
    def token(x):
        t=5 if x in mixed and len(adj[x]&mixed)==2 else len(comps.get(x,()))
        return f'{words[x][-1]}{d[x]}{t}'
    table[token(0)+('-' if 1 in comps.get(0,()) else '/')+token(1)]+=1
visit(0)
require(table=={'000/000':16,'000/130':16,'012/012':30,'012/022':8,'022/012':8})
print('Normalized H assignments',sum(table.values()),sorted(table.items()))
