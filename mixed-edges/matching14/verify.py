"""Arbitrary matching of direct edges. Python 3.10+ and C++20."""
from pathlib import Path
import os,sys,tempfile,subprocess
from itertools import product,combinations_with_replacement as pairs
from functools import lru_cache

base=Path(__file__).resolve().parent
def need(x):
    if not x:raise ValueError('failed check')
def recompute():
    def run(*args,stdout=None):
        subprocess.run(args,stdout=stdout,cwd=base,check=True)
    with tempfile.TemporaryDirectory() as d:
        def build(name):
            f=Path(d)/(name+'.exe')
            run(os.environ.get('CXX','g++'),'-std=c++20','-O3',base/(name+'.cpp'),'-o',f)
            return f
        src=Path(d)/'seed.txt'
        dst=Path(d)/'export.txt'
        generator=build('seed5')
        export=build('export')
        with src.open('wb') as f:run(generator,'14',stdout=f)
        with dst.open('wb') as f:run(export,src,stdout=f)
        need(dst.read_text('ascii').splitlines()==(base/'a14.txt').read_text('ascii').splitlines())
        print('Rebuilt 67 seed records through order 14 and their two orientations.')
        if '--full' in sys.argv:
            with src.open('wb') as f:run(generator,'18',stdout=f)
            need(src.read_text('ascii').splitlines()==(base/'seed5.txt').read_text('ascii').splitlines())
            print('Rebuilt 109 retained seed records through order 18.')
        else:src=base/'seed5.txt'
        with dst.open('wb') as f:run(export,src,stdout=f)
        need(dst.read_text('ascii').splitlines()==(base/'seed218.txt').read_text('ascii').splitlines())
        print('Re-exported all 218 orientations, checking the Tait flags.')

states=[(b,d,h) for b in range(2) for d in range(b,b+3)for h in range(5 if d%3 else 1)]
words=[]
for x in product(range(22),repeat=3):
    (a,d,h),(b,e,k),(c,f,t)=(states[s]for s in x)
    if d==e==f==a+b+c and (not d%3 or (h+k+t==4 and min(h,k,t)==0)):words.append(x)
need(len(words)==74)
def physical(i,j):
    (a,d,h),(b,e,k)=states[i],states[j]
    return a==b and d!=e and (not d%3 or not e%3 or h+k>=5)
C=tuple(sum(1<<j for j in range(22)if physical(i,j))for i in range(22))
Q0,Q1=C[0],C[21]
Q=Q0|Q1
P=3995577
masks=(2096897, 4193793, 2156542, 2148351, Q,P,Q0,Q1)
bare={Q0,Q1}
need((Q0,Q1,Q)==(2046,2095104,2097150))

def below(M,N):
    return all(not (s&~t)for s,t in zip(M,N))
def transpose(M):
    return tuple(sum(1<<i for i,x in enumerate(M) if x>>j&1)for j in range(22))
def records_from(name):
    records=[]
    for line in (base/name).read_text('ascii').splitlines():
        _,_,n,*data=line.split()
        a=tuple(map(int,data))
        need(len(a)==22 and all(0<=v<1<<22 for v in a) and sum(x.bit_count() for x in a)==int(n))
        records.append(a)
    return records
def read():
    a=records_from('a14.txt')
    b=records_from('seed218.txt')
    need(len(a)==134 and len(b)==218)
    R={i:b[i-1]for i in (13,15,17,18,19,21,33,35,41,55,57,123,127,129,215,216)}
    R.update({329:a[28],330:a[29]})
    split=[tuple(y if x>>i&1 else 0 for i in range(22))for x,y in [(Q,Q),(Q,P),(P,Q)]]
    def covered(t):return any(below(m,t)for m in list(R.values())+split)
    need(all(map(covered,a)))
    missing=[i for i,t in enumerate(b,1)if not covered(t)]
    need(missing==[3,4,25,26,139,140])
    flags=[int(line.split()[0])for line in (base/'seed218.txt').read_text('ascii').splitlines()]
    need(flags.count(0)==80 and flags.count(1)==138 and all(flags[i-1]==1 for i in missing))
    print('Uncovered rows of seed218, all Tait:',missing)
    need(all(transpose(m) in R.values()for m in R.values()))
    for m in R.values():
        for v in [0,21]:
            need(any(not x&~m[v] for x in masks if x not in bare))
    print('All 134 oriented records contain one of 18 representatives or three rectangles. Checked the six ordinary masks.')
    return R
