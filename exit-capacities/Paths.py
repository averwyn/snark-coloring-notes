"""Pair-set cross-check of the path reductions. Uses no C++ tables."""
import sys
from itertools import product
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'links'))
from Examples import M,S,W,P,N
from functools import lru_cache
I=range(22)
T={0,21}
Q=set(I)-T
full=set(product(I,repeat=2))
def union(*domains):
    return set().union(*domains)
def target(ids):
    return T | {i for i,(b,d,h) in enumerate(S) if S.index((0,d if b==0 else 3-d,h)) in ids}
events=[Q,target([5,10]),target([4,5]),target([9,10]),T,target([5]),target([10])]
free={k:{i for i in I if m>>i&1} for k,m in [('P',P),('N',N)]}
@lru_cache(None)
def relation(s,test=0):
    if s=='':return {(i,j)for i in I for j in M[i]}
    D=events[test] if s[0]=='r' else free[s[0]]
    right=relation(s[1:],test if 'r' in s[1:] else 0)
    by={i:{j for a,j in right if a==i}for i in I}
    return {(a,b)for i,j,k in W if k in D for a in M[i] for b in by[j]}
def runs(n):
    return [''.join(z) for z in product('PN',repeat=n)]
def rooted(n):
    return [s[:i]+'r'+s[i:] for i in range(n+1) for s in runs(n)]
def cycle(s,t):
    R=relation(s)
    return any(k in events[t] and (i,j) in R for i,j,k in W)
def main():
    for s in runs(3):
        assert relation('P')<=relation('PPP')<=relation(s)
    for s in runs(4):assert relation('PP')<=relation(s)
    for s in runs(5):assert relation(s)==full
    for s in runs(3)+runs(4)+runs(5):assert cycle(s,0)and cycle(s,4)
    for s in rooted(3):
        for i in range(4):
            assert any(relation(w,j)<=relation(s,i)
                       for w in rooted(1)+rooted(2)
                       for j in range(4) if (j==0)==(i==0))
    print('All 32 four-port exit strings, four tests each, admit a shorter test.')
    for s in runs(2):
        for u in (s+'r','r'+s):
            for k in [1,2,3]:
                assert relation('r',1)<=relation(u,k)
        u=s[0]+'r'+s[1]
        for k in [1,3]:assert relation('r',1)<=relation(u,k)
    print('Three-port substitutions with a lone exit checked.')
    for a,b in product(runs(2),repeat=2):
        w=a+'r'+b
        unsat=full-relation(w,4)
        assert unsat==({(0,21),(21,0)} if w=='PPrPP' else set())
        assert all(relation(w,k)==full for k in [5,6])
    for a in runs(5):
        for w in (a+'r','r'+a):
            assert all(relation(w,k)==full for k in [5,6])
    print('Two inputs on each side or five on one side give saturation or both isolated types for every boundary pair.')
    assert all(relation(s)==full for s in ['PNP','PNN','NPN','NNP','NNN'])
    print('All path checks passed.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
