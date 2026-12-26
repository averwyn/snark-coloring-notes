"""Verification of the two-ended path reduction. Python standard library."""
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'release'))
from verify import (N, states, mixed, words, sat, bits, M, P, Q, image,
                    out, allows, mask, verify_chains, check, all_states)

T = verify_chains()
X, Y = image(out(P,Q), M), image(out(Q,Q), M)
U = (all_states,)*22
check((X,Y) == (3729201,4126653) and X & ~Y == 0)
check(X == mask(i for i in N if any(M[s] & ~T[3][i] == 0 for s in sat)))
check(all(Y >> i & 1 for i in mixed if states[i][2] >= 1))
check(all(X >> i & 1 for i in mixed if states[i][2] >= 3))

def transpose(A):
    return tuple(mask(j for j in N if allows(A,j,i))for i in N)
def multiply(*args):
    R=args[0]
    for S in args[1:]:
        R=tuple(image(row,S) for row in R)
    return R

def virtual(A,B):
    rows=[set()for i in N]
    for (a,b,l),(c,d,r) in product(words, repeat=2):
        if A >> a & B >> c & 1 and allows(M,l,r):
            rows[b].add(d)
    return tuple(map(mask,rows))

def coverage():
    # A path starts either at a paired vertex (matrix Z), or at a single
    # vertex with QQ. A nonpaired vertex can have an unassigned saturated
    # mate on its third incidence. An arbitrary mixed state works there.
    single_start = set()
    single_inner = set()
    single_last = set()
    for i,j,k in words:
        if i not in mixed:
            continue
        x,y,z=states[i][0],states[j][0],states[k][0]
        if Y>>i&1 and states[j][2]>=3:
            single_start.add(z)
        if states[j][2]>=3:
            single_inner.add((x,z))
        if X>>j&1:
            single_last.add((x,z))
    check(single_start==set(bits))
    check(single_inner==single_last==set(product(bits, repeat=2)))
    paired_inner=set()
    paired_last=set()
    for (a,b,l),(c,d,r) in product(words,repeat=2):
        if not allows(M,l,r) or l not in mixed or r not in mixed:
            continue
        triple=tuple(states[i][0] for i in (a,b,d))
        if states[c][2]>=3:
            paired_inner.add(triple)
        if X>>c&1:
            paired_last.add(triple)
    check(paired_inner==paired_last==set(product(bits,repeat=3)))
    print('Every mixed continuation and absorbing boundary verified.')

def identities():
    Z=virtual(Y,X)
    check(sum(n.bit_count() for n in Z)==40)
    check({(i,j) for i,j in product(mixed,repeat=2) if allows(Z,i,j)}
          == {(1,16),(16,1)})
    for A in (Z,transpose(Z)):
        for L,R in product([T[2],T[5],U],repeat=2):
            target=T[5] if L==R==T[2] else U
            check(multiply(L,A,R)==target)
        for L in [T[2],T[5],U]:
            check(any(row>>i&1 for i,row in enumerate(multiply(L,A))))
    print('Z has 40 entries, including exactly two mixed pairs.')
    print('Checked 18 compression identities and 6 one-vertex closures.')

if __name__=='__main__':
    coverage()
    identities()
    print('All virtual-path checks passed.')
