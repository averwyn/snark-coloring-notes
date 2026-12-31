# SPDX-License-Identifier: MIT
"""Independent checker of the four short proof trees for request 012.

Labels 0,1,2 are the three old positions, with zero input and forbidden
sums 0,1,2. They are leaves here, not cubic vertices. Every other label
is an explicit vertex. Each word is (exterior labels, sum of sides mod 2).
The certificate supplies only an incidence assignment and flip bits.
"""
import json
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path


def state(side, edges, pieces):
    side, edges = list(side), list(map(tuple, edges))
    words = []
    for W, s in pieces:
        if len(W)<3 or (sum(side[v] for v in W)*2-len(W))%3:
            return None
        if len(W)==3:
            if len(set(W))<3 or sum(v<3 for v in W)>1 or s!=1-side[W[0]]:
                return None
            for v in W:
                edges.append((v,len(side)))
            side.append(s)
        else:
            words.append((tuple(sorted(W)),s))
    return tuple(side),tuple(sorted(edges)),tuple(sorted(words))


def small_cut(g):
    """Test unions of whole hidden pieces and explicit vertices.

    The stubs stay outside. A single whole hidden piece of length >=4
    cannot be a singleton. Subsets of size one need no check.
    """
    p,E,W = g
    if not W:
        return False
    last = len(p)+len(W)
    ends = list(E)+[(b,len(p)+j) for j,(L,_) in enumerate(W) for b in L]
    V = range(3,last)
    for k in range(2,len(V)):
        for A in combinations(V,k):
            S=set(A)
            size=0
            for x,y in ends:
                size += (x in S) != (y in S)
                if size>3:
                    break
            if size<=3:
                return True
    return False


def diagrams():
    # u=x, v=z have labels 3,4. j has label 5 and p_i have 6,7,8.
    # Extra isolated vertices or the three leaves of the star start at 9.
    graphs = {}
    for r in (1,2,3):
        possible = [a for a in combinations((3,4,6,7,8), 3-(r==3))
                    if 3 not in a or 4 not in a]
        for rows in product(possible,repeat=r):
            deg=Counter(v for row in rows for v in row)
            if max(deg.values())>2:
                continue
            if r==3:
                if deg[4]%2:  # 3+deg[4] must be odd
                    continue
            elif deg[4]==0:  # a lone contact with a zero is necessary
                continue
            def rename(P):
                return tuple(sorted(tuple(sorted(v if v<6 else P[v-6] for v in t))
                                    for t in rows))
            key=min(rename(P) for P in permutations((6,7,8)))
            if key in graphs:
                continue
            p=(0,0,0,1,1,0,1,1,1)+(0,)*r+(1,)*(r==3)
            E=[(0,3),(2,4),(5,6),(5,7),(5,8)]
            for a,row in enumerate(key,9):
                E.extend((v,a) for v in row)
                if r==3:
                    E.append((a,12))
            occ=Counter(x for edge in E for x in edge)
            L=[v for v in range(len(p)) for _ in range((1 if v<3 else 3)-occ[v])]
            g=state(p,E,[(L,sum(p)%2)])
            if g and not small_cut(g):
                graphs[key]=g
    return graphs


def verify(g, word):
    p,E,W=g
    assert p[:3]==(0,0,0) and set(p)<={0,1} and len(set(E))==len(E)
    length=len(E)+sum(len(L) for L,s in W)+len(W)
    assert len(word)==length and set(word)<={"0","1"}
    data=iter(map(int,word))
    deg=Counter()
    h=[0]*len(p)
    for u,v in E:
        assert 0<=u<v<len(p) and p[u]!=p[v]
        b=next(data)
        for a in (u,v):
            h[a]+=b
            deg[a]+=1
    inputs=[]
    for L,s in W:
        assert len(L)>=4 and s in (0,1)
        c=[next(data) for _ in L]
        inputs.append(c)
        for u,b in zip(L,c):
            deg[u]+=1
            h[u]+=b
    assert all(deg[u]==(1 if u<3 else 3) for u in range(len(p)))
    assert h[:3]==[0,0,0]
    h[:3]=[0,1,2]
    assert all(h[u]!=h[v] for u,v in E)
    pins=[]
    for j,(L,s) in enumerate(W):
        f=next(data)
        assert (s+f*len(L)+sum(inputs[j]))%2==0
        for i,u in enumerate(L):
            c=inputs[j][i]
            target=1-p[u] if f==0 else p[u]
            if h[u]%2==target:
                assert any((c+2*a)%2==target and c+2*a!=h[u] for a in (0,1))
                pins.append((j,i))
    assert len(pins)<=1
    return pins


def refinements(g,j,i):
    p,E,W=g
    L,s=W[j]
    u=L[i]
    other=L[:i]+L[i+1:]
    a=len(p)
    P=p+(1-p[u],)
    F=E+((u,a),)
    keep=W[:j]+W[j+1:]
    total=s^P[a]
    out=set()

    def add(edges,pieces):
        h=state(P,edges,keep+pieces)
        if h and h not in out and not small_cut(h):
            out.add(h)

    # The pinned contact has another exit.
    for k,v in enumerate(other):
        if v!=u and p[v]==p[u]:
            add(F+((v,a),),((other[:k]+other[k+1:]+(a,),total),))
    # Deleting the pinned contact separates its piece. Label the two
    # components in order of size and then lexicographically.
    for bits in product((0,1),repeat=len(other)):
        A=tuple(v for v,b in zip(other,bits) if b)
        B=tuple(v for v,b in zip(other,bits) if not b)
        if (len(A),A)>(len(B),B):
            A,B=B,A
        for sigma in (0,1):
            add(F,((A+(a,),sigma),(B+(a,),total^sigma)))
    return out


def check_trees():
    cases=diagrams()
    assert len(cases)==4
    data=json.loads(Path(__file__).with_name("Plans.json").read_text())
    table={state(p,e,w):word for p,e,w,word in data}
    assert None not in table and len(table)==len(data)
    seen=set()

    def check(g):
        if g in seen:
            return 0
        count=1
        for j,i in verify(g,table[g]):
            for h in refinements(g,j,i):
                assert len(h[0])>len(g[0])
                count+=check(h)
        seen.add(g)
        return count

    for key,g in sorted(cases.items()):
        print("diagram", key, "states", check(g))
    assert len(seen)==36 and set(table)==seen
    print(len(seen), "incidence plans verified")

