"""Finite checks in the arbitrary-core theorem for all 109 seed representatives."""
from functools import lru_cache
from itertools import combinations_with_replacement as pairs, product
from pathlib import Path
import sys

def need(ok):
    if not ok: raise ValueError("Invalid certificate")

states=[(b,d,h) for b in range(2) for d in range(b,b+3)
        for h in (range(5) if d%3 else [0])]
words=[]
for bits in product(range(2),repeat=3):
    d=sum(bits)
    for cap in product(range(5),repeat=3):
        if min(cap)==0 and sum(cap)==(4 if d%3 else 0):
            words.append(tuple(states.index((b,d,h)) for b,h in zip(bits,cap)))
need(len(states)==22 and len(words)==74)
ALL=(1<<22)-1
Q=ALL-1-(1<<21)
Q0=(1<<11)-2
Q1=Q-Q0
U0,U1=4194233,3995647
T,F=3995577,2156289
D=(2096897,2148351,4193793,4192317)
P=D+(Q,T,F)
special={81,83,84,99,100}

def transpose(M):
    return tuple(sum(1<<i for i,x in enumerate(M) if x>>j&1) for j in range(22))

def below(M,N):
    return all(x&~y==0 for x,y in zip(M,N))

def rectangle(M,a,b):
    return all(b&~M[i]==0 for i in range(22) if a>>i&1)

def image(x,M):
    y=0
    while x:
        a=x&-x
        y|=M[a.bit_length()-1]
        x-=a
    return y

@lru_cache(None)
def out(x,y):
    return sum(1<<k for k in {k for i,j,k in words if (x>>i)&(y>>j)&1})

def read(path):
    E={}
    for key,line in enumerate(path.read_text(encoding='ascii').splitlines(),1):
        tag,name,size,*data=line.split()
        M=tuple(map(int,data))
        need(len(M)==22 and all(0<=x<=ALL for x in M))
        need(int(size)==sum(x.bit_count() for x in M))
        if not key%2:
            need(transpose(M)==E[key-1] and (tag,name)==prev)
        E[key]=M
        prev=tag,name
    need(len(E)==218)
    K=[3,4,13,15,17,18,19,21,25,33,35,37,38,41,55,57,61,
       81,83,84,99,100,123,127,129,215,216]
    H={i:E[i] for i in K}
    need(all(any(below(M,N) for M in H.values()) for N in E.values()))
    need(all(not below(M,N) for i,M in H.items() for j,N in H.items() if i!=j))
    R={i:M for i,M in H.items() if i not in special}
    need(all(transpose(M) in R.values() for M in R.values()))
    need(transpose(H[81])==H[81] and transpose(H[83])==H[84]
         and transpose(H[99])==H[100])
    for i in (25,33): need(transpose(H[i])==H[i])
    print(len(E),"oriented seed rows,",len(H),"minimal rows,",len(R),"ordinary rows")
    return H,R

def anchors():
    for i,M in R.items():
        if i==33: need(M[0]==Q)
        elif i in (55,127): need(M[0]==Q+(1<<21))
        else: need(any(v&~M[0]==0 for v in D))
    for i in (81,99,100): need(rectangle(H[i],Q,Q))
    for x,y in ((T,Q),(F,ALL),(U0,Q0),(U1,Q1)):
        need(rectangle(H[83],x,y))
    for i in (81,84,99): need(rectangle(H[i],1,F))
    need(rectangle(H[100],1,D[2]))
    need(all(H[i][0]&1 for i in (81,99,100)))
    need(Q0|Q1==Q and not Q0&Q1)
    print("Verified anchor offers and special rectangles.")

def reach(initial):
    visited=set(initial)
    todo=list(visited)
    while todo:
        s=todo.pop()
        for M in R.values():
            x=image(s,M)
            for a in P:
                t=out(x,a)
                if t not in visited:
                    visited.add(t)
                    todo.append(t)
    return visited

def joins(starts,ends):
    for s in starts:
        for M in R.values():
            y=image(s,M)
            need(all(y&t for t in ends))
    return len(starts)

def paths():
    need(all(out(x,y)&z for x,y,z in pairs(P,3) if (x,y,z)!=(Q,F,F)))
    allends={out(x,y) for x,y in pairs(P,2)}
    normal={out(x,y) for x,y in pairs(P,2) if (x,y) not in ((Q,F),(Q,T),(F,F))}
    ordinary=joins(reach(normal),allends)
    upgrade=joins(reach([out(U0,Q),out(U1,Q)]),allends)
    first=joins(reach([out(F,ALL)]),allends)
    base=reach([out(F,Q)])
    last=joins(base,[out(F,ALL),out(T,ALL)])
    middle=joins(reach(out(image(s,M),ALL) for s in base for M in R.values()),allends)
    print("Path frontier counts",ordinary,upgrade,first,last,middle)
    # The six ordered columns use the same internal sequence in each test.
    ends=tuple(out(x,y) for x,y in pairs((F,T,Q),2))
    seen={ends}
    todo=[ends]
    while todo:
        X=todo.pop()
        for M in R.values():
            Z=tuple(image(s,M) for s in X)
            if not Z[0]&ends[0]:
                need(all(Z[i]&ends[j] for i,j in product(range(6),repeat=2) if i or j))
            for a in P:
                Y=tuple(out(x,a) for x in Z)
                if Y not in seen:
                    seen.add(Y)
                    todo.append(Y)
    print("Four-port path test checked",len(seen),"synchronized frontiers.")

def mul(X,Y):
    return tuple(image(x,Y) for x in X)

def minimum(mats):
    L=[]
    for M in sorted(set(mats),key=lambda z:sum(x.bit_count() for x in z)):
        if not any(below(N,M) for N in L): L.append(M)
    return L

def trace(M):
    return any(x>>i&1 for i,x in enumerate(M))

def cycles():
    steps={(a,k):mul(tuple(out(1<<i,a) for i in range(22)),M)
           for a in P for k,M in R.items()}
    base=minimum(steps.values())
    frontier=base
    onelength=True
    counts=[]
    while True:
        counts.append(len(frontier))
        for (a,k),M in steps.items():
            if (a,k)!=(Q,25) or onelength:
                need(all(trace(mul(Y,M)) for Y in frontier))
        Z=[mul(X,Y) for X in frontier for Y in base]
        if not onelength: Z.extend(frontier)
        new=minimum(Z)
        if not onelength and set(new)==set(frontier): break
        frontier,onelength=new,False
    print("Cycle transfer antichains",counts)
    for initial in (0,21):
        X=H[25][initial]
        seen=set()
        while X not in seen:
            need(X&1 and X>>21&1)
            seen.add(X)
            X=image(out(X,Q),H[25])
        print("Saturated gap from",initial,"closed in",len(seen),"steps.")

if __name__=="__main__":
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('seed218.txt')
    H,R=read(path)
    anchors()
    paths()
    cycles()
    print("All checks passed.")
