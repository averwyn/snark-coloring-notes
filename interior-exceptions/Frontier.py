# SPDX-License-Identifier: MIT
"""Check every local word and construct every optimal count pair in sampled chains."""
from pathlib import Path
import re
from itertools import product
from argparse import ArgumentParser
from collections import Counter
from HardFive import make, BLOCK, PORTS
from Exact import sums, read
from Joint import OPEN
from Twisted import expand, old

if not __debug__:
    raise RuntimeError("Use assertions enabled.")

SIDE,E,L = make(8)


def printed_words():
    appendix = Path(__file__).with_name("InteriorExceptions.tex").read_text(encoding="utf8").split("Finite certificates for Theorem")[-1]
    lines = [line.strip().rstrip("\\") for line in appendix.splitlines()]
    lab = next(line for line in lines if line.startswith("&0")).split("&")[1:]
    assert len(lab)==7
    table = dict(zip("ABCDEFG",lab))
    inner = dict(re.findall(r"([A-P])&([01]{13,14})",appendix))
    assert len(inner)==16
    result = []
    for line in lines:
        if re.fullmatch(r"[1-4]&[01]&[01]&[A-G]{10}&[A-P]{8}",line):
            a,b,c,x,y = line.split("&")
            result.append(" ".join([a,b,c]+[table[k] for k in x]+[inner[k] for k in y]))
    return result


def tables():
    words = {}
    lines = Path(__file__).with_name("CoreWords.txt").read_text(encoding="ascii").splitlines()
    assert [line for line in lines if not line.startswith("#")] == printed_words()
    for line in printed_words():
        a,b,c,*rows = line.split()
        a,b,c = map(int,(a,b,c))
        assert len(rows)==18 and (a,b,c) not in words
        w = {}
        for (u,A,B),x in zip(L,rows[:10]):
            assert len(x)==5
            w[u,u+1] = int(x[0])
            for j,v in enumerate(A+B):
                w[v,u+j//2] = int(x[1+j])
        for j,x in enumerate(rows[10:]):
            edges = [(11*j+v,11*j+t) for v,t in BLOCK if (11*j+v,11*j+t)!=OPEN]
            assert len(edges)==len(x)
            w.update(zip(edges,map(int,x)))
        assert set(w)==set(E)-{OPEN}
        s = sums(108,list(w),list(w.values()))
        s[45] += b
        s[53] += c
        assert all(s[x]!=s[y] for x,y in w)
        Z = {i for i in range(108) if s[i]%2!=SIDE[i]}
        assert all(i>=88 or i%11 not in PORTS for i in Z)
        assert not Z & set(OPEN)
        assert sum(i>=88 for i in Z)==a and len(Z)==4-(b^c)
        words[a,b,c] = w
    assert set(words)=={(i,b,c) for b,c in product((0,1),repeat=2) for i in range(1,5-(b^c))}
    for z in product(range(2), repeat=10):
        t = [0]*8
        for f,(u,A,B) in zip(z,L):
            for v in A:
                t[v//11] ^= f
            for v in B:
                t[v//11] ^= 1^f
        assert sum(t[:4])==sum(t[4:])==2
    for m,a,b,c,d in product((0,1),repeat=5):
        if a+b==c+d:
            continue
        h = min(a+b+2-c-d,c+d+2-a-b)
        for p in (0,1):
            wrong = ((m+a+b)%2!=p)+((m+c+d)%2!=p)
            assert h<=wrong
    return words


def chain(p0,w0,f,k,r,words):
    """Splice k modules into f, with exactly r additional changed terminals."""
    p,w = list(p0),dict(w0)
    a,b = f
    assert p[a]==1 and p[b]==0 and f in w
    input_bit = first = w.pop(f)
    delta = r-k
    assert 0<=delta<=2*k+k%2
    for i in range(k):
        change = i < k-(k%2)
        choose = min(2 if change else 3,delta)
        output_bit = input_bit ^ change
        o = len(p)
        w[old.edge(a,o+45)] = input_bit
        w.update({(x+o,y+o):t for (x,y),t in words[1+choose,input_bit,output_bit].items()})
        p.extend(SIDE)
        a = o+53
        delta -= choose
        input_bit = output_bit
    assert delta==0 and input_bit==first
    w[old.edge(a,b)] = first
    return p,w


def verify(p,w,k,r,m=0):
    n = len(p)
    assert n==108*k+240*m+(50 if m else 58)
    s = sums(n,list(w),list(w.values()))
    assert all(s[u]!=s[v] for u,v in w)
    g = [set() for _ in p]
    for u,v in w:
        assert 0<=u<v<n
        g[u].add(v)
        g[v].add(u)
    old.verify_graph(g)
    D = {x for u,v in w if p[u]==p[v] for x in (u,v)}
    assert len(D)==2*(34*m+3+10*k)
    assert all(len(N&D)<=1 for N in g)
    Z = {i for i in range(n) if s[i]%2!=p[i]}
    assert len(Z&D)==13*m+r
    assert len(Z-D)==m+3*k+(k%2)-r
    assert sum(bool(g[v]&D) for v in Z-D)==m
    return (len(Z&D), len(Z-D))


def Q_bases():
    p,E,w = read("Five166.txt")
    Q = { (x-108,y-108):b for (x,y),b in zip(E,w) if x>=108}
    Q[8,13] = 0
    from Exact import solve
    count = 0
    for z in product((0,1),repeat=10):
        if z[6]!=1:
            continue
        p = list(z[:6])
        for b in z[6:]:
            p += [b]*7+[1-b]*6
        if sum(p[i]==p[j] for i,j in Q)==3:
            answer = solve(sorted(Q),p)[1]
            assert answer is not None
            count += 1
            yield p,dict(zip(sorted(Q),answer)),(8,13)
    assert count==5


def base(m):
    if m==0:
        yield from Q_bases()
        return
    g,cuts = old.petersen()
    template = old.r32()
    for q in cuts:
        if q[0]:
            p,w = expand(m,*old.build(m,g,q,template))
            yield p,w,(9,112*m+3)


def run(save):
    words = tables()
    print("14 local words, 1024 ordinary orientations, 20 terminal patterns on both sides checked")
    for m,k in [(0,1),(0,2),(0,5),(1,1),(1,2),(1,3),(2,4),(3,5)]:
        d = Counter()
        for p0,w0,f in base(m):
            for r in range(k,3*k+k%2+1):
                p,w = chain(p0,w0,f,k,r,words)
                if (m,k,r)==(1,1,1) and not d:
                    path = Path(__file__).with_name("Sharp398.txt")
                    data = "# sides "+''.join(map(str,p))+"\n# u v bit\n"
                    data += ''.join(f"{u} {v} {w[u,v]}\n" for u,v in sorted(w))
                    if save:
                        path.write_text(data,encoding="ascii")
                    assert path.read_text(encoding="ascii")==data
                for b in (0,1):
                    d[verify([x^b for x in p],{e:z^b for e,z in w.items()},k,r,m)] += 1
        assert len(d)==2*k+k%2+1 and set(d.values())=={10}
        print("m,k",m,k,"order",len(p),"10 oriented cuts, pairs (terminal,remainder)",sorted(d))


if __name__=="__main__":
    a = ArgumentParser()
    a.add_argument("--write",action="store_true")
    run(a.parse_args().write)
