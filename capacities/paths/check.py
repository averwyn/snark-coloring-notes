"""Check the five-set and four-set path certificates from the 131 exterior rows."""
from itertools import combinations_with_replacement as pairs, product
from pathlib import Path
from functools import lru_cache
import sys

def require(ok):
    if not ok: raise ValueError('path certificate failed')

states=[(c,d,h) for c in range(2) for d in range(c,c+3)
        for h in (range(5) if d%3 else [0])]
flip=[states.index((1-c,3-d,h)) for c,d,h in states]
words=[]
for b in product(range(2),repeat=3):
    t=sum(b)
    for a in product(range(5),repeat=3):
        if min(a)==0 and sum(a)==(4 if t in (1,2) else 0):
            words.append(tuple(states.index((c,t,h)) for c,h in zip(b,a)))
require(len(states)==22 and len(words)==74)

def bits(m):
    while m:
        a=m&-m
        yield a.bit_length()-1
        m-=a

def minimal(seq):
    # Delete supersets. The remaining sets are harder for existential word tests.
    z=[]
    for m in sorted(set(seq),key=lambda q:(q.bit_count(),q)):
        if not any(t & ~m == 0 for t in z):z.append(m)
    return z

def transpose(M):
    return tuple(sum(1<<i for i,x in enumerate(M) if x>>j&1) for j in range(22))

def load(path):
    profiles={}
    for i,line in enumerate(path.read_text(encoding="ascii").splitlines(),1):
        tag,_,n,*entries=line.split()
        M=tuple(map(int,entries))
        require(tag in ('0','1') and len(M)==22 and all(0<=m<2**22 for m in M))
        require(sum(m.bit_count() for m in M)==int(n))
        require(all(M[i]>>j&1==M[flip[i]]>>flip[j]&1 for i,j in product(range(22),repeat=2)))
        profiles[i]=M
    require(len(profiles)==131)
    return profiles

@lru_cache(None)
def out(U,V):
    return sum(1<<z for z in {z for x,y,z in words if U>>x & V>>y & 1})

def following(S,M):
    T=0
    for i in bits(S):T|=M[i]
    return T

def audit(M,omit,omit_internal,saturated,sizes):
    A={i:r for i,r in M.items() if i not in omit}
    B={i:r for i,r in M.items() if i not in omit_internal}
    for q in (A,B):
        mats=set(q.values())
        require(all(transpose(r) in mats for r in mats))
    D=minimal(r[v] for r in A.values() for v in saturated)
    # The endpoint records extend uniquely specified exterior words.
    P=minimal(out(a,b) for a,b in pairs(D,2))
    require((len(D),len(P))==sizes)
    require(all(D) and all(P))
    require(all(out(a,b)&c for a,b,c in product(D,repeat=3)))
    # Reaching a new vertex through an internal edge.
    for r in B.values():
        for s in P:
            z=following(s,r)
            require(all(z&t for t in P))
            for a in D:
                require(any(t&~out(z,a)==0 for t in P))
    print('Cut rows',len(A),'excluding',sorted(omit))
    print('Internal rows',len(B),'excluding',sorted(omit_internal))
    print('Incoming minima', [list(bits(a)) for a in D])
    print('Outgoing minima', [list(bits(t)) for t in P])
    print('Verified',len(D)**3,'isolated triples,',len(B)*len(P)*len(D),
          'path transitions and',len(B)*len(P)**2,'final joins.')
    return A,B,D,P

if __name__=='__main__':
    M=load(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('profiles.txt'))
    X,L,D,P=audit(M,{20,72,110,131},{20,72,131},[0],(5,5))
    require(set(X)<=set(L))
    require(all(m[0]&1 or m[0]==2**22-2 for m in X.values()))
    require(114 in X and X[114][21]==sum(1<<v for v in [*range(1,11),14,15,21]))
    print('Cycle condition checked, including the complemented row of 114.')
    audit(M,{20,71,72,110,114,131},{20,131},[0,21],(6,4))
