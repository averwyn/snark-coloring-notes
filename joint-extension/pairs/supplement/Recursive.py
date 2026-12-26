"""Local identities for repeated reductions and the alternating ring criterion."""
from Virtual import (N, states, mixed, words, sat, bits, M, P, Q, image, out,
                     allows, mask, check, all_states, T, X, Y, U, virtual,
                     transpose, multiply, coverage, identities, product)

W=all_states
S=mask(sat)
J=W^X
H=3196449
B=virtual(X,X)
K=tuple((X if Q>>i&1 else 0) | (Q if X>>i&1 else 0) for i in N)
ordinary=(T[2],T[4],T[5],U)
rel=(M,T[2],T[3],T[4],T[5],U,K)

def cardinality(A):
    return sum(x.bit_count() for x in A)

def closure():
    check(B==transpose(B) and cardinality(B)==28)
    check(K==transpose(K) and cardinality(K)==380)
    check(all((K[i]&Q)==Q for i in N if X>>i&1))
    check(all(K[i]==Q for i in sat))
    check(all(K[i]&Q==Q for i in mixed if states[i][2]>=3))
    for A,C in product(ordinary,repeat=2):
        check(multiply(A,B,C)==(K if A==C==T[2] else U))
    for A in ordinary:
        check(any(allows(multiply(A,B),i,i)for i in N)==(A!=T[2]))
        check(image(S,A)==(X if A==T[2] else W))
        check(image(image(Q,B),A)==(X if A==T[2] else W))
        check(image(image(W,B),A)==W)
    for x,y in product((Q,W),repeat=2):
        check(bool(image(x,B)&y)==(x!=Q or y!=Q))
    check(out(X,X)==out(X,H)==out(H,H)==S)
    check(mask(k for i,j,k in words if allows(K,i,j))==J)
    check([image(J,A) for A in rel]==[H,Q,X,W,W,W,X])
    check([bool(J&q)for q in (X,Y,H,Q,W)]==[False,True,False,True,True])
    print('B has 28 entries. Verified all 16 ordered contractions and four loops.')
    print('K has 380 entries. Verified its 7 binary and 5 unary loop exits.')

def absorption():
    check(H&S==S and H&~X==0)
    check(all(H>>i&1 for i in mixed if states[i][2]==4))
    check(all(any(states[k][0]==z and states[k][2]==0 and
                  H>>i&Y>>j&1 for i,j,k in words if k in mixed)
              for z in bits))
    check(all(any(states[i][0]==x and states[k][0]==z and
                  states[j][2]==4 and H>>j&1
                  for i,j,k in words if k in mixed and i in mixed)
              for x,z in product(bits,repeat=2)))
    # At each remote state find a bit working for every local mixed
    # state of that bit. This certifies free-bit projection regardless
    # of which vertex sum is later used by the transmission.
    for A in ordinary:
        projection=mask(j for j in N if any(
            all(allows(A,i,j)for i in mixed if states[i][0]==b)for b in bits))
        check(projection==(Q if A==T[2] else W))
    print('Checked the extra charge H and unrestricted exterior bit choices.')

def rings():
    for k in (2,3,4,5,6):
        check(allows(T[k],0,21))
        for x in sat:
            if k>=3:
                check(all(allows(T[k],x,j)for j in mixed
                          if states[j][0]!=states[x][0]))
            check(all(allows(T[2],x,j)for j in mixed
                      if states[j][0]!=states[x][0] and states[j][2]==3))
    # Leaf, link, direct position. The direct mate is saturated.
    for a,b in product(bits,repeat=2):
        for q,h in [(X,4),(Y,1)]:
            check(any(q>>i&1 and states[i][2]==h and
                      states[j][0]==a and states[j][2]==4-h and
                      states[k][0]==b and allows(M,k,sat[b])
                      for i,j,k in words if i in mixed))
    # With charge X at every vertex the only possible type transitions
    # are a change at the direct edge and equality across T2.
    r=out(X,W)
    for k in [1,2]:
        transitions={(i in sat,j in sat)for i,j in product(N,repeat=2)
                     if r>>i&r>>j&1 and allows(T[k],i,j)}
        check(transitions=={(False,k==1),(True,k==2)})
    print('Verified both alternating-ring transitions and the repair choices.')

if __name__=='__main__':
    coverage()
    identities()
    closure()
    absorption()
    rings()
    print('All recursive local checks passed.')
