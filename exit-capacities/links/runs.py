"""Local completion tests for D1. Python 3.10+, standard library only."""
from itertools import product
from functools import lru_cache

S=[(b,d,h)for b in (0,1)for d in (b,b+1,b+2)for h in range(5 if d%3 else 1)]
I=range(22)
T={0,21}
Q=set(I)-T
M=[{j for j,(c,e,k) in enumerate(S)if b==c and d!=e and
    (i in T or j in T or h+k>=5)} for i,(b,d,h)in enumerate(S)]
W=[(i,j,k)for i,(a,d,x)in enumerate(S)for j,(b,e,y)in enumerate(S)
   for k,(c,f,z)in enumerate(S)
   if d==e==f==a+b+c and (d%3==0 or (x+y+z==4 and min(x,y,z)==0))]
assert len(W)==74
def B(t):
    return {i for i,(b,d,h)in enumerate(S)if i in Q and (b==d-1 or h<=t)}
D={(0,0),(21,21)}|set(product(B(0),B(1)))
assert len(D)==170
A={'P':{i for i in I if (3995577>>i)&1},
   'N':{i for i in I if (4122429>>i)&1},
   '0':Q, '3':M[3]|M[18],'*':M[2]|M[17]|M[7]|M[12]}
def star(mask):
    return {(i,j)for i,j,k in W if k in mask}
V=[star(M[i])for i in I]
@lru_cache(None)
def chain(word):
    """Exterior relation of a path of input vertices."""
    z=star(A[word[0]])
    for a in word[1:]:
        z={(i,j)for i,b in z for d,j in star(A[a])if d in M[b]}
    return {(a,b)for i,j in z for a in M[i]for b in M[j]}
def escapes(x,y,left):
    return ((x,y)if left else (y,x))not in D
def join(a,b,word):
    """Internal x,y pairs after the two outside contacts a,b are given."""
    return {(x,y)for x,h in V[a]for y,k in V[b]if (h,k)in chain(word)}
def danger(a,b,y,word,left):
    return all(not escapes(x,y,left)for x,h in V[a]if (h,b)in chain(word))
def cube(labels):
    return product(*(A[i]for i in labels))

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    # The two-terminal path has one, two or three internal marked vertices.
    tested=0
    for n in range(1,4):
        for w in product('PN',repeat=n):
            word=''.join(w)
            Z={'P':'*','N':'3'}.get(word,'0')
            for a,b in cube(Z+'P'):
                assert any((x,y)not in D for x,y in join(a,b,word))
                tested+=1
    print('Paths between terminals, 14 strings and',tested,'raw pairs.')
    # Remove one terminal and a marked vertex on each of its two arms.
    tested=0
    for left,f,g in product((True,False),'PN','PN'):
        for a,b,y in cube('PP3'):
            assert any((i,a)in chain(f)and(j,b)in chain(g)and escapes(x,y,left)
                       for i,j,x in W)
            tested+=1
    print('Two marked neighbors, both terminal orientations:',tested,'triples.')
    # Strip a terminal and its successive marked neighbors on one side.
    groups={'PN':'P3P','NP':'P3P','NN':'P3P','PPP':'3PP','PPN':'3PP',
            'PPPP':'P3P','PPPN':'P3P'}
    tested=0
    for w,pattern in groups.items():
        for left in (True,False):
            if w=='PPP' and not left:continue
            if len(w)==4 and left:continue
            for i,j,y in cube(pattern):
                assert not danger(i,j,y,w,left)
                tested+=1
    print('One-sided removals:',tested,'triples.')
    # Two P inputs immediately after the B0 terminal. The nonadjacent case
    # puts a new input at a vertex joining the two exposed positions.
    assert all(not danger(i,j,y,'PP',True)for i,j in chain('P')for y in Q)
    print('Two P inputs and separated endpoints:',len(chain('P'))*len(Q),'triples.')
    safe={(i,j,y)for i,j,y in product(I,repeat=3)if not danger(i,j,y,'PP',True)}
    equal={(a,y)for i,j,k in W for a in M[k]for y in I if (i,j,y)in safe}
    adjacent={(a,b,y)for i,h,k in W for j,v,l in W if v in M[h]
              for a in M[k]for b in M[l]for y in I if (i,j,y)in safe}
    assert len(equal)==484 and set(cube('0P'))<=equal
    assert len(adjacent)==7944 and set(cube('3PP'))<=adjacent
    print('Coincident and adjacent endpoints, relation sizes:',len(equal),len(adjacent))
    print('All checks passed.')

if __name__=='__main__':main()
