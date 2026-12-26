"""Verify the finite witnesses in wiring.md.  Run with python -B verify_wiring.py."""
from itertools import combinations, permutations, product
from pathlib import Path
import re

def check(condition):
    if not condition:
        raise AssertionError("Verification failed")

def paths(*words):
    return [(i, j) for word in words for i, j in zip(word, word[1:])]

left = paths([0,4,2,7,3,8,0], [4,5,3], [2,9,8])
right = paths([21,18,23,22,13,20,21], [18,1,13], [23,19,20])
center = paths([24,25], [24,6,10,12,25], [24,14,17,16,25], [10,15,17], [15,11])
links = [(0,12),(7,6),(9,11),(21,14),(22,16)]
E = sorted(tuple(sorted(e)) for e in left + right + center + links)
V = set(range(26))
ports = (1,19,5,11)
check(len(E) == len(set(E)) == 37 and all(i < j for i,j in E))
check(all(sum(i in e for e in E) == 3 - (i in ports) for i in V))
I = {3,4,6,9,12,13,14,15,16,18,19}
check(len(I)==11 and not I.intersection(ports[2:]) and all(not set(e)<=I for e in E))
text = Path(__file__).with_name("wiring.md").read_text(encoding="utf-8")
rows = re.findall(r"^\| (High|Low) \| ([01]{4}) \| ([01]{37}) \|$",text,re.M)
check(len(rows)==7)
words = {}
for kind, signature, w in rows:
    d = [0]*26
    for (i,j), bit in zip(E,w,strict=True):
        d[i] += int(bit)
        d[j] += int(bit)
    check(all(d[i]!=d[j] for i,j in E))
    check(''.join(str(d[v])for v in ports)==signature)
    S = {i for i in V if d[i] in (0,3)}
    check(len(S)==10+(kind=="High"))
    check(all(any(i in e and S.intersection(e) for e in E) for i in V-S))
    check((kind,signature) not in words)
    words[kind,signature]=d
    print(kind, signature, ''.join(map(str,d)), len(S))
# Enumerate the local host types. A bit 1 denotes a high vertex.
def signature(a, pred, succ):
    bits=(0,0,*succ) if a else (*pred,1,1)
    return ''.join(map(str,bits))
cases=[]
for a,p,q,r,s in product(range(2),repeat=5):
    if a and r and s:
        continue
    key = ("High" if a else "Low",signature(a,(p,q),(r,s)))
    check(key in words)
    cases.append((a,(p,q),(r,s),words[key]))
n=0
for (a,_,succ,d),(b,pred,_,f),outgoing,incoming in product(cases,cases,(0,1),(0,1)):
    if succ[outgoing]==b and pred[incoming]==a:
        check(d[ports[2+outgoing]]!=f[ports[incoming]])
        n+=1
print("Checked all", n, "compatible directed local incidences.")
# Every internal bipartition has loss at least 2+2+1. For equality,
# independently enumerate the minimum side assignments of the three pieces.
def minima(edges, lower):
    vertices = sorted({v for e in edges for v in e})
    for bits in product((0,1),repeat=len(vertices)):
        x = dict(zip(vertices,bits))
        cost = sum(x[i]==x[j] for i,j in edges)
        check(cost>=lower)
        if cost==lower:
            yield x

possible=set()
for l,r,c in product(minima(left,2), minima(right,2), minima(center,1)):
    x=l|r|c
    if all(x[i]!=x[j] for i,j in links):
        sig=''.join(str(x[v]) for v in ports)
        check(sig[2]==sig[3] and sig[2] in sig[:2])
        possible.add(sig)
sides=re.findall(r"^\| ([01]{4}) \| ([01]{26}) \|$",text,re.M)
check(len(sides)==3)
observed=set()
for sig,x in sides:
    check(sum(x[i]==x[j] for i,j in E)==5)
    check(''.join(x[i] for i in ports)==sig)
    observed.add(sig)
    observed.add(''.join(str(1-int(t)) for t in sig))
