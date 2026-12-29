# SPDX-License-Identifier: MIT
"""Enumerate the local sign choices for MarkedP.md. No graph-size cutoff.
This does not test the incidence, balanced-piece or tail theorems."""
from itertools import product
from collections import Counter
S = (-1, 1)
def signs(n):
    return product(S, repeat=n)

def mixed(*off, edges=None):
    """One mixed path, ordered and unmarked, with its off-spins."""
    assert len(off) <= 5
    assert all(len(row)+(i>0)+(i+1<len(off))==3 for i,row in enumerate(off))
    for inner in signs(len(off)-1) if edges is None else [edges]:
        sums = [sum(row)+sum(inner[max(i-1,0):i+1]) for i,row in enumerate(off)]
        if all(abs(s)==1 and (i==0 or sums[i-1]==-s) for i,s in enumerate(sums)):
            return True
    return False

def check():
    counts = Counter()
    for t,U,Hbit in signs(3):
        # s SAT. The even-tail estimate gives both L spins and one H spin.
        xp = -U if t==U else Hbit
        assert mixed([t,U,xp])
        assert (t+U+xp==xp) == (t!=U)
        counts["s saturated"]+=1
    for U,P in signs(2):
        assert mixed([-U,U,P])
        counts["s mixed"]+=1
    for U,z in signs(2):
        assert mixed([U,z],[-U,z])
        counts["a=s, m=y"]+=1
    for U,i,j in signs(3):
        assert mixed([U,-U*i*j],[i,j])
        counts["a=s, m ordinary"]+=1
    for A,B,J,K in signs(4):
        w = A+B+J+K
        for U in S:
            assert mixed([A,B],[U],[J,K]) == (abs(w+U)==5 or w==-2*U)
            counts["forward path"]+=1
    for D,J in signs(2):
        assert mixed([D,D,-D])
        assert mixed([-D,-D],[J,-J])
        assert mixed([D,D],[J],[D],[-J],[D,D], edges=(-D,-J,J,-D))
        counts["reversed layouts"]+=2
    for F,G,L,phase in signs(4):
        t = -F*G*L
        assert mixed([phase*F,phase*G],[L,t])
        counts["last attachment"]+=1
    return counts

if __name__ == "__main__":
    checks = check()
    print(dict(checks))
    print(sum(checks.values()), "local checks passed")
