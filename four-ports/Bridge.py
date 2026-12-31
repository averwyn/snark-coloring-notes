# SPDX-License-Identifier: MIT
"""Boundary inclusions when a bridge separates two nonsingleton pieces."""
from collections import defaultdict, Counter
from itertools import product
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

def halves():
    # Output the ordered contacts at the two old positions and at the bridge.
    # E is K2,3. O is the cube with one vertex deleted.
    yield 'E', [(i,j) for i in range(3) for j in (3,4)],(0,1,2)
    yield 'O', [(i,j+4) for i in range(4) for j in range(3) if i!=j],(0,1,2)
    base=[(i,j+3) for i in range(3) for j in range(3) if i+j!=0]
    for name,x,y,edges in [('A',6,7,base+[(0,6),(6,7),(7,3)]),('B',0,3,base)]:
        leaf=max(max(e) for e in edges)+1
        for at in range(2):
            p=(leaf,y) if at==0 else (y,leaf)
            yield name+str(at),edges+[(x,leaf)],(*p,leaf)

data={name:(edges,positions) for name,edges,positions in halves()}

def allcodes(t,d):
    return [3*t+i for i in range(3) if t+i!=d]

@lru_cache(None)
def internal(name,wire):
    # The last coordinate of a result is the actual sum at the bridge end.
    edges,pos=data[name]
    n=max(max(e) for e in edges)+1
    assert all(pos.count(v)+sum(v in e for e in edges)==3 for v in range(n))
    results=set()
    for assignment in product(range(2),repeat=len(edges)):
        s=[0]*n
        for (u,v),c in zip(edges,assignment):
            s[u]+=c;s[v]+=c
        for a,b in product(range(2),repeat=2):
            d=s.copy()
            for v,c in zip(pos,(a,b,wire)):
                d[v]+=c
            if all(d[i]!=d[j] for i,j in edges):
                results.add((a,b,d[pos[0]],d[pos[1]],d[pos[2]]))
    return results

@lru_cache(None)
def outside(kind,name,wire):
    # R denotes a repeated exterior vertex. M denotes two mates.
    # L denotes mates with a prescribed wire at the first terminal.
    # In L the first terminal's sum is recorded as well.
    out=set()
    for a,b,d,f,g in internal(name,wire):
        for t in (0,1):
            if kind=='R':
                h=a+b+t
                if h not in (d,f):
                    for i in allcodes(t,h):out.add(((i,),g,None))
            else:
                for u,v in product(range(2),repeat=2):
                    x,y=a+t+u,b+t+v
                    if x==d or y==f or x==y:continue
                    for j in allcodes(v,y):
                        if kind=='M':
                            for i in allcodes(u,x):out.add(((i,j),g,None))
                        else:
                            assert kind=='L'
                            out.add(((u,j),g,x))
    return tuple(sorted(out))

def join(k,l,x,y):
    table=set()
    assert (k=='L')==(l=='L')
    for wire in (0,1):
        for a,g,u in outside(k,x,wire):
            for b,h,v in outside(l,y,wire):
                if g==h:continue
                if k=='L':
                    if a[0]==b[0] and u!=v:table.add((a[1],b[1]))
                else:
                    table.add(a+b)
    return table

def check():
    assert len(data)==6
    for k,l in ('MM','MR','RR','LL'):
        sizes=Counter()
        wanted=join(k,l,'E','E')
        for x,y in product(data,repeat=2):
            actual=join(k,l,x,y)
            assert wanted <= actual,(k,l,x,y)
            sizes[len(actual)]+=1
        print(k+l,'reference',len(wanted),'checked',sum(sizes.values()),'range',min(sizes),max(sizes))
    print('all bridge inclusions passed')

if __name__=='__main__':check()

