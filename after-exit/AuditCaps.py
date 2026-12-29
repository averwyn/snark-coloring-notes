# SPDX-License-Identifier: MIT
"""Independent local audit. Run python -B AuditCaps.py."""
import sys
from pathlib import Path
from itertools import product, combinations
from collections import Counter
from functools import lru_cache
import FiveContacts as fc
import AdjacentOnePair as ap

S = (-1,1)
def bits(n):
    return product(S,repeat=n)

@lru_cache(None)
def path(*rows):
    assert 1 <= len(rows) <= 5
    for inner in bits(len(rows)-1):
        sums = tuple(sum(row)+sum(inner[max(0,i-1):i+1])
                     for i,row in enumerate(rows))
        if all(s == (-1)**i*sums[0] and abs(s)==1 for i,s in enumerate(sums)):
            return True
    return False

def accept(b,c,i,j,k,y,z):
    if any(path((b,c),(t,),(i,),(j,k)) and path((y,z,t)) for t in S):
        return True
    return y==z and path((-y,b,c)) and path((-y,i),(j,k))

def adjacent():
    contacts = 'bcijkyz'
    for row in bits(7):
        assert fc.success(*row)==accept(*row)
    requests=set()
    for a,d in combinations('bcijk',2):
        if a not in 'bc':
            continue
        for fixed in bits(5):
            positions = dict(zip((p for p in contacts if p not in (a,d)),fixed))
            assert any(accept(*(positions.get(p,e if p==a else f) for p in contacts))
                       for e,f in bits(2))
    count=0
    for pair,sig,queries in ap.TABLE:
        requests.add((pair,sig))
        positions = ['A' if p in pair else p for p in contacts]
        for query in queries.split():
            rest=sorted(set(positions)-set(query))
            assert len(rest)==4
            for fixed in bits(4):
                def response(e,f):
                    states=dict(zip(rest+list(query),fixed+(e,f)))
                    row=tuple(states[positions[i]]*(sig if p==pair[1] else 1)
                              for i,p in enumerate(contacts))
                    b,c,i,j,k,y,z=row
                    return accept(*row) or ('i' not in pair and b==c and j==-k and y==-z)
                assert any(response(*q) for q in bits(2))
                count+=1
    requests.update({("bc",-1),("ci",-1),("iy",-1),("ik",1)})
    for a,d in combinations(contacts,2):
        if a+d=='yz':continue
        for sig in S:
            assert any((r,sig) in requests for perm in product(('bc','cb'),('jk','kj'),('yz','zy'))
                       for r in [''.join(y for y in contacts if y in
                       {dict(zip(contacts,perm[0]+'i'+perm[1]+perm[2]))[q]for q in a+d})])
    for i,j in bits(2):
        assert path((i,i),(-i,),(i,),(j,-j))
    return count

def separate():
    n=m=0
    qspace=list(bits(3))
    for mask in range(1,256):
        admissible = {(v,v*i,v*j,v*k) for u,(i,j,k)in enumerate(qspace)
                      if mask>>u&1 for v in S}
        if any(not any(tuple(-s if d==pos else s for d,s in enumerate(q)) in admissible
                       for q in admissible)for pos in range(4)):
            continue
        n+=1
        for index in (2,3,4):
            fail=set()
            for b,c,t,y,z in bits(5):
                if not any(accept(*r[:index],t,*r[index:],y,z)
                           for r in admissible if (b,c)==r[:2]):
                    fail.add((b,c,t,y,z))
            possible=[(r,pos)for r in bits(3)for pos in range(3)if all(
                r+(y,z) not in fail or r[:pos]+(-r[pos],)+r[pos+1:]+(y,z) not in fail
                for y,z in bits(2))]
            assert possible
            m+=1
    return n,m

def outcome(b,c,d,e,y,z):
    return (any(path((b,d),(t,),(c,e)) and path((y,z,t)) for t in S)
            or (y==z and path((b,d,-y)) and path((c,e,-y))))

def distinct():
    n=0
    for b,c,r,y,z in bits(5):
        if not any(outcome(b,c,d,d*r,y,z) for d in S):
            assert r==-1 and b*c*y*z==1
            assert b!=c or y==z==-b
        n+=1
    for a,b,c,d,h,i,y,z in bits(8):
        delta=d*h*i
        s=delta*b
        assert path((b,d*s),(c*h,-c*i))
        if not outcome(a,c,s,-c,y,z):
            assert a*b*y*z==delta
            assert a*b!=delta or y==z==-a
        assert outcome(a,a,a,a,y,z)
        n+=1
    for b,c,U,t in bits(4):
        assert path((U,t),(b,c))==(t==-U*b*c)
        if b==-c:
            assert path((t,t),(b,),(t,),(c,),(t,t))
        else:
            assert path((-b,-b),(b,),(b,),(b,),(-b,-b))
        n+=1
    return n

def marks():
    n=0
    for a,b in bits(2):
        for P,Q in product('PN', repeat=2):
            def ok(i,j,e):
                A=a+i+e
                B=b+j+e
                return (abs(A)==1 and abs(B)==1 and A==-B and
                        2+int((P=='P')==(i==A))+int((Q=='P')==(j==B))<=3)
            assert any(ok(*q) for q in bits(3))==(a!=b or P!='P' or Q!='P')
            n+=1
    return n

if __name__=='__main__':
    print('Adjacent one pair',adjacent(),'separated',separate(),
          'distinct regions, shared and reversed',distinct(),'double marks',marks())
