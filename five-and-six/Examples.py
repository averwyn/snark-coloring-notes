# SPDX-License-Identifier: MIT
"""Rebuild the examples, construct weights by trees, and verify the witnesses."""
from collections import Counter
from pathlib import Path
import argparse
from Affine import solve, sums, marked_count
from Six import graph, check, edge
from Cycles import skeleton_test, packing, audit

ROOT=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError("Please run with assertions enabled.")

def build(g,G,H,D):
    p,E,z=g.p,g.E,g.z
    # The reference attachment bit at the U end.
    reference={'E0':0,'E1':1,'E2':1,'F':0}
    flips={'E1','E2','F'}
    active={'E0':(58,6),'E1':(61,29),'A0':(68,55)}
    bits={}
    def give(u,v,c):
        e=edge(u,v)
        assert v in G[u] and bits.setdefault(e,c)==c
    def check_defect():
        return [sum(p[u]+sum(bits[edge(u,v)] for v in G[u]&D) for u in K)%2 for K in H]

    for key,(x,y) in z.items():
        c=p[x]
        t=reference.get(key,0)
        give(x,y,c)
        for u,b in [(x,t),(y,t^1)]:
            for v in G[u]-D:give(u,v,b)
    assert check_defect()==[1,0,0,0,0,0]
    for key in flips:
        for u in z[key]:
            for v in G[u]-D:bits[edge(u,v)]^=1
    assert check_defect()==[0,1,0,1,0,1]
    pins=set()
    for key,(u,target) in active.items():
        x,y=z[key];v=x^y^u
        assert u in (x,y) and target in G[v]-D
        assert bits[edge(v,target)]==p[u]
        bits[edge(x,y)]^=1
        bits[edge(v,target)]^=1
        for a in G[u]-D:
            assert bits[edge(u,a)]==1-p[u]
            assert a not in pins
            pins.add(a)
            for b in G[a]-D:give(a,b,p[u])
    assert check_defect()==[0]*6
    for K in H:
        S=set(K)-pins
        assert len(S)==len(K)-1
        Q=[min(S)]
        parent={Q[0]:None}
        for u in Q:
            for v in sorted(G[u]&S):
                if v not in parent:
                    parent[v]=u
                    Q.append(v)
                elif parent[u]!=v:give(u,v,0)
        assert len(Q)==len(S)
        for u in reversed(Q):
            b=p[u]^ (sum(bits[edge(u,v)] for v in G[u] if v!=parent[u])%2)
            if parent[u]!=None:give(u,parent[u],b)
            else:assert b==0
    assert len(bits)==len(E)
    w=[bits[e] for e in E]
    s=sums(len(p),E,w)
    assert all(s[u]!=s[v] for u,v in E)
    assert [v for v in range(len(p)) if s[v]%2!=p[v]]==[58,61,68]
    r=[x%2 for x in s]
    n,_=solve(E,r)
    assert n==marked_count(E,r)>0
    return w,n

def arc_match(g,cycles):
    # Direct weight and load checks do not rely on how the cycles were found.
    assert len(cycles)==32
    assert Counter(w for w,C in cycles)=={1:20,2:12}
    return audit(g.E,cycles)

def certificate(g,w):
    return ''.join(map(str,g.p))+'\n'+''.join(f"{u} {v} {b}\n" for (u,v),b in zip(g.E,w))

def verify(k,store=False):
    assert k>=0
    g=graph(k)
    assert len(g.p)==120+8*k and sum(g.p)==59+4*k
    G,H,D=check(g)
    assert list(map(len,H))==[6,6,57+8*k,12,12,5]
    w,n=build(g,G,H,D)
    cycles=list(packing())
    assert arc_match(g,cycles)==124
    print("32 odd cycles, total weight 11, 124 covered edges, maximum load 1")
    print("three terminal exceptions 58 61 68, number for these parities",n)
    if k==0:
        for f,t in [('Witness120.txt',certificate(g,w)),
                    ('Packing120.txt',''.join(' '.join(map(str,[u]+C))+'\n' for u,C in cycles))]:
            if store:(ROOT/f).write_text(t,encoding="utf-8")
            else:assert (ROOT/f).read_text(encoding="utf-8")==t
    return g,w

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true',help='regenerate both base certificates')
    parser.add_argument('--extra',type=int,nargs='+',default=[0,1,2,5,11,25])
    args=parser.parse_args()
    skeleton_test()
    print("Petersen skeleton: zero proper three-edge-colorings")
    for k in args.extra:verify(k,args.write)
    print("Construction and verification passed.")
