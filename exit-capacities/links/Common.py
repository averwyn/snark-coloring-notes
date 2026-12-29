"""Verification of the common-neighbor reductions. Python 3.10+, standard library."""
from itertools import product
S=[(b,d,h) for b in (0,1) for d in range(b,b+3)
   for h in range(5 if d%3 else 1)]
I=range(22)
T={0,21}
M=[{j for j,(e,f,k) in enumerate(S) if b==e and d!=f
    and (d*f%3==0 or h+k>=5)} for b,d,h in S]
W=[(i,j,k) for i,(a,d,x) in enumerate(S) for j,(b,e,y) in enumerate(S)
   for k,(c,f,z) in enumerate(S)
   if d==e==f==a+b+c and (d%3==0 or x+y+z==4 and min(x,y,z)==0)]
def X(a,b):
    return {i for i,(c,d,h) in enumerate(S)
            if i in T or h>=(a if c==d-1 else b)}
P,N=X(2,1),X(1,2)
A3=M[3]|M[18]
assert len(W)==74 and A3=={0,9,10,14,15,21}
V=set(product(I,repeat=2))
def D(e):
    def B(k):return {i for i,(b,d,h) in enumerate(S) if i not in T and (b==d-1 or h<=k)}
    return {(0,0),(21,21)}|set(product(B(0),B(e)))
def tr(F):return {(b,a)for a,b in F}
def star(Z):return {(a,b)for a,b,k in W if k in Z}
def ext(F):return {(a,b)for i,j in F for a in M[i]for b in M[j]}
def ext3(H):return {t for i,j,k in H for t in product(M[i],M[j],M[k])}
def arm(u):return [(a,x)for a,b,x in W if b in M[u]]
def forces(F):
    for G in (F,tr(F)):
        for Y in (P,N):
            z=set().union(*(M[j]for i,j in V-G if i in Y))
            if not (P<=z or N<=z):return True
    return False
def lone_or_edge(F):
    for Z in P,N:
        assert F&star(Z)
        for U in P,N:
            assert any((i,j)in F and a in M[b]for i,a in star(Z)for j,b in star(U))
def main():
    assert len(D(1))==170 and len(D(0))==146
    for j,Z in enumerate((P,N)):
        for side in (D(1),tr(D(1))):
            F={(a,y)for i,u,x in W if u in Z for a in M[i]for y in I if(x,y)not in side}
            assert len(F)==(474,476)[j] and forces(F)
    print('Marked terminal checks 4')
    H={(a,b,k)for i,j,k in W for a,x in arm(i)for b,y in arm(j)if(x,y)not in D(1)}
    assert len(H)==370
    for j,Z in enumerate((P,N)):
        F=ext({(a,b)for a,b,k in H if k in Z})
        assert len(F)==(370,416)[j] and forces(F)
    print('Marked common neighbor checks 2')
    F=ext({(k,l)for i,j,k in W for a,b,l in H if i in M[a]and j in M[b]})
    assert len(F)==296 and ext(star(A3))<=F
    lone_or_edge(F)
    G=ext({(i,j)for i,a,c in W for j,b,d in W if b in M[a]and(c,d)in F})
    assert V-G==D(0)
    print('Four-cycle relation',len(F),'lifted complement',len(V-G))
    good=ext3(H)
    assert len(good)==4316
    # Every compatible local completion of a realized triple must have its
    # terminal pair in D(1). Group the remaining completions by status.
    cases={}
    for i,j,k in W:
        for a,x in arm(i):
            for b,y in arm(j):
                remaining=set(product(M[a],M[b],M[k]))-good
                if not remaining:continue
                assert (x,y)in D(1)
                cases.setdefault((x in T,y in T,k in T),set()).update(remaining)
    assert {z:len(v)for z,v in cases.items()}=={(0,0,1):1808,(1,1,0):898,(0,0,0):8}
    assert cases[0,0,0]=={(0,0,0),(0,21,0),(0,21,21),(21,0,0),
                           (21,0,21),(21,21,21),(10,10,0),(15,15,21)}
    print('Single cubic common neighbor exclusions',len(good),'all mixed',len(cases[0,0,0]))
    for h in (0,1):
        # Expose an additional edge by deleting a marked neighbor on one side.
        for Z in P,N:
            options=[{d for i,j,k in W if i==s and k in Z for d in M[j]}for s in I]
            R={(m[2],m[1-h],p)for m in good for p in options[m[h]]}
            assert all((c,t,p)in R for c in A3 for t,p in ext(star(P)))
            if h==0 or Z==N:
                assert all((c,t,p)in R for t in A3 for c,p in ext(star(P)))
    print('Marked side reductions passed.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    main()
