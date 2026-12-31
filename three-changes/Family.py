# SPDX-License-Identifier: MIT
"""Build the graphs in Theorem 2.  Standard library only."""
from pathlib import Path
from itertools import count
import argparse

def pair(u,v):
    if u==v:
        raise ValueError("loop")
    return (u,v) if u<v else (v,u)

def auxiliary(t):
    """The initial vertex w is 0, its neighbors 1,2,3, and the cycle 4,...,9."""
    assert isinstance(t,int) and t>=0
    p={v:int(v not in (1,2,3)) for v in range(10)}
    edges=set()
    for k in range(3):
        edges.update([pair(0,k+1),pair(k+1,k+4),pair(k+1,k+7)])
    edges.update(pair(k+4,(k+1)%6+4) for k in range(6))
    next_id=count(10)
    for step in range(t+1):
        w=min(x for x in p if p[x]==1)
        old=sorted(a+b-w for a,b in edges if w in (a,b))
        assert len(old)==3
        del p[w]
        for u in old:edges.remove(pair(w,u))
        L,R,a,b,c,d,e=(next(next_id) for _ in range(7))
        p.update({L:0,R:0,a:1,b:1,c:1,d:1,e:1})
        for u,v in [(L,a),(L,b),(L,c),(R,c),(R,d),(R,e),(c,e),(a,e),(b,d)]:
            edges.add(pair(u,v))
        edges.update(pair(u,v) for u,v in zip(old,[a,b,d]))
    names=sorted(p)
    index={v:i for i,v in enumerate(names)}
    return [p[v] for v in names],sorted(pair(index[u],index[v]) for u,v in edges)

def make(t, special=0):
    """Return side bits, a dictionary of edge weights, and the list of ten-vertex pieces."""
    p,edges=auxiliary(t)
    n=len(p)
    chords=[(u,v) for u,v in edges if p[u]==p[v]]
    assert all(p[u]==1 for u,v in chords) and 0<=special<len(chords)
    tree={i:[] for i in range(n)}
    for a,b in edges:
        if p[a]!=p[b]:
            tree[a].append(b);tree[b].append(a)
    assignments={}
    pieces=[]
    for j,(u,v) in enumerate(chords):
        offset=len(p);P=offset+8;R=P+1
        p.extend([0,0,0,0,1,1,1,1,0,0])
        inside=[(0,1),(2,3),(0,4),(2,4),(2,5),(1,5),(1,6),(3,6),(3,7),(0,7),
                (4,8),(5,8),(6,9),(7,9)]
        w=("0000111111"+"0111") if j==special else ("0000011110"+"1010")
        for (a,b),bit in zip(inside,w):
            assignments[pair(offset+a,offset+b)]=int(bit)
        assignments[pair(u,P)]=1
        assignments[pair(v,R)]=int(j!=special)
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

def serialize(t,special=0):
    p,w,_=make(t,special)
    lines=[f"{len(p)} {len(w)} {t} {special}",''.join(map(str,p))]
    lines.extend(f"{a} {b} {w[a,b]}" for a,b in sorted(w))
    return '\n'.join(lines)+'\n'

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("t",type=int)
    parser.add_argument("--piece",type=int,default=0)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    data=serialize(args.t,args.piece)
    if args.output is None:
        print(data,end='')
    else:
        args.output.write_bytes(data.encode("ascii"))
