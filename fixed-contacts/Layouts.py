"""Local branch identities and the outside-column calculation."""
from itertools import product
from OneEdge import path
from math import prod
S=(-1,1)
def fits(*seq,marks=None):
    return path(tuple(tuple(int(e<0) for e in r) for r in seq),marks or (None,)*len(seq))
def main():
    n=0
    for b,c in product(S,repeat=2):
        assert fits((-b,-b),(b,),(c,),(c,b))
        assert fits((-b,-b),(b,),(b,),(b,),(-b,-b))
        assert fits((c,c),(b,),(c,),(-b,),(c,c))
        assert fits((-b,b),(c,),(c,c)) is False
        assert fits((b,-b),(b,),(c,-c)) is False
        for m in ('P','N'):
            assert any(fits((b,l),(r,),(c,-c),marks=(m,None,None)) for l,r in product(S,repeat=2))
            assert any(fits((b,l),(r,),(c,c),marks=(m,None,None)) for l,r in product(S,repeat=2))
        n+=9
    for b,c,e in product(S,repeat=3):
        t=b*c*e
        major=1 if b+c+e>0 else -1
        assert fits((b,major),(t,),(c,e))
        if b==c==e:assert fits((b,-b),(-b,),(b,b))
        assert fits((b,c),(e,-b*c*e))
        assert fits((b,b),(-b,),(-b,b))
        n+=3+int(b==c==e)
    for w in product(S,repeat=4):
        possible={t for t in S if fits(w[:2],(t,),w[2:])}
        if prod(w)<0:assert possible=={1 if sum(w)<0 else -1}
        if len(set(w))==1:assert possible=={w[0]}
        n+=1
    for pair in product(S,repeat=2):
        assert {t for t in S for other in product(S,repeat=2) if fits(pair,(t,),other)}==set(S)
        n+=1
    print(n,'local spin and endpoint checks passed.')
    cases=0
    for first,second in product(S,repeat=2):
        for tag in ('P','N'):
            for t in S:
                for k in (0,1):
                    assert any(fits((f,g if k else first),(t,),
                                    (first if k else g,second),marks=(tag,None,None))
                               for f,g in product(S,repeat=2))
                    cases+=1
        for t in S:
            if first==second and t!=first:continue
            f=first if first==second else -t
            assert fits((first,f),(t,),(second,f),marks=('N',None,'N'))
            cases+=1
    print(cases,'branch mark checks passed.')
    totals=(4,2,2)
    out=set()
    for col in product((0,1),repeat=3):
        for size in range(1,5):
            vec=tuple(v*size for v in col)
            if sum(vec)>=2 and all(x<=y for x,y in zip(vec,totals)):
                out.add(vec)
                w,y,l=vec
                assert (not(y or l) or size==1 or y==l==2
                        or (size==2 and w in (0,2) and y+l==2))
    print('Possible exterior vectors for d=2:',sorted(out))
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions.")
    main()
