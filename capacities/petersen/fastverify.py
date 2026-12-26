"""Five unrestricted Petersen positions and ten flexible ones. Only Python's standard library."""
from pathlib import Path
from itertools import product, permutations
import sys

def require(t):
    if not t: raise ValueError("Petersen coverage error")

edges=[tuple(map(int,z)) for z in "01 04 05 16 17 23 24 26 35 37 48 59 69 78 89".split()]
states=[(c,d,h) for c in range(2) for d in range(c,c+3)
        for h in (range(5) if d%3 else [0])]
words=[]
for b in product((0,1),repeat=3):
    d=sum(b)
    for h in product(range(5),repeat=3):
        if min(h)==0 and sum(h)==4*(d%3!=0):
            words.append(tuple(states.index((u,d,v)) for u,v in zip(b,h)))
require(len(words)==74)
def prepare(path):
    matrices=[tuple(sum(1<<j for j,(c,d,h) in enumerate(states)
                  if c==x and d!=y and (not(d%3 and y%3) or h+k>=5))
                    for x,y,k in states)]
    for line in path.read_text(encoding="ascii").splitlines():
        tag,_,num,*data=line.split()
        row=tuple(map(int,data))
        require(len(row)==22 and all(0<=v<2**22 for v in row))
        require(sum(v.bit_count() for v in row)==int(num))
        matrices.append(row)
    require(len(matrices)==132)
    for M in matrices:
        require(tuple(sum(((r>>j)&1)<<i for i,r in enumerate(M)) for j in range(22)) in matrices)
    raw=[[sum(1<<k for k,M in enumerate(matrices) if M[i]>>j&1)
             for j in range(22)] for i in range(22)]
    # Weaken direct compatibility for the ten non-designated edges.
    # At a mixed-mixed edge the endpoint using its minority bit needs
    # capacity at least three. This is invariant under edge reversal.
    relation=[]
    for i,(x,y,z) in enumerate(states):
        row=0
        for j,(c,d,h) in enumerate(states):
            if raw[i][j]&1 and (not (y%3 and d%3) or (z if y==2-x else h)>=3):
                row|=1<<j
        relation.append(row)
    require(sum(r.bit_count() for r in relation)==68)
    eligible=[i for i,M in enumerate(matrices) if all(a&~b==0 for a,b in zip(relation,M))]
    require(0 in eligible and len(eligible)==36)
    print("Listed profiles covering the weak direct relation",eligible[1:])
    return raw,relation
def automorphisms():
    pairs=[frozenset(map(int,s)) for s in "12 34 13 24 45 35 25 15 23 14".split()]
    for p in permutations(range(1,6)):
        h=[pairs.index(frozenset(p[i-1] for i in x)) for x in pairs]
        yield tuple(edges.index(tuple(sorted((h[a],h[b])))) for a,b in edges)
def bits(mask):
    while mask:
        a=mask&-mask
        yield a.bit_length()-1
        mask-=a
def minimal(seq):
    out=[]
    for q in sorted(set(seq),key=int.bit_count):
        if all(r&~q for r in out):
            out.append(q)
    return out
def rectangle_cover(sets,choices):
    L=len(sets[0])
    K=len(sets)
    masks=[]
    for i in range(L):
        rows=[sum(1<<j for j,r in enumerate(sets) if r[i]>>t&1) for t in choices]
        masks.append(minimal(rows))

    masks.sort(key=len)
    # Cover the last two dimensions with a single large integer per
    # template. The (a,b) coordinate is stored at a*ny+b.
    nx,ny=len(masks[3]),len(masks[4])
    target=(1<<(nx*ny))-1
    rectangles=[]
    for i in range(K):
        row=sum(1<<j for j,v in enumerate(masks[4]) if v>>i&1)
        rectangles.append(sum(row<<(ny*j) for j,v in enumerate(masks[3]) if v>>i&1))
    visited=set()
    for a in masks[0]:
        for b in masks[1]:
            pref=a&b
            for c in masks[2]:
                alive=pref&c
                if alive in visited:continue
                visited.add(alive)
                grid=0
                while alive and grid!=target:
                    l=alive&-alive
                    grid|=rectangles[l.bit_length()-1]
                    alive-=l
                require(grid==target)
    return len(visited)
def run(path,vectors,count=5):
    masks,relation=prepare(path)
    group=list(automorphisms())
    slots=[[i for i,e in enumerate(edges) if v in e] for v in range(10)]
    by={}
    for line in vectors.read_text("ascii").splitlines():
        m,*r=map(int,line.split())
        require(0<=m<2**15 and m.bit_count()==count)
        require(len(r)==10 and all(0<=x<74 for x in r))
        box=[]
        for i,(a,b) in enumerate(edges):
            s=words[r[a]][slots[a].index(i)]
            t=words[r[b]][slots[b].index(i)]
            possible=masks[s][t]
            if m>>i&1:box.append(possible)
            else:require(relation[s]>>t&1)
        by.setdefault(m,[]).append(box)
    found=set()
    templates=states=0
    for m,rects in by.items():
        orb={sum(1<<g[i] for i in bits(m)) for g in group}
        require(not found&orb)
        found|=orb
        templates+=len(rects)
        states+=rectangle_cover(rects,range(132))
    require(found=={m for m in range(2**15) if m.bit_count()==count})
    print("Verified",len(by),"orbits,",len(found),"edge sets,",templates,"templates,",states,"distinct prefix masks.")
if __name__=="__main__":
    p=Path(__file__).resolve().parent
    run(Path(sys.argv[1]) if len(sys.argv)>1 else p/"profiles.txt",
        p/"wide.txt")
