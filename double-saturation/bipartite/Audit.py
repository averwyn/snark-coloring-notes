"""Independent checks of the weighted identities, local path tables and signs.
Run with python Audit.py in the same directory as K.py and K.md.
No optimization library is used.
"""
from itertools import combinations, permutations, product
from fractions import Fraction
from collections import Counter
from pathlib import Path
import re


def parity(mask, word):
    return -1 if bin(mask & word).count("1") % 2 else 1


def canon(rows, n):
    return min(tuple(sorted(sum(((r>>j)&1)<<i for i,j in enumerate(p))
                            for r in rows)) for p in permutations(range(n)))


def terminal_order(rows, n):
    return [i for i,r in enumerate(rows) for _ in range(3-bin(r).count("1"))]


def flip(rows,n):
    return tuple(sum(((rows[i]>>j)&1)<<i for i in range(n)) for j in range(n))


def signature(rows,n):
    cols=flip(rows,n)
    pa=terminal_order(rows,n)
    pb=terminal_order(cols,n)
    result=Counter()
    for bits in range(1<<n):
        base=sum(((bits>>i)&1)<<(5-j) for j,i in enumerate(pa))
        fixed=[bin(bits&r).count("1") for r in cols]
        for y in range(8):
            counts=fixed.copy()
            for j,i in enumerate(pb):
                counts[i]+=(y>>(2-j))&1
            if all(x in (1,2) for x in counts):
                result[base|y]+=1
    return result


def orientation_checks():
    tested=0
    for n in range(2,5):
        graphs=set()
        for E in combinations(range(n*n),3*n-3):
            rows=[0]*n
            for ij in E:
                rows[ij//n]|=1<<(ij%n)
            if any(bin(x).count("1")>3 for x in [*rows,*flip(rows,n)]):
                continue
            graphs.add(canon(rows,n))
        for rows in graphs:
            f=signature(rows,n)
            g=signature(flip(rows,n),n)
            # Unnormalized transform equality is enough, including a graph
            # with an accidentally closed component and zero signatures.
            for mask in range(64):
                if bin(mask).count("1")%2: continue
                exponent=(bin(mask>>3).count("1")-bin(mask&7).count("1"))//2
                reverse=((mask&7)<<3)|(mask>>3)
                lhs=sum(parity(mask,w)*v for w,v in f.items())
                rhs=sum(parity(reverse,w)*v for w,v in g.items())
                assert Fraction(-1,3)**exponent*lhs==rhs
                tested+=1
        print("order per side",n,"balanced shapes",len(graphs))
    print("raw boundary moment equalities",tested)


def check_certificate():
    # Parse the coefficient array from the proof, not the checker.
    proof=Path(__file__).with_name('K.md').read_text(encoding='utf-8')
    block=proof.split('~~~text\n')[1].split('~~~')[0]
    cc=list(map(int,re.findall(r'-?\d+',block)))
    masks=[m for m in range(64) if bin(m).count("1")%2==0]
    assert len(cc)==len(masks)
    coeff=dict(zip(masks,cc))
    powers={m:(bin(m>>3).count('1')-bin(m&7).count('1'))//2 for m in masks}
    weights={}
    for w in range(64):
        swap=((w&7)<<3)|(w>>3)
        a=sum(coeff[m]*Fraction(-1,3)**powers[m]*parity(m,w) for m in masks)
        b=-sum(coeff[m]*parity(m,swap) for m in masks)
        weights[w]=a,b
    tests=exclusions=0
    # Physical supports require only two varying leaves as the third is fixed.
    for assignments in product((0,1),repeat=4):
        P,Q,L,J=assignments
        for dset,eset in product(((0,),(1,),(0,1)), repeat=2):
            if len(dset)==len(eset)==2:continue
            if dset==eset==(1-J,):continue
            if P==Q and not all(d==e==1-P or (d!=e and d==J)
                          for d,e in product(dset,eset)):continue
            words=[(P<<5)|(Q<<4)|(L<<3)|(d<<2)|(e<<1)|J
                   for d,e in product(dset,eset)]
            u,v=(sum(weights[w][i] for w in words)/len(words) for i in (0,1))
            assert max(u,v)<=0
            if P==Q and not (L==1-P and eset==(1-P,) and
                ((dset==(1-P,) and J==1-P) or (len(dset)==2 and J==P))):
                assert u<=-48
                exclusions+=1
            tests+=1
    print("physical columns with both global signs",tests,"strict exclusions",exclusions)


def check_paths():
    tested=0
    for x,y,k,l in product([0,1],repeat=4):
        if (x+y+k+l)%2:
            assert any({x+y+e,k+l+e}=={1,2} for e in [0,1])
            tested+=1
        for t in [0,1]:
            if x==y==k==l==t or ((x+y+k+l)%2 and (x+y+k+l==1)==(t==1)):
                assert any(x+y+e==k+l+f and {x+y+e,e+t+f}=={1,2}
                           for e,f in product([0,1],repeat=2))
                tested+=1
    print("path patterns",tested)


if __name__=='__main__':
    check_paths()
    check_certificate()
    orientation_checks()

