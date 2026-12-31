# SPDX-License-Identifier: MIT
"""Build the graphs in Theorem 2.  Standard library only."""
from pathlib import Path
from itertools import count
import argparse

def pair(u,v):
    if u==v:
        raise ValueError("loop")
    return (u,v) if u<v else (v,u)

def auxiliary(k,l):
    """Outer 5-cycle and inner pentagram. Expand k vertices on side 1 and l on side 0."""
    assert all(type(x)==int and x>=0 for x in (k,l))
    p={v:int(1<=v<=5) for v in range(10)}
    edges={pair(i,(i+1)%5) for i in range(5)}
    edges.update(pair(i,i+5) for i in range(5))
    edges.update(pair(5+i,5+(i+2)%5) for i in range(5))
    next_id=count(10)
    for side in [1]*k+[0]*l:
        w=min(x for x in p if p[x]==side)
        old=sorted(a+b-w for a,b in edges if w in (a,b))
        assert len(old)==3
        del p[w]
        for u in old:edges.remove(pair(w,u))
        L,R,a,b,c,d,e=(next(next_id) for _ in range(7))
        p.update({L:1-side,R:1-side,a:side,b:side,c:side,d:side,e:side})
        for u,v in [(L,a),(L,b),(L,c),(R,c),(R,d),(R,e),(c,e),(a,e),(b,d)]:
            edges.add(pair(u,v))
        edges.update(pair(u,v) for u,v in zip(old,[a,b,d]))
    names=sorted(p)
    index={v:i for i,v in enumerate(names)}
    return [p[v] for v in names],sorted(pair(index[u],index[v]) for u,v in edges)

def make(k,l, special=0):
    """Return side bits, a dictionary of edge weights, and the list of ten-vertex pieces."""
    p,edges=auxiliary(k,l)
    n=len(p)
    chords=[(u,v) for u,v in edges if p[u]==p[v]]
    assert len(chords)==6+3*k+3*l and 0<=special<len(chords)
    tree={i:[] for i in range(n)}
    for a,b in edges:
        if p[a]!=p[b]:
            tree[a].append(b);tree[b].append(a)
    assignments={}
    pieces=[]
    for j,(u,v) in enumerate(chords):
        offset=len(p);P=offset+8;R=P+1
        flip=1-p[u]
        p.extend(i^flip for i in [0,0,0,0,1,1,1,1,0,0])
        inside=[(0,1),(2,3),(0,4),(2,4),(2,5),(1,5),(1,6),(3,6),(3,7),(0,7),
                (4,8),(5,8),(6,9),(7,9)]
        w=("0000111111"+"0111") if j==special else ("0000011110"+"1010")
        for (a,b),bit in zip(inside,w):
            assignments[pair(offset+a,offset+b)]=int(bit)^flip
        assignments[pair(u,P)]=1^flip
        assignments[pair(v,R)]=int(j!=special)^flip
        pieces.append((offset,u,v))
    # Solve the remaining tree from its leaves.
    need=p[:n]
    for (a,b),w in assignments.items():
        if a<n:need[a]^=w
        if b<n:need[b]^=w
    parents={0:0}; order=[0]
    for a in order:
        for b in tree[a]:
            if b not in parents:
                parents[b]=a;order.append(b)
    assert len(order)==n and sum(map(len,tree.values()))==2*n-2
    for b in reversed(order[1:]):
        a=parents[b]
        assignments[pair(a,b)]=need[b]
        need[a]^=need[b]
    assert need[0]==0
    return p,assignments,pieces

def serialize(k,l,special=0):
    p,w,_=make(k,l,special)
    lines=[f"{len(p)} {len(w)} {k} {l} {special}",''.join(map(str,p))]
    lines.extend(f"{a} {b} {w[a,b]}" for a,b in sorted(w))
    return '\n'.join(lines)+'\n'

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("k",type=int)
    parser.add_argument("l",type=int)
    parser.add_argument("--piece",type=int,default=0)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    data=serialize(args.k,args.l,args.piece)
    if args.output is None:
        print(data,end='')
    else:
        args.output.write_bytes(data.encode("ascii"))
