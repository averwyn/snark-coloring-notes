# SPDX-License-Identifier: MIT
"""Independent checks for OneSide.md. No imports from CheckLeaf.py.

Optional argument: path of the manuscript to read the displayed witnesses.
Without that argument the witnesses below are used. Python 3.10 or later.
"""
from itertools import permutations, product
from pathlib import Path
from collections import Counter
import re
import sys

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

BASE = "02 13 04 14 15 25 26 36 07 38 59".split()


def boundary(a,b):
    edges = BASE + ["79"]*a + ["89"]*b
    # Recover outgoing positions using cubicity rather than a formula.
    degree = Counter("".join(edges))
    ports = "".join(str(v)*(3-degree[str(v)]) for v in range(10))
    assert set(ports) <= set("46789") and ports[:2]=="46"
    return edges,ports


def patterns(a,b):
    edges, ports = boundary(a,b)
    # All assignments of internal edges in parallel. Each bit in a Python
    # integer represents one complete internal edge assignment.
    length = 1 << len(edges)
    all_flags = (1 << length) - 1
    column = [all_flags//((1 << (1 << i))+1) for i in range(len(edges))]
    incoming = {str(v):[] for v in range(10)}
    for edge, vector in zip(edges,column):
        for v in edge:
            incoming[v].append(vector)
    answer=set()
    for choice in product((0,1),repeat=len(ports)):
        words={v:list(q) for v,q in incoming.items()}
        for v,c in zip(ports,choice):
            words[v].append(all_flags*c)
        # low,high bits of every sum over all internal realizations.
        lo,hi={},{}
        for v,(r,s,t) in words.items():
            lo[v]=r^s^t
            hi[v]=(r&s)|(r&t)|(s&t)
        valid=all_flags
        for v in set(ports):
            valid &= lo[v] if v!="9" else ~lo[v]
        for v,w in edges:
            valid &= (lo[v]^lo[w]) | (hi[v]^hi[w])
        if valid:
            answer.add(choice)
    return answer


def prufer_trees(n):
    # Vertices 7,8,9 each have degree two, so each appears exactly once
    # in the Prufer word. The other n-2 symbols are chamber names.
    chamber = tuple(range(n))
    nodes = chamber + (7,8,9)
    for sites in permutations(range(n+1),3):
        for rest in product(chamber,repeat=n-2):
            idx=iter(rest)
            word=[7+sites.index(j) if j in sites else next(idx) for j in range(n+1)]
            live=set(nodes)
            adj={v:set() for v in nodes}
            for i,b in enumerate(word):
                a=min(live.difference(word[i:]))
                adj[a].add(b)
                adj[b].add(a)
                live.remove(a)
            a,b=live
            adj[a].add(b)
            adj[b].add(a)
            yield adj


def path(g,s,t,previous=None):
    if s==t:
        return [s]
    for v in g[s]:
        if v!=previous:
            r=path(g,v,t,s)
            if r is not None:
                return [s]+r
    return None


def topologies(a,b):
    n=4-a-b
    accepted=set()
    for g in prufer_trees(n):
        if (7 in g[9])!=a or (8 in g[9])!=b or 7 in g[8]:
            continue
        if any(any(y<n for y in g[x]) for x in range(n)):
            continue
        if 9 not in path(g,0,1) or 7 in path(g,9,1) or 8 in path(g,9,0):
            continue
        orders=[list(permutations([x for x in g[v] if x<n])) for v in (7,8,9)]
        for u,v,w in product(*orders):
            key=(0,1)+u+v+w
            assert key not in accepted
            accepted.add(key)
    return accepted


def demand(bits,targets):
    assert len(bits)==len(targets)
    val=0
    for z,i in zip(bits,targets):
        val^=z<<i
    return val


def local(edges,ports,bits,expected=None):
    assert len(bits)==len(edges)+len(ports)
    sums=Counter()
    for x,b in zip(list(edges)+list(ports),bits):
        if int(b):
            sums.update(x)
    assert all(sums[u]!=sums[v] for u,v in edges)
    if expected is not None:
        assert [sums[str(i)] for i in range(len(expected))]==list(map(int,expected))
    return sums


def sources(manuscript=None):
    if manuscript is None:
        return [
            ("00","00, 11, 11, 11","0111"),
            ("11","11, 10, 11, 01","0010"),
            ("00","11, 00, 11","101"),
            ("11","01, 11, 10","000")
        ],[("10100101110","3022111"),("01101001110","2203111"),("11011110110","2332121")],"00001110101100011"
    text=Path(manuscript).read_text(encoding="utf-8")
    m=re.findall(r"^\| II? \| ([01]{2}) \| ([01, ]+) \| ([01]+) \|$", text, re.M)
    t=re.findall(r"^\| [^|]*=0[^|]* \| ([01]{11}) \| ([0123]{7}) \|$", text,re.M)
    s=re.findall(r"([01]{13})\\ ([01]{4})",text)
    assert len(m)==4 and len(t)==3 and len(s)==1
    return m,t,"".join(s[0])


def verify(manuscript=None):
    modes,rules,special=sources(manuscript)
    for i,(pairs,leaves,out) in enumerate(modes):
        edges=["02","13"]
        extra=""
        for j,bits in enumerate(leaves.split(", ")):
            edges += [str(j)+str(4+j),str((j+1)%4)+str(4+j)]
            extra+=bits
        cyclic=i<2
        if not cyclic:
            out+="11"
        d=local(edges,"4567" if cyclic else "45603", pairs+extra+out)
        changed={x for x in range(8 if cyclic else 7) if d[str(x)]%2 != (x>=4)}
        assert changed==({0,1,4} if cyclic else {1,2,5})
        if not cyclic:
            assert d["0"]==2==d["3"]
        center=0 if cyclic else 1
        assert out[center]=="0"
        assert d[str(4+center)]==2*(i%2)
        if i%2==0:
            assert all(out[z]=="1" for z in range(4 if cyclic else 3) if z!=center)

    expected={(0,0):(51,240),(0,1):(25,6),(1,0):(25,6),(1,1):(10,1)}
    checked=0
    for (a,b),counts in expected.items():
        edges,ports=boundary(a,b)
        table=patterns(a,b)
        trees=topologies(a,b)
        assert (len(table),len(trees))==counts
        common=set()
        for u,v,w in product((0,1),repeat=3):
            if (a and u!=w) or (b and v!=w) or min(u,v,w):
                continue
            q=dict(zip("46789",(0,0,u,v,w)))
            ext=tuple(q[i] for i in ports)
            common.add(ext)
            for i,t in enumerate((u,v,w)):
                if t:
                    continue
                word,head=rules[i]
                prescribed=word+str(w)*(a+b)+"".join(map(str,ext))
                local(edges,ports,prescribed,head+str(1+2*u)+str(1+2*v)+str(2*w))
                checked+=1
        n=4-a-b
        even={z for z in range(1<<n) if z.bit_count()%2==0}
        for ids in trees:
            # The missing vector of the three-row construction is the
            # degree-parity vector of the suppressed tree.
            all_ones=demand([0,0]+[1]*(len(ports)-2),ids)
            assert {demand(bits,ids) for bits in common}==even-{all_ones}
            assert {demand(bits,ids) for bits in table} & even == even - {all_ones}
            if a and b:
                assert all_ones==3
        print("Adjacencies",a,b,"patterns",len(table),"trees",len(trees))
    edges,ports=boundary(1,1)
    d=local(edges,ports,special,"1120031312")
    assert special[-4:]=="0011" and ports=="4678"
    print("Checked",checked,"uses of the eleven-bit rows and all other witnesses.")


if __name__=="__main__":
    verify(*sys.argv[1:])
