# SPDX-License-Identifier: MIT
"""Audit the local tables and small Tait fallback against direct enumeration.

Usage. python -B CheckTables.py [path to local.hpp] [path to tait.hpp]
Only a C++20 compiler, Python 3.10+ and their standard libraries are needed.
"""
import os
from itertools import product, combinations, permutations
from pathlib import Path
import subprocess
import tempfile
import sys

if not __debug__:
    raise RuntimeError('Use Python with assertions enabled.')


DRIVER = r"""
#include "ONE"
#include "TWO"
int main(){
    initrules();
    for (int s=0;s<2;++s)
      for (int m=0;m<216;++m) std::cout<<"P "<<s<<" "<<m<<" "<<trirow[s][m]<<"\n";
    for (int t=3;t<=MAXBOUND;++t){
      for (int m=0;m<(1<<t);++m){
        if((t-2*pc(m))%3!=0)continue;
        State g; Block b;
        for(int i=0;i<t;++i)b.v.push_back(g.add((m>>i)&1));
        b.bit=0;g.z.push_back(b);
        auto X=Tait(g).patterns(b);
        for(auto &family:X){
           std::cout<<"F "<<t<<" "<<m;
           for(auto &w:family){std::cout<<" ";for(int c:w)std::cout<<c;}
           std::cout<<"\n";
        }
      }
    }
    for(int n=3;n<=6;++n){
       std::cout<<"S "<<n<<" ";
       for(int m=0;m<(1<<(n*(n-1)/2-3));++m){
         Tait::SAT a;
         for(int i=0;i<n;++i)a.var();
         a.at[0]={0,1,2};
         int k=0;
         for(int j=3;j<n;++j)for(int i=0;i<j;++i,++k)if((m>>k)&1)a.neq(i,j);
         std::cout<<(a.solve(1)?"1":"0");
       }
       std::cout<<"\n";
    }
}
"""


def cpp(one, two):
    src = DRIVER.replace('MAXBOUND', str(MAXBOUND))
    src = src.replace('#include "ONE"', one.read_text(encoding='utf-8'))
    src = src.replace('#include "TWO"', two.read_text(encoding='utf-8'))
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/'CheckTables.exe'
        subprocess.run([os.environ.get('CXX','g++'),'-std=c++20','-x','c++','-','-o',str(exe)],
                       text=True, input=src, check=True, encoding='utf-8')
        return subprocess.check_output([str(exe)], text=True).splitlines()


def triple(s, bits, degrees):
    if sum(bits) not in degrees:
        return 0  # literal-vertex substitution
    target = (s+sum(bits))%2
    pins = [i for i,d in enumerate(degrees) if d%2==target]
    if len(pins)>2:
        return -1
    for i in pins:
        sums = {bits[i]+a+b for a,b in product((0,1), repeat=2)}
        if not any(d%2==target and d!=degrees[i] for d in sums):
            return -1
    bad = 0
    for j in range(3):
        other = [i for i in range(3) if i!=j]
        for f in range(2):
            d = f + sum(bits[i] for i in other)
            if d in (degrees[i] for i in other):
                continue
            if (f,d) != (bits[j],degrees[j]):
                break
        else:
            bad += 1<<j
    return bad


def partitions(t, m):
    # Opposite pairs represent one closure edge, triples one new star.
    a = tuple(i for i in range(t) if (m>>i)&1)
    b = tuple(i for i in range(t) if not ((m>>i)&1))
    if len(a)<len(b):
        a,b=b,a
    for matched in permutations(a,len(b)):
        pairs = tuple(zip(b,matched))
        rest = tuple(i for i in a if i not in matched)
        assert len(rest) in (0,3,6)
        if len(rest)==6:
            for other in combinations(rest[1:],2):
                t1=(rest[0],)+other
                t2=tuple(i for i in rest if i not in t1)
                yield a,pairs,(t1,t2)
        else:
            yield a,pairs,(rest,) if rest else ()


def canonical(word):
    # Partition of indices by colors, labeled by first occurrence.
    return ''.join(str(list(dict.fromkeys(word)).index(v)) for v in word)


def families(t,m):
    fams=set()
    words=set(map(canonical, product('012', repeat=t)))
    for a,pairs,triples in partitions(t,m):
        admissible = {w for w in words
                      if all(w[i]==w[j] for i,j in pairs)
                      and all(len({w[i] for i in star})==3 for star in triples)}
        for u,v in combinations(a,2):
            good=frozenset(w for w in admissible if w[u]!=w[v])
            assert good
            fams.add(good)
    return fams


def colorable(n,m):
    edges = [(i,j) for j in range(3,n) for i in range(j)]
    for tail in product(range(3),repeat=n-3):
        col=(0,1,2)+tail
        if all(col[i]!=col[j] for k,(i,j) in enumerate(edges) if (m>>k)&1):
            return '1'
    return '0'


def audit(one, two):
    observed = {}
    rows = {}
    sat = {}
    for line in cpp(one,two):
        kind,t,m,*out=line.split()
        if kind=='P':
            rows[int(t),int(m)] = int(out[0])
        elif kind=='F':
            observed.setdefault((int(t),int(m)),set()).add(frozenset(out))
        elif kind=='S':
            sat[int(t)]=m
        else:
            raise ValueError(kind)
    predicted = {}
    for bits in product((0,1),repeat=3):
        for other in product(range(3),repeat=3):
            totals=tuple(b+r for b,r in zip(bits,other))
            m=sum((b+2*r)*6**i for i,(b,r) in enumerate(zip(bits,other)))
            for s in range(2):
                predicted[s,m]=triple(s,bits,totals)
    assert predicted == rows
    print('Three-position table entries',len(rows))
    pairs = {(t,m) for t in range(3,MAXBOUND+1) for m in range(1<<t) if (t-2*m.bit_count())%3==0}
    assert pairs == set(observed)
    for key in sorted(pairs):
        expected = families(*key)
        assert expected == observed[key], (key,expected^observed[key])
    print('Tait side strings',len(pairs),'families',sum(map(len,observed.values())))
    assert set(sat) == set(range(3,7))
    for n in sat:
        limit = 1<<(n*(n-1)//2-3)
        assert ''.join(colorable(n,m) for m in range(limit)) == sat[n]
    print('Three-colorability tests',sum(map(len,sat.values())))
    print('Table checks passed.')


if __name__=='__main__':
    MAXBOUND = int(os.environ.get('CHECK_TAIT_UP_TO','6'))
    assert 3 <= MAXBOUND <= 8
    if len(sys.argv)==1:
        where=Path(__file__).resolve().parent
        if (where/'local.hpp').exists():
            audit(where/'local.hpp',where/'tait.hpp')
        elif (where.parent/'release/local.hpp').exists():
            audit(where.parent/'release/local.hpp',where.parent/'release/tait.hpp')
        else:
            audit(where.parent/'bias.hpp',where.parent/'univ.hpp')
    elif len(sys.argv)==3:
        audit(Path(sys.argv[1]),Path(sys.argv[2]))
    else:
        raise SystemExit('Specify either no headers or two headers.')
