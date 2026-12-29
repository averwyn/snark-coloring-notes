# SPDX-License-Identifier: MIT
"""Independent labelled version of the finite reduction of Section 29.

No symmetry is used until after testing. Phases and products are
tuples of signs. The comparison code uses masks and representatives.
"""
from collections import Counter
from itertools import combinations, product
from functools import lru_cache

signs = (-1,1)
allpos = "bcijkyz"
bar = [set(w) for w in ("bcijk","bcyz","ijkyz")]

def layouts(R,n):
    if not n:
        yield tuple(R)
        return
    if len(R) < n*2:
        return
    a = R[0]
    for i,d in enumerate(R[1:],1):
        if a+d not in ("bc","yz"):
            for suffix in layouts(R[1:i]+R[i+1:],n-1):
                yield (a+d,)+suffix
    for suffix in layouts(R[1:],n):
        yield (a,)+suffix

def legal():
    # p,x,u,v,y,r in that order. Magnitude two encodes a mixed contact.
    good=set()
    for seq in product(signs,repeat=7):
        b,c,i,j,k,y,z = seq
        for a,h,w,t in product(signs,repeat=4):
            P,X,U,V,Y=b+c+a,a+h+t,h+i+w,w+j+k,y+z+t
            if P==X or U==X or U==V:
                continue
            for bit in (t,-t):
                r=t+t+bit
                if r in (X,Y):
                    continue
                if bit!=t:
                    # The mixed exit has one unit left for its two edges.
                    if abs(X)==abs(Y)==1:
                        continue
                    if abs(X)==1 and 1 in (abs(P),abs(U)):
                        continue
                good.add(tuple(s*(2 if abs(d)==3 else 1)
                               for s,d in zip(seq,(P,P,U,V,V,Y,Y))))
    return good

choices = {'s':[(1,)], '+':[(1,1)], 'L':[(1,1),(-1,1)],
           'R':[(1,1),(1,-1)], 'N':[(1,-1),(-1,1),(2,-1),(1,-2)],
           'n':[(1,-1),(-1,1),(2,-1),(-1,2)]}

@lru_cache(maxsize=None)
def obstacles(bad):
    if not bad:
        return None
    cols=tuple(range(len(next(iter(bad)))))
    flip=[]
    for j in cols:
        peers={p for p in bad if p[:j]+(-p[j],)+p[j+1:] in bad}
        if not peers:
            return None
        flip.append(peers)
    masks=[]
    for row in combinations(cols,3):
        if any(len({tuple(p[i] for i in row) for p in flip[j]})<8 for j in row):
            masks.append(frozenset(row))
    while True:
        for a,b in combinations(masks,2):
            if len(a&b)>1:
                masks.remove(a)
                masks.remove(b)
                masks.append(a|b)
                break
        else:
            return masks

def canonical(groups,codes,required):
    def ordered(letters):
        return ''.join(sorted(letters,key=allpos.index))
    images=[]
    for bc,jk,yz in product(('bc','cb'),('jk','kj'),('yz','zy')):
        def perm(w):
            return ordered(w.translate(str.maketrans(allpos,bc+'i'+jk+yz)))
        parts=tuple(sorted(perm(g)+('-' if c in 'Nn' else c if c!='s' else '')
                           for g,c in zip(groups,codes)))
        images.append((' '.join(parts),tuple(sorted(perm(t) for t in required))))
    return min(images)

def forbidden(s):
    return len(s)>=6 or any(B<=set(s) for B in bar)

def audit():
    good=legal()
    assert len(good)==312
    left=Counter()
    count=Counter()
    for n in (2,3):
        for groups in layouts(allpos,n):
            if any(forbidden(a+b) for a,b in combinations(groups,2)):
                continue
            count[n,'partitions']+=1
            for codes in product(*('s' if len(g)==1 else '+LRNn' for g in groups)):
                count[n,'models']+=1
                failures=set(product(signs,repeat=len(groups)))
                # Work backwards from each legal contact record.
                for row in good:
                    req=[]
                    for g,code in zip(groups,codes):
                        want=tuple(row[allpos.index(c)] for c in g)
                        possible=[d for d in signs if tuple(v*d for v in want) in choices[code]]
                        if not possible:
                            break
                        req.append(possible)
                    else:
                        failures.difference_update(product(*req))
                    if not failures:
                        break
                req=obstacles(frozenset(failures))
                if req is None:
                    continue
                lines=[''.join(groups[j] for j in r) for r in req]
                if any(map(forbidden,lines)):
                    continue
                left[canonical(groups,codes,lines)]+=1
                count[n,'retained']+=1
    for n in (2,3):
        print(n,*(count[n,x] for x in ('partitions','models','retained')))
    for w,k in sorted(left.items()):
        print(w,k)
    targets = [
        ('b cj+ ik+ y z','cjyz'), ('b cj+ i kz+ y','bcijy'),
        ('b c iz+ jkN y','bciz'), ('b ck+ iz+ j y','bijz'),
        ('bj+ cyN i kz+','bijkz'), ('bj+ ck+ iz+ y',''),
        ('bj+ ck+ i y z','')]
    want=set()
    for g,w in targets:
        parts=[x.rstrip('+N') for x in g.split()]
        codes=[x[-1] if x[-1] in '+N' else 's' for x in g.split()]
        want.add(canonical(parts,codes,w.split()))
    assert set(left)==want and len(want)==7
if __name__=='__main__':
    audit()
