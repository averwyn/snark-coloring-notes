# SPDX-License-Identifier: MIT
"""Tests and explicit examples for FlowCriterion.tex. Python 3.10+."""
import argparse
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random
from family import audit,build,petersen_check
from flow import color,flow_test,parts,validate

if not __debug__:
    raise SystemExit("Assertions required")

def direct(trees,special):
    """Check every nonempty center set and its outgoing incidence count."""
    for m in range(1,1<<len(trees)):
        need=9
        N=set()
        for j,(bip,lst) in enumerate(trees):
            if m>>j&1:
                N.update(s for v,s in lst)
                need+=8*(len(bip)-1)
        w=sum(s in N for j,(_,lst) in enumerate(trees) if not m>>j&1 for v,s in lst)
        if len(N&special)+4*w<need:return False
    return True

def network_tests():
    rng=Random(25)
    cases=0
    passes=0
    for j in range(1,10):
        for _ in range(70):
            t=[]
            cells=[]
            for i in range(j):
                a=rng.choice([1,1,1,1,1,1,3,5])
                t.append((range(a),[]))
                cells.extend([i]*(a+2))
            rng.shuffle(cells)
            S=set()
            marks=set()
            while cells:
                size=min(len(cells),rng.choice([1,2,2,2,3]))
                s=len(S)
                S.add(s)
                if size<3:marks.add(s)
                for k in range(size):t[cells.pop()][1].append((None,s))
            ok=flow_test(t,S,marks)
            assert ok==direct(t,marks)
            cases+=1;passes+=int(ok)
    assert 0<passes<cases
    print('Network tests',cases,'including',passes,'positive and',cases-passes,'negative cases')

def disconnected(G,trees,pairs):
    # Choose X as ordinary vertices, path leaves and pair ends.
    # Every other vertex belongs to Y.
    X={v for t,_ in trees+pairs for v in t if sum(w in t for w in G[v])!=2}
    D=set(); mx=my=0
    for v in range(len(G)):
        for w in G[v]:
            if v<w and ((v in X)==(w in X)):
                assert v not in D and w not in D
                D.update([v,w])
                mx+=v in X;my+=v not in X
    H=set(range(len(G)))-D
    assert min(sum(v in H for v in G[x]) for x in H)>=2
    count=0
    while H:
        count+=1
        queue=[H.pop()]
        for v in queue:
            for w in G[v]:
                if w in H:H.remove(w);queue.append(w)
    return mx,my,count

def trial(t,output=None):
    n=10+2*t
    G,S,U,W=build(t)
    audit(G,S,U,W)
    assert len(G)==140*n and len(S)==64*n
    trees,pairs,special=parts(G,S)
    assert special==S and len(pairs)==16*n
    assert Counter(len(q) for q,_ in trees)=={3:n,1:41*n}
    mx,my,h=disconnected(G,trees,pairs)
    assert (mx,my)==(16*n,n) and h>=1+n//2
    weights=color(G,S)
    assert weights is not None
    hist=validate(G,S,weights)
    print(t,n,len(G),len(weights),len(S),mx,my,h,*hist)
    if output:
        file=Path(output)
        file.write_text('# order '+str(len(G))+'\n# independent set '+' '.join(map(str,sorted(S)))+
                        '\n# edges u v bit\n'+''.join(f'{u} {v} {c}\n' for (u,v),c in sorted(weights.items())),
                        encoding='ascii')
        print('Saved',file.name)

def readback(file):
    rows=Path(file).read_text(encoding='ascii').splitlines()
    n=int(rows[0].split()[-1])
    S=set(map(int,rows[1].split()[3:]))
    E=[tuple(map(int,l.split())) for l in rows[3:]]
    assert len(E)==3*n//2 and len({(u,v) for u,v,c in E})==len(E)
    d=[0]*n
    a=[set() for _ in d]
    for u,v,b in E:
        assert 0<=u<v<n and b in (0,1)
        a[u].add(v);a[v].add(u)
        d[u]+=b;d[v]+=b
    assert all(len(L)==3 for L in a)
    assert all(d[u]!=d[v] and not(a[u]&a[v]) for u,v,b in E)
    assert S=={i for i,v in enumerate(d) if v in (0,3)}
    assert n%140==0 and n>=1400 and (n//140)%2==0
    G,expected,groups,cycles=build((n//140-10)//2)
    assert a==G and S==expected
    audit(a,S,groups,cycles)
    print('Checked all',len(E),'edges from',Path(file).name)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--t',nargs='+',type=int,default=[0,1,3,5])
    p.add_argument('--write',help="write a witness for the first requested t")
    p.add_argument('--read',help="check a saved witness")
    args=p.parse_args()
    if args.read:
        readback(args.read)
    else:
        petersen_check()
        network_tests()
        print('t base order edges saturated uncut_X uncut_Y remainder_components degree0 degree1 degree2 degree3')
        for j,t in enumerate(args.t):
            assert t>=0
            trial(t,args.write if j==0 else None)
        if args.write:readback(args.write)
        print('All checks passed.')
