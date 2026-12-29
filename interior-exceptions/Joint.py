# SPDX-License-Identifier: MIT
"""Insert copies of the opened 108-vertex graph into one join of the contact examples."""
from itertools import product
from pathlib import Path
from collections import Counter
from argparse import ArgumentParser

from HardFive import BLOCK, PORTS, make
from Exact import read, sums, solve, marked_count
from Twisted import expand, old

if not __debug__:
    raise RuntimeError("Use assertions.")
OPEN = (45,53)
CYCLE = (45,50,48,52,46,53,45)


def cut_test():
    _,_,labels = make(8)
    # The seven intact rows can each be rounded to a constant.
    variants = []
    for b in product((0,1),repeat=11):
        loss = sum(b[u]!=b[v] for u,v in BLOCK if (u,v)!=(1,9))
        if b[1]!=b[9] and loss==2:
            odd = {v for v in PORTS if b[v]!=(sum(b[x] for x in PORTS)>=3)}
            if len(odd)==2:
                assert len(odd & {5,8})==len(odd & {6,7})==1
        variants.append((b,loss))
    low = [1000,1000]
    for a in product((0,1),repeat=6):
        rest = tuple(z for x in (0,)+a for z in [x]*11)
        for b,loss in variants:
            s = rest[:44]+b+rest[44:]
            for _,A,B in labels:
                i,j = s[A[0]]+s[A[1]],s[B[0]]+s[B[1]]
                loss += 1+(i==j==1)-((i,j) in ((0,2),(2,0)))
            k = int(b[1]!=b[9])
            low[k] = min(low[k],loss)
    assert low == [10,11]
    print("opened core minima for opposite and equal sides",low)


def block(bit):
    p,E,w = read("Five108.txt")
    assert (p,E)==make(8)[:2]
    d = dict(zip(E,w))
    if d[OPEN]!=bit:
        for u,v in zip(CYCLE,CYCLE[1:]):
            d[old.edge(u,v)] ^= 1
    s = sums(108,list(d),list(d.values()))
    assert all(s[u]!=s[v] for u,v in d)
    assert {v for v in range(108) if s[v]%2!=p[v]}=={91,94,96,98}
    assert d.pop(OPEN)==bit
    return p,d


def build(m,k,q,g,template):
    assert m>=1 and k>=1 and q[0]==1
    p,w = expand(m,*old.build(m,g,q,template))
    # Twisted.expand leaves the initial ring and all four-square pieces
    # before the Petersen expansion, and appends the new twists after it.
    target = 112*m+3
    assert p[9]==1 and p[target]==0
    bit = w.pop((9,target))
    b,E = block(bit)
    tail = 9
    for i in range(k):
        off = len(p)
        p.extend(b)
        w.update({(u+off,v+off):z for (u,v),z in E.items()})
        w[tail,off+45] = bit
        tail = off+53
    w[old.edge(tail,target)] = bit
    return p,w


def check(p,w,m,k):
    n = len(p)
    assert n==240*m+108*k+50 and len(w)*2==n*3
    g = [set() for _ in p]
    for u,v in w:
        assert 0<=u<v<n
        g[u].add(v)
        g[v].add(u)
    old.verify_graph(g)
    M = [(u,v) for u,v in w if p[u]==p[v]]
    D = {v for e in M for v in e}
    assert len(M)==34*m+10*k+3 and len(D)==2*len(M)
    assert all(len(N&D)<=1 for N in g)
    H = set(range(n))-D
    C = {x for x in H if g[x]&D}
    s = sums(n,list(w),list(w.values()))
    assert all(s[u]!=s[v] for u,v in w)
    Z = {i for i,x in enumerate(s) if x%2!=p[i]}
    assert Z&H==Z&C=={12*i+4 for i in range(m)}
    assert len(Z&D)==13*m+4*k
    for i in range(k):
        off = 240*m+50+108*i
        assert {v-off for v in Z if off<=v<off+108}=={91,94,96,98}
    return n,len(M),len(Z&D),len(Z&C)


def run(save):
    cut_test()
    g,Q = old.petersen()
    template = old.r32()
    for m,k in [(1,1),(1,3),(2,1),(2,2),(6,5)]:
        c = Counter()
        for q in Q:
            if not q[0]:
                continue
            p,w = build(m,k,q,g,template)
            if not c and (m,k)==(1,1):
                name = Path(__file__).with_name("Joint398.txt")
                data = "# sides "+''.join(map(str,p))+"\n# u v bit\n"
                data += ''.join(f"{u} {v} {w[u,v]}\n" for u,v in sorted(w))
                if save:
                    name.write_text(data,encoding="ascii")
                assert name.read_text(encoding="ascii")==data
                s = sums(len(p),list(w),list(w.values()))
                r = [x%2 for x in s]
                assert solve(sorted(w),r)[0] == marked_count(sorted(w),r) > 0
                assert solve(sorted(w),p)[0]==0
            for b in (0,1):
                c[check([x^b for x in p],{e:a^b for e,a in w.items()},m,k)] += 1
        assert len(c)==1 and sum(c.values())==10
        print("parameters",m,k,"order, index, observed terminal and contact changes",*next(iter(c)),"oriented cuts",10)


if __name__=="__main__":
    parser = ArgumentParser()
    parser.add_argument("--write",action="store_true")
    run(parser.parse_args().write)
