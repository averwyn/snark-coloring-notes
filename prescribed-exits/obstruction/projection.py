"""Two-terminal projection and frame eligibility. Files are data, not code."""
from check import *
from pathlib import Path
T=4126653
def connected(n,E):
    L=[0]
    seen={0}
    for u in L:
        for x,y in E:
            if u in (x,y):
                v=x+y-u
                if v not in seen:L.append(v);seen.add(v)
    return len(seen)==n
for s,x in ((C,[(0,1)]),(O,[(0,1)]),(F,[(0,1),(2,3)])):
    n=ord(s[0])-63
    e=edges(s)
    need(connected(n,e))
    need(all(connected(n,e[:i]+e[i+1:]+x)for i in range(len(e))))
print("All three ingredients meet the bypass tests.")
def transpose(r):
    return rel((j,i)for i in N for j in bits(r[i]))
for file,n in [('profiles.txt',131),('seed218.txt',218),('a14.txt',134)]:
    lines=(Path(__file__).resolve().parents[1]/'tables'/file).read_text("ascii").splitlines()
    need(len(lines)==n)
    for row in lines:
        tag,name,count,*raw=row.split()
        z=tuple(map(int,raw))
        need(len(z)==22 and sum(a.bit_count()for a in z)==int(count))
        for R in (z,transpose(z)):
            for source,mask in ((2063358,P),(1048542,4122429)):
                need(image(M,source)==mask)
                need(image(R,source)&T==T)
    print(file,n,'rows, both directions and both inputs contain',T)
for branch,count in [('frames',74),('ring',175),('alternate',89)]:
    rows=(Path(__file__).resolve().parents[1]/branch/'basis.txt').read_text('ascii').splitlines()
    sets=[tuple(map(int,r.split()[-22:]))for r in rows if branch=='ring' or r.split()[0]=='13']
    need(len(sets)==count)
    for z in sets:
        for R in (z,transpose(z)):
            for source in (2063358,1048542):need(image(R,source)&T==T)
    print(branch,count,'ordinary rows send at least',T,'in both directions.')
first=(Path(__file__).resolve().parents[1]/'frames'/'basis.txt').read_text('ascii').splitlines()
for line in first:
    if line.split()[0]=='13':
        z=tuple(map(int,line.split()[-22:]))
        need(any(all(not x&~y for x,y in zip(r,z))for r in sets))
print("All 74 original ordinary rows are covered by the enlarged certificate.")

