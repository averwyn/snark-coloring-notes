# SPDX-License-Identifier: MIT
"""Explicit local rule, a matching construction, and an obstruction on 13 vertices."""
from itertools import product
from random import Random
from collections import Counter
from Exact import read, sums

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

STATE = ((0,0),(0,1),(0,2),(1,1),(1,2),(1,3))
PORTS = (0,5,6,7,8)
J = sorted((u,v) for v,N in enumerate(((1,3),(1,4),(2,3),(2,4),(0,1,2),(0,3,4)),5)
           for u in N)


def local(A):
    assert A[0] in (1,2,4,5) and set(A[1:]) <= {1,3,4} and A[1:].count(1) <= 1
    w = {e:0 for e in J}
    for e in w:
        if 5 <= e[1] <= 8:
            w[e] = STATE[A[e[1]-4]][0]
    if A[0] in (1,2):
        if 1 in A[1:] or 4 in A[1:]:
            t = 1 if 1 in A[1:] else 4
            y = 5 + A[1:].index(t)
            for u,v in J:
                if v == y:
                    w[u,y] = 0
                    w[u,9 if u in (1,2) else 10] = 1
        elif A[0] == 1:
            w[0,9] = w[0,10] = 1
        else:
            ones = {(0,10),(3,10),(3,5),(3,7),(1,6),(2,8),(4,8)}
            w = {e:int(e in ones) for e in J}
    s = sums(11,J,[w[e] for e in J])
    for u,t in zip(PORTS,A):
        s[u] += STATE[t][0]
        assert s[u] != STATE[t][1]
    assert all(s[u] != s[v] for u,v in J)
    return w


def lists():
    cases = set()
    for a in (1,2,4,5):
        for b in product((1,3,4),repeat=4):
            if b.count(1) <= 1:
                cases.add((a,)+b)
                local((a,)+b)
    assert len(cases) == 192
    # Independent minima over all 2^14 fillings. The five contacts are independent.
    best = {}
    for w in product(range(2),repeat=len(J)):
        s = sums(11,J,w)
        if any(s[u]==s[v] for u,v in J if u not in PORTS and v not in PORTS):
            continue
        cand = []
        for i,v in enumerate(PORTS):
            blocked = {s[x+y-v] for x,y in J if v in (x,y)}
            choices = (1,2,4,5) if i==0 else (1,3,4)
            cand.append([j for j in choices if s[v]+STATE[j][0] not in blocked|{STATE[j][1]}])
        for A in product(*cand):
            if A not in cases:
                continue
            r = s[:]
            for u,t in zip(PORTS,A):
                r[u] += STATE[t][0]
            cnt = sum((v>=5) != (z%2) for v,z in enumerate(r))
            best[A] = min(cnt,best.get(A,12))
    assert set(best) == cases
    hist = Counter(v for A,v in best.items() if A[0] != 5)
    assert hist == {0:31,1:80,6:32,10:1}
    print("J lists",len(cases),"minimum deviations on 144 basic lists",sorted(hist.items()))


def choose(labels):
    # Groups are the singleton x or the four other contacts in a copy.
    holder = {}
    chosen = {}
    def augment(t,seen):
        for u in labels[t]:
            k = u//11, (u%11 == 0)
            if k in seen:
                continue
            seen.add(k)
            if k not in holder or augment(holder[k],seen):
                holder[k] = t
                chosen[t] = u
                return True
        return False
    for t in range(len(labels)):
        assert augment(t,set())
    assert len(holder) == len(labels)
    return chosen


def assemble(signs,labels):
    """Rows are numbered in blocks of eleven. Give each label its four contacts in pairs."""
    assert sorted(v for L in labels for v in L) == [11*i+x for i in range(len(signs)) for x in PORTS]
    selected = choose(labels)
    n = 11*len(signs)
    state, w = {}, {}
    for j,L in enumerate(labels):
        assert len(L) == 4
        side = {signs[v//11] ^ int(v%11!=0) for v in L}
        assert len(side)==1
        c = side.pop() ^ 1
        a = n+2*j
        w[a,a+1] = c
        for h,v in enumerate(L):
            other = L[h^1]
            raw = 1 if selected[j]==v else 3 if selected[j]==other else 4
            w[v,a+h//2] = STATE[raw][0] ^ c
            state[v] = 5-raw if v%11==0 else raw
    for i,b in enumerate(signs):
        A = tuple(state[11*i+x] for x in PORTS)
        for (u,v),d in local(A).items():
            w[11*i+u,11*i+v] = b ^ d
    size = n+2*len(labels)
    deg = Counter(v for e in w for v in e)
    assert sorted(deg) == list(range(size)) and set(deg.values()) == {3}
    s = sums(size,list(w),list(w.values()))
    assert all(s[x]!=s[y] for x,y in w)
    return w


def demo():
    for name in ["Five54","Five108","Ring162"]:
        p,E,_ = read(name+".txt")
        D = [(a,b) for a,b in E if p[a]==p[b]]
        k = (len(p)-2*len(D))//11
        L = [tuple(v for u in pair for v,x in E if x==u and v<11*k) for pair in D]
        assert set(assemble([0]*k,L)) == set(E)
    rng = Random(703422)
    for step in range(160):
        signs = [0]*(4*rng.randint(1,6)) + [1]*(4*rng.randint(1,6))
        rng.shuffle(signs)
        L = []
        for c in range(2):
            a = [11*i+u for i,b in enumerate(signs) for u in PORTS if b^int(u!=0)==c]
            rng.shuffle(a)
            L.extend(tuple(a[i:i+4]) for i in range(0,len(a),4))
        assemble(signs,L)
    print("matching assembly checked on 54, 108, 162 vertices and 160 seeded mixed orientations")


def rejected():
    # An independent-contact graph. X rows 0..5 and Y columns 6..12.
    rows = ((4,5),(0,1,4),(0,2,6),(1,5,6),(2,3,5),(3,4,6))
    E = [(i,6+j) for i,row in enumerate(rows) for j in row]
    assert len(E)==17 and all(len(set(r)&set(q))<=1 for r in rows for q in rows if r!=q)
    ports = (0,6,7,8,9)
    assert {i for i in range(13) if sum(i in e for e in E)==2}==set(ports)
    assert all(sum(i in e for e in E)==(2 if i in ports else 3) for i in range(13))
    assert all(i not in ports or j not in ports for i,j in E)
    Q = [0]
    for u in Q:
        Q.extend(a+b-u for a,b in E if u in (a,b) and a+b-u not in Q)
    assert len(Q)==13
    A = (1,1,3,3,4)
    n = 0
    for bits in product(range(2), repeat=17):
        s = [0]*13
        for (a,b),z in zip(E,bits):
            s[a] += z
            s[b] += z
        for v,t in zip(ports,A):
            s[v] += STATE[t][0]
        if all(s[a]!=s[b] for a,b in E) and all(s[v]!=STATE[t][1] for v,t in zip(ports,A)):
            n += 1
    assert n==0
    print("order 13, independent contacts, tested",1<<17,"fillings, extensions of",A,n)


if __name__ == "__main__":
    lists()
    demo()
    rejected()
