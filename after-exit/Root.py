# SPDX-License-Identifier: MIT
"""Verify the exit criterion, the singleton step, and a possible root."""
from itertools import product
from CheckR import STATES, WORDS, okmark, compat

ALL = set(range(22))
P, N = ({i for i in ALL if okmark(i,k)} for k in "PN")
T = {0,21}
Q = ALL-T
def exterior(W):
    return {j for j in ALL if any(compat(i,j) for i in W)}
assert 3 in P & N and exterior({3}) == {0,9,10} <= (P & N)
def choices(x,y):
    return {c for a,b,c in WORDS if a in x and b in y}
for x,y in product((P,N), repeat=2):
    assert exterior(choices(x,y)) == ALL
assert exterior(choices(Q,Q)) == P|N
for x,y,z in product((P,N,Q),repeat=3):
    assert choices(x,y) & z
def major(i):
    b,d,h = STATES[i]
    return b == int(d==2)
expected = {(4,3):P,(3,4):N,(4,4):P|N}
for (a,b), offer in expected.items():
    # Both bits for each maximum by complementation.
    att = {i for i in Q if STATES[i][2] == (a if major(i) else b)}
    below = {i for i in Q if STATES[i][2] <= (a if major(i) else b)}
    assert exterior(att) == exterior(below) == offer
    assert exterior(att | T) == ALL
print('Exit maxima 3, singleton offers 5, root triples 27, exterior state 3. OK')