check(observed==possible and len(possible)==6)
print("All minimum-loss side patterns",sorted(possible))
# The comparison graph H is 3-edge-connected and all its 3-cuts are trivial.
def graph(n,edges):
    g=[set() for _ in range(n)]
    for i,j in edges:
        check(0<=i<n and 0<=j<n and i!=j and j not in g[i])
        g[i].add(j);g[j].add(i)
    return g

def connected(g,start=0,avoid=frozenset()):
    seen={start}
    todo=[start]
    for u in todo:
        for v in g[u]-seen:
            if (min(u,v),max(u,v)) not in avoid:
                seen.add(v);todo.append(v)
    return len(seen)==len(g)

def girth_at_least_five(g):
    for i in range(len(g)):
        seen={i}|g[i]
        for v in g[i]:
            second=g[v]-{i}
            if second & seen:return False
            seen.update(second)
    return True

H=E+[(1,5),(11,19)]
g=graph(26,H)
for size in (1,2,3):
    cuts=0
    for cut in combinations(H,size):
        if not connected(g,avoid=set(cut)):
            check(size==3 and bool(set.intersection(*(set(e) for e in cut))))
            cuts+=1
    check(cuts==(26 if size==3 else 0))
print("H has no cuts of size 1 or 2 and only the 26 singleton cuts of size 3.")
# Check every maximum independent set of the open block. Unless it uses both
# inputs and at least one output, use only the forced equations on adjacent
# unsaturated internal vertices and test their consistency over F_2.
G=graph(26,E)
def large_sets(chosen, live):
    if len(chosen)+len(live)<11:
        return
    if not live:
        yield chosen
        return
    v=max(live,key=lambda u:len(live&G[u]))
    other=live-{v}
    yield from large_sets(chosen|{v},other-G[v])
    yield from large_sets(chosen,other)

def consistent(S):
    rows={}
    for u,v in E:
        if u in S or v in S:
            continue
        if len(G[u])<3 or len(G[v])<3 or G[u]-S!={v} or G[v]-S!={u}:
            continue
        mask=1
        for a in (u,v):
            for w in G[a]&S:
                mask^=1<<(w+1)
        while mask>1:
            pivot=mask.bit_length()-1
            if pivot not in rows:
                rows[pivot]=mask
                break
            mask^=rows[pivot]
        if mask==1:
            return False
    return True
large=list(large_sets(set(),V))
check(large and all(len(x)==11 for x in large))
bad=[s for s in large if not ({1,19}<=s and {5,11}&s)]
check(all(not consistent(s) for s in bad))
print("Maximum sets of one block:",len(large),"; excluded by local equations:",len(bad))
# Extra cross-check: every connected wiring with at most three blocks,
# including loops, digons and pairs of parallel arcs. The part above
# already checks the local witnesses used in the unbounded proof.
def has_even_cycle(k, arcs):
    return any(all((w[i-1],w[i]) in arcs for i in range(len(w)))
               for r in range(2,k+1,2) for w in permutations(range(k),r))
for k in range(1,4):
    count=0
    for permutation in permutations(range(2*k)):
        arcs=[(i//2,j//2)for i,j in enumerate(permutation)]
        und=[set()for _ in range(k)]
        for i,j in arcs:
            und[i].add(j);und[j].add(i)
        if not connected(und):continue
        count+=1
        internal=[(u+26*a,v+26*a)for a in range(k) for u,v in E]
        extra=[(26*(i//2)+ports[2+i%2],26*(j//2)+ports[j%2])
               for i,j in enumerate(permutation)]
        g=graph(26*k,internal+extra)
        check(all(len(e)==3 for e in g) and connected(g) and girth_at_least_five(g))
        # All blocks can be simultaneously minimal iff every interface crosses.
        all_cross = any(all(x[i//2][2+i%2] != x[j//2][j%2] for i,j in enumerate(permutation))
                        for x in product(possible,repeat=k))
        check(all_cross==has_even_cycle(k,arcs))
        if not all_cross:
            check(any(sum(x[i//2][2+i%2]==x[j//2][j%2] for i,j in enumerate(permutation))==1
                      for x in product(possible,repeat=k)))
    print("Connected labeled wirings for",k,"blocks:",count)
