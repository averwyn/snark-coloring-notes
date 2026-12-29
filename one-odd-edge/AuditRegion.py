"""Independent local word checks for Region.md. Run beside OneEdge.py."""
from itertools import product
from OneEdge import BITS, nae, path, words, charge


def pair(p,q):
    return path((p,q),(None,None))


def triple(p,t,q,tag=None):
    return path((p,(t,),q),(None,None,tag))


def constant(s):
    return (s,s)


def coincidence():
    """Both v,w are b,c. Fixed saturated inputs at p,q from U."""
    vertices = 'xypqbcl'
    edges = ('xp','xq','pb','qc','yb','yc','bl','cl')
    slots = {i: [s for s in edges if i in s] + ([i] if i in 'xypql' else [])
             for i in vertices}
    assert all(len(s)==3 for s in slots.values())
    for mark in 'PN':
        seen = set()
        for row in product(BITS,repeat=len(edges)+5):
            d = dict(zip(edges+tuple('xypql'),row))
            triples = {i:tuple(d[t] for t in slots[i]) for i in vertices}
            sums = {i:sum(ts) for i,ts in triples.items()}
            if any(sums[i]==sums[j] for i,j in edges):
                continue
            if not all(sums[i] in (1,2) for i in 'pq'):
                continue
            mixed = {i for i in vertices if sums[i] in (1,2)}
            if ('x' in mixed)!=('y' in mixed):
                continue
            remaining = [e for e in edges if set(e).issubset(mixed)]
            choices = {}
            for i in mixed:
                choices[i] = [c for c in words(triples[i])
                              if i!='l' or c[-1]>=charge(mark,d['l'],sums[i])]

            def finish(assign):
                if len(assign)==len(mixed):
                    return True
                i = min(mixed-set(assign),key=lambda x:(len(choices[x]),x))
                for c in choices[i]:
                    if any(c[slots[i].index(e)] + assign[j][slots[j].index(e)] < 5
                           for e in remaining if i in e for j in e if j in assign):
                        continue
                    if finish(dict(assign,**{i:c})):
                        return True
                return False

            if finish({}):
                seen.add((d['p'] ^ d['q'],(d['x'] ^ d['y']) if 'x' in mixed else 'T'))
        assert (1,1) not in seen and (1,'T') not in seen and (1,0) in seen
        print(mark,'double coincidence attainable (input XOR, terminal XOR or T):',
              sorted(seen,key=str))


def check():
    n=0
    for a,b,u,v,w,z in product(BITS,repeat=6):
        possible = any(pair((x,a),(u,v)) and pair((x,b),(w,z)) for x in BITS)
        assert possible == (u ^ v ^ w ^ z == a ^ b)
        n+=1
    for a,b,v,w,eta in product(BITS,repeat=5):
        assert triple((a,b),1-b,(1-a,b))
        assert nae((v,w,(1-b)^eta)) == (v != ((1-b)^eta) or w != ((1-b)^eta))
        assert triple((b,b),b,(b,b))
        n+=1
    for b,c in product(BITS,repeat=2):
        a=1-b
        assert all(nae((x,a,b)) for x in BITS)
        assert any(nae((x,1-a,c)) for x in BITS)
        n+=1
    for D,M in product(BITS,(None,"P","N")):
        assert triple(constant(D),D,constant(D),M)
        assert triple((D,1-D),D,constant(1-D),M)
        assert pair((D,1-D),constant(D))
        assert nae((D,D,1-D))
        n+=1
    for D in BITS:
        allowed = [p for p in product(BITS,repeat=2) if nae((*p,D))]
        for p,q in product(allowed,repeat=2):
            if nae(p) and nae(q):
                continue
            b=D if nae(p) or nae(q) else 1-D
            assert triple(p,b,q)
            for mark in "PN":
                assert triple(constant(1-D),D,(b,1-b),mark)
                g=1-D
                assert triple(constant(b),g,(b,b if g==b else 1-b),mark)
            n+=1
    for A,L1,L2 in product(BITS,repeat=3):
        for mark in (None,"P","N"):
            for v in (L1^A,L2^A):
                assert triple(constant(v),v,constant(v),mark)
        n+=1
    print("Local case tuples tested:",n)
    orbits = [(0,x,y) for x,y in product(BITS,repeat=2)]
    for mask in range(1,16):
        support=[row for i,row in enumerate(orbits) if mask >> i & 1]
        for B in BITS:
            allowed=[]
            for t in BITS:
                same=(0,0,t^B)
                if any(row != same for row in support):
                    allowed.append(t)
            if len(support)==1 and support[0][1]==0:
                assert allowed==[1^B^support[0][2]]
            else:
                assert allowed==[0,1]
    print("All 15 nonempty three-spin orbit supports passed.")
    coincidence()


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
