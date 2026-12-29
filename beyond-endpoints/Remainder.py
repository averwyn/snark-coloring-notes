# SPDX-License-Identifier: MIT
"""Construct and check the snarks in BeyondEndpoints.tex. No external libraries."""
from itertools import combinations, product
from collections import Counter
from pathlib import Path
import argparse
from R32 import r32,check_cuts,check
if not __debug__:
    raise SystemExit("Enable assertions.")

GATE_WORDS=["00011011000100010011011101000001010111101011001",
            "00011111011110010011110001000001011111101011001"]


def edge(u,v):
    assert u!=v
    return (u,v) if u<v else (v,u)


def verify_graph(g):
    assert all(len(N)==3 for N in g)
    assert all(not (N&g[v]) and u in g[v] for u,N in enumerate(g) for v in N)
    # Iterative depth-first search with lowlink tests.
    stack=[(0,-1,iter(g[0]))]
    times={0:0}
    low={0:0}
    while stack:
        v,parent,ns=stack[-1]
        u=next(ns,None)
        if u is None:
            stack.pop()
            if parent!=-1:
                assert low[v]<=times[parent],"bridge"
                low[parent]=min(low[parent],low[v])
        elif u!=parent:
            if u in times:low[v]=min(low[v],times[u])
            else:
                times[u]=low[u]=len(times)
                stack.append((u,v,iter(g[u])))
    assert len(times)==len(g)


def inspect(p,w,m):
    n=len(p)
    assert n==144*m+50 and len(w)==3*n//2
    g=[set() for _ in range(n)]
    d=[0]*n
    matches=[]
    for (u,v),b in w.items():
        assert 0<=u<v<n and b in (0,1)
        g[u].add(v)
        g[v].add(u)
        d[u]+=b
        d[v]+=b
        if p[u]==p[v]:matches.append((u,v))
    verify_graph(g)
    D={v for e in matches for v in e}
    assert len(matches)==18*m+3 and len(D)==2*len(matches)
    assert all(len(N&D)<=1 for N in g)
    assert all(d[u]!=d[v] for u,v in w)
    deviations={v for v in range(n) if d[v]%2!=p[v]}
    assert deviations-D=={12*i+4 for i in range(m)}
    index={}
    k=0
    for r in range(n):
        if r in D or r in index:continue
        queue=[r]
        index[r]=k
        for v in queue:
            for u in g[v]-D:
                if u not in index:
                    index[u]=k
                    queue.append(u)
        k+=1
    rows={}
    for u,v in matches:
        col=0
        for t in (u,v):
            for i in g[t]-D:col^=1<<index[i]
        while col:
            a=col.bit_length()-1
            if a not in rows:
                rows[a]=col
                break
            col^=rows[a]
    assert k==14*m and len(rows)==4*m,(k,len(rows))
    return len(matches),k,len(rows),len(deviations-D)


def petersen():
    pairs=list(combinations(range(5),2))
    g=[sorted(j for j,b in enumerate(pairs) if set(a).isdisjoint(b)) for a in pairs]
    cuts=[]
    for q in product((0,1),repeat=10):
        cost=sum(q[u]==q[v] for u,N in enumerate(g) for v in N if u<v)
        assert cost>=3
        if cost==3:cuts.append(q)
    assert len(cuts)==10 and sum(c[0] for c in cuts)==5
    return g,cuts


