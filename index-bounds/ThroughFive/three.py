# SPDX-License-Identifier: MIT
"""All labelled words for three uncut edges, all on side zero."""
from itertools import product
from pathlib import Path

def subwords(v):
    return product(*(range(n+1) for n in v))

def form(v):
    return ''.join(str(i)*n for i,n in enumerate(v))

def lists(v=(2,)*6,low=""):
    if not any(v):
        yield ()
        return
    for w in subwords(v):
        if sum(w)%3 or not any(w) or (sum(w)==3 and max(w)>1):continue
        word=form(w)
        if word<low:continue
        for rest in lists(tuple(x-y for x,y in zip(v,w)),word):
            yield (word,)+rest

def layouts():
    for W in lists():
        for v in product((0,1),repeat=5):
            p=(0,)+v
            if not any(p):continue
            m=sum(p[i]!=p[i+1] for i in range(0,6,2))
            q=0
            for w in W:
                a=sum(p[int(i)] for i in w)
                q+=min(a,len(w)-a)
            if q<m or q+m<2:break
        else:yield W

if __name__=="__main__":
    data=sorted(layouts())
    print(len(data))
    Path("three.txt").write_text(''.join('- '+' '.join(w)+'\n' for w in data),encoding="ascii")
