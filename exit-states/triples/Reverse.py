"""Test the opposite saturation construction in Reverse.md, with no SAT solver."""
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'recursion'))
from Example import frame, S, W, M, P
N=4122429
masks=(P,N)
U=(1<<22)-1
T={0,21}
Q=set(range(22))-T
def maybe(i,m):
    return (m>>i)&1
def relation():
    # graph6 for the 15-vertex piece, with the three terminals first
    label="NC"+chr(96)+"A@?_D?a@QAI@G?WG"
    A=frame(label,3,True)
    for u,row in enumerate(A):
        for v in row:
            todo=[0]
            for i in todo:
                for j in A[i]:
                    if j not in todo and {u,v}!={i,j}:todo.append(j)
            assert len(todo)==15
    H=[set(x)for x in A]+[{0,1,2}]
    for i in range(3):H[i].add(15)
    assert all(len(H[i]&H[j])<2 for i in range(16)for j in range(i))
    assert not any(H[i]&H[j]for i in range(16)for j in H[i])
    for mask in range(1,2**15-1):
        if mask&(mask-1):
            assert sum(1 for i,row in enumerate(H)if mask>>i&1
                       for j in row if not (mask>>j&1))>=4
    R=frame(label,3)
    assert len(R)==50 and set(product(T,repeat=3))&R=={(0,0,0),(21,21,21)}
    E={e for rec in R for e in product(*(M[i]for i in rec))}
    assert len(E)==8582 and not E.intersection(product(T,repeat=3))
    for a in product(range(22),repeat=3):
        if sum(i in T for i in a) in (1,2):assert a in E
    print('Order 15, 50 maximal tuples, 8582 exterior triples, no all-saturated exterior.')
    print('Confirmed all 2400 one-saturated and 240 two-saturated exterior triples.')
def at(x):
    return M[21*x]
def free(b):
    return {i for i in Q if S[i][0]==b}
def match(z):
    return {i for j in z for i in M[j]}
def options(L,R,X):
    return {k for i,j,k in W if i in L and j in R and k in X}
def tip(x,y,X):
    # y is the free position if a mask X was specified
    return options(at(x),{i for i in at(y) if maybe(i,X)},Q)
def tests():
    case=[0]*6
    # Mixed r between two mixed tips, at most one is an input.
    for i,j,k,l in product(range(2),repeat=4):
        if (i^j)==(k^l):continue
        for a,b in [(U,U),(P,U),(N,U),(U,P),(U,N)]:
            assert options(match(tip(i,j,a)),match(tip(k,l,b)),Q)
            case[0]+=1
    # x is the fixed bit at the unique saturated center.
    for x in range(2):
        def branch(X):
            return options(at(x),{i for i in Q if maybe(i,X)},Q)
        for X in (P,N,U):
            for a,b in product(range(2),repeat=2):
                assert branch(X)&match(tip(a,b,U))
                case[1]+=1
            for Z in masks:
                for y in range(2):
                    if X==U or x!=y:
                        assert branch(X)&match(tip(y,0,Z)|tip(y,1,Z))
                        case[2]+=1
        # Two branches meet at a cubic tip, at least one is r.
        for X in masks:
            for y in range(2):
                assert options(match(branch(U)),match(branch(X)),at(y))
                case[3]+=1
        for y in range(2):
            for X in masks:
                assert options(at(x),at(y),{i for i in Q if maybe(i,X)})
                case[4]+=1
            assert options(at(x),at(y),free(0)|free(1))
            case[5]+=1
    print('Word checks (opposite parities, cubic, input, shared, isolated, free):',*case)
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    relation()
    tests()