def expand(g,q):
    ports={(i,v):5*i+j for i,N in enumerate(g) for j,v in enumerate(N)}
    D={u for u,N in enumerate(g) if any(q[u]==q[v] for v in N)}
    I=set(range(10))-D
    r=min(I)
    c=q[min(D)]
    P={edge(u,v):c for u in D for v in g[u] if v in D}
    for u in D:
        for v in set(g[u])&I:P[edge(u,v)]=c^int(r in g[u])
    d=[sum(P[edge(u,v)] for v in N) for u,N in enumerate(g)]
    assert all(d[i]%2==q[i] for i in range(10))
    assert all(d[i]!=d[j] for i,j in P)
    p=[]
    w={edge(ports[u,v],ports[v,u]):b for (u,v),b in P.items()}
    for i,N in enumerate(g):
        p+=[q[i]]*3+[1-q[i]]*2
        for bits in product((0,1),repeat=6):
            sums=[P[edge(i,v)]+bits[2*j]+bits[2*j+1] for j,v in enumerate(N)]
            sums+=[sum(bits[::2]),sum(bits[1::2])]
            if any(s%2!=p[5*i+j] for j,s in enumerate(sums)):continue
            if any(q[v]==q[i] and sums[j]!=d[i] for j,v in enumerate(N)):continue
            for j,b in enumerate(bits):w[5*i+j//2,5*i+3+j%2]=b
            break
        else:raise AssertionError("No extension of the vertex")
    assert len(w)==75
    return p,w


def build(m,g,q,gate):
    assert q[0]==1 and m>=1
    q50,small=expand(g,q)
    t=small.pop((0,3))
    k=2*m
    p=[0,0,0,1,1,1]*k+[i%2 for i in range(k) for _ in range(2)]
    w={}
    def put(u,v,b):
        e=edge(u,v)
        assert e not in w
        w[e]=b
    for i in range(k):
        a=6*i
        # In the odd blocks x1,x2,y1,y2 have incoming bits 0,1,0,0.
        # Use the freely prescribed chord bit t at the first odd block.
        c=t if i==1 else 0
        if i%2==0:bits=[1,0,1,1,0,1,1]
        else:
            # x0-y0 is free, x1-y1 is zero. Complete the other entries by parity.
            bits=[c,1,c^1,0,0,c^1,c]
        for (v,z),b in zip([(0,3),(0,4),(0,5),(1,3),(1,4),(2,3),(2,5)],bits):
            if i==1 and (v,z)==(0,3):continue
            put(a+v,a+z,b)
    for i in range(k):
        u=6*k+2*i
        put(u,u+1,i%2)
        even=6*((i+1)%k if i%2 else i)
        odd=6*(i if i%2 else i+1)
        for j in range(2):
            pos=(1 if i%2 else 4)+j
            put(u+j,even+pos,(1-j) if i%2 else j)
            near=(1-j) if i%2 else 1
            rev=i%2
            r=len(p)
            p.extend(x^rev for x in gate.p)
            put(u+j,r+8,near)
            put(odd+pos,r+10,1-near)
            for (v,z),bit in zip(gate.edges(),GATE_WORDS[near^rev]):
                put(r+v,r+z,int(bit)^rev)
    r=len(p)
    assert r==144*m
    p+=q50
    for (u,v),b in small.items():put(r+u,r+v,b)
    put(6,r,t)
    put(9,r+3,t)
    return p,w


def run(ms,save=False):
    gate=r32()
    assert check_cuts(gate)==[4,5]
    for i,word in enumerate(GATE_WORDS):
        check(gate,[(0,1,1,2),(1,0,3,0)][i],dict(zip(gate.edges(),map(int,word))),True)
    g,cuts=petersen()
    print("m order edges index components rank H_deviations oriented_cuts")
    for m in ms:
        records=Counter()
        for q in cuts:
            if not q[0]:continue
            p,w=build(m,g,q,gate)
            if not records and m==1:
                data="# sides "+''.join(map(str,p))+"\n# u v bit\n"+''.join(f"{a} {b} {w[a,b]}\n" for a,b in sorted(w))
                file=Path(__file__).with_name("Witness194.txt")
                if save:file.write_text(data,encoding="ascii")
                assert file.read_text(encoding="ascii")==data
            for flip in (0,1):
                records[inspect([x^flip for x in p],{e:b^flip for e,b in w.items()},m)]+=1
        assert len(records)==1 and sum(records.values())==10
        print(m,len(p),len(w),*next(iter(records)),sum(records.values()))
    print("Every construction check passed.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--m",type=int,nargs="+",default=[1,2,3,4,6,8,12,16,32])
    parser.add_argument("--write",action="store_true",help="regenerate Witness194.txt")
    a=parser.parse_args()
    run(a.m,a.write)
