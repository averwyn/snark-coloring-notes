# SPDX-License-Identifier: MIT
"""Local computations for the region at x and y (Section 22)."""
from itertools import product
from LocalWords import Diagram, bits, S

def check(D, values, marks=()):
    pos = {i:x for i,x in enumerate(values) if x}
    for row, sums in D.solutions(''.join(D.vertices),pos):
        if D.accepts(row,sums,marks):
            return True
    return False

four = Diagram('px xu uv','ppxuvv')
for a,g,h in bits(3):
    B = -a if a==g==h else a
    assert check(four,[B,B,0,a,g,h])
three = Diagram('px xu','ppxuu')
edge = Diagram('gj','ggjj')
for a,s in bits(2):
    for c,d in product('PN', repeat=2):
        for V in S:
            if c==d=='P' and V==s:
                continue
            assert check(edge,[V,0,s,0],((1,c),(3,d)))
            assert check(three,[a,a,0,a,V])
px = Diagram('px','ppxx')
for b,c,U in bits(3):
    assert check(px,[b,c,U,-U*b*c])
four2 = Diagram('xp pa am','xxpamm')
for C,D,E in bits(3):
    U,t = (-D,C) if D==E else (-C,-C)
    assert check(four2,[U,t,C,U,D,E])
three2 = Diagram('ma ay','mmayy')
for T,D,E in bits(3):
    if D==E==T:
        continue
    U = T if D==E else -T
    assert check(three2,[D,E,U,T,-U])
print('Four-vertex paths 8 + 8, marked trials 28, px 8, may 6. OK')
