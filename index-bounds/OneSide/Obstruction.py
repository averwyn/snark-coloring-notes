# SPDX-License-Identifier: MIT
"""Exhaust all terminal choices and all local fillings of four K2,3 pieces."""
from collections import Counter
from itertools import product
from pathlib import Path
from Simultaneous import solve
from TestRank import Sample
import sys

if not __debug__:
    raise SystemExit("Assertions required.")

# Terminal pairs, each meeting contacts from the displayed blocks.
PAIRS=[(1,3,0,2),(3,1,1,3),(2,0,0,2)]


def instance():
    g=Sample()
    ports=[g.single(3,False) for _ in range(4)]
    for row in PAIRS:g.path(0,[ports[i].pop(0) for i in row])
    assert all(not a for a in ports)
    return g


def tables():
    out={}
    for data in product(range(6),repeat=3):
        allowed={}
        for internal in product(range(2),repeat=6):
            x=sum(internal[:3]),sum(internal[3:])
            y=[internal[j]+internal[j+3]+(data[j]&1) for j in range(3)]
            h=[(v&1)+v//2 for v in data]
            if set(x)&set(y) or any(a==b for a,b in zip(y,h)):continue
            allowed.setdefault("free",internal)
            if all(a%2==0 for a in x) and all(b%2==1 for b in y):
                allowed.setdefault("original",internal)
            if all(a%2==1 for a in x) and all(b%2==0 for b in y):
                allowed.setdefault("reversed",internal)
        out[data]=allowed
    return out


def options():
    # Four attachment bits followed by one matching bit.
    for b in product(range(2),repeat=5):
        x=b[0]+b[1]+b[4]
        y=b[2]+b[3]+b[4]
        if x!=y:yield b,(x,x,y,y)


def test():
    sample=instance()
    # For each assignment on the six terminals the four pieces optimize independently.
    def cut_cost(ends):
        cost=sum(ends[i]==ends[i+1] for i in (0,2,4))
        for t in range(0,20,5):
            cost+=min(sum(row[u-t]==(row[v-t] if v<20 else ends[v-20])
                          for u in range(t,t+5) for v in sample.g[u] if u<v)
                      for row in product(range(2),repeat=5))
        return cost
    b=min(cut_cost(ends) for ends in product(range(2),repeat=6))
    assert b==2 and cut_cost((0,)*6)==3
    print("Bipartite index",b,"uncut edges of the displayed cut",3)
    assert solve(sample.g,sample.p) is None
    assert solve(sample.g,[1-x for x in sample.p]) is None
    allowed=tables()
    marks=Counter()
    masks=Counter()
    witness={}
    choices=list(options())
    for steps in product(choices,repeat=3):
        data=[[] for _ in range(4)]
        for ids,(b,sums) in zip(PAIRS,steps):
            for i,z,d in zip(ids,b,sums):data[i].append(z+2*(d-z))
        rows=[allowed[tuple(d)] for d in data]
        masks_here=[m for m in range(16) if all(("reversed" if m>>j&1 else "original") in row for j,row in enumerate(rows))]
        if not all(rows):continue
        marks["free"]+=1
        masks.update(masks_here)
        if masks_here:marks["component-wise"]+=1
        if 0 in masks_here:marks["original"]+=1
        if 15 in masks_here:marks["reversed"]+=1
        modes=["free"]+(["component-wise"] if masks_here else [])
        for mode in modes:
            if mode in witness:continue
            weights={}
            for j,row in enumerate(rows):
                kind="free" if mode=="free" else ("reversed" if masks_here[0]>>j&1 else "original")
                for r,bit in enumerate(row[kind]):
                    weights[5*j+r//3,5*j+2+r%3]=bit
            used=[0]*4
            for j,(ids,(bits,_)) in enumerate(zip(PAIRS,steps)):
                weights[20+2*j,21+2*j]=bits[4]
                for h,(i,bit) in enumerate(zip(ids,bits)):
                    weights[5*i+2+used[i],20+2*j+h//2]=bit
                    used[i]+=1
            assert set(weights)=={(i,v) for i,N in enumerate(sample.g) for v in N if i<v}
            d=[0]*26
            for (x,y),b in weights.items():d[x]+=b;d[y]+=b
            assert all(d[x]!=d[y] for x,y in weights)
            witness[mode]=weights
    print("Choices on each matched pair",len(choices),"tuples after terminal comparisons",len(choices)**3)
    print("Unrestricted",marks["free"],"original",marks["original"],"reversed",marks["reversed"],"component-wise",marks["component-wise"])
    print("Component masks",dict(sorted(masks.items())))
    assert not marks["original"] and not marks["reversed"]
    assert (marks["free"],marks["component-wise"])==(1312,96)
    weights=witness.get("component-wise",witness["free"])
    txt="# u v bit\n"+"".join(f"{a} {b} {z}\n" for (a,b),z in sorted(weights.items()))
    file=Path(__file__).with_name("Witness26.txt")
    if "--write" in sys.argv:file.write_text(txt,encoding="ascii")
    assert file.read_text(encoding="ascii")==txt
    print("Verified all",len(weights),"edges of Witness26.txt")


if __name__=="__main__":test()