@lru_cache(None)
def out(x,y):
    return sum(1<<k for k in {k for i,j,k in words if x>>i&1 and y>>j&1})
def image(x,m):
    z=0
    while x:
        v=x&-x
        z|=m[v.bit_length()-1]
        x-=v
    return z

def paths(R):
    for a,b,c in pairs(masks,3):
        if sum(v in bare for v in (a,b,c))<=1:need(out(a,b)&c)
    end={(a,b):(out(a,b),a not in bare and b not in bare) for a,b in pairs(masks,2)if a not in bare or b not in bare}
    bad={(2096897,2156542),(2096897,Q0),(4193793,Q0),(2156542,Q1),
         (2148351,Q1)}
    good=set(end)-bad
    need(len(bad)==5 and bad<=set(end) and all(not {Q,P}&set(pair) for pair in bad))
    M=R|{0:C}
    def ok(i,j,a,b):
        return any((x,y) in good or (y,x) in good
                   for x in masks if (x in bare)==(i==0) and not x&~M[i][a]
                   for y in masks if (y in bare)==(j==0) and not y&~M[j][b])
    count=0
    for i,j in pairs(M,2):
        if i or j:
            need(any(all(ok(i,j,a,a^s)for a in (0,21)) for s in (0,21)))
            count+=1
    print('Verified a sufficient parity for',count,'endpoint types.')
    queue=list({end[p] for p in good})
    seen=set(queue)
    while queue:
        x,allow=queue.pop()
        for i,m in (R|{0:C}).items():
            if not i and not allow:continue
            y=image(x,m)
            for z,k in end.values():
                if i or k:need(y&z)
            for a in masks:
                if not i and a in bare:continue
                p=out(y,a),bool(i and a not in bare)
                if p not in seen:
                    seen.add(p)
                    queue.append(p)
    print('Verified isolated triples and',len(seen),'reachable path states.')

def mul(x,y):return tuple(image(v,y)for v in x)
def minimal(L):
    Q={}
    for x in sorted(set(L),key=lambda x:sum(y.bit_count()for y in x)):
        v=sum(y<<(22*i)for i,y in enumerate(x))
        t=~v
        if not any(z&t==0 for z in Q):Q[v]=x
    return list(Q.values())
def cycles(R):
    steps={(a,b):[]for a,b in product(range(2),repeat=2)}
    for k,M in (R|{0:C}).items():
        for d in masks:
            for prev in [0,1]:
                if prev+(k==0)+(d in bare)>1:continue
                n=tuple(image(out(1<<i,d),M)for i in range(22))
                steps[prev,int(k==0)].append(n)
    steps={k:minimal(z)for k,z in steps.items()}
    front=steps
    for i in range(16):
        print('Cycle antichains',i+1,[len(x) for x in front.values()])
        for x in [0,1]:
            need(all(any(v>>j&1 for j,v in enumerate(m))for m in front[x,x]))
        nxt={(a,b):minimal((front[a,b] if i>=2 else [])+[mul(x,y) for z in [0,1] for x in front[a,z]for y in steps[z,b]])for a,b in front}
        if i>=2 and all(set(nxt[k])==set(front[k])for k in front):return
        front=nxt
    raise ValueError('No stabilization')
if __name__=='__main__':
    need(sys.argv[1:] in ([],['--python-only'],['--full']))
    if '--python-only' not in sys.argv:recompute()
    R=read()
    paths(R)
    cycles(R)
    print('All matching checks passed.')
