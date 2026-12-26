"""Recompute template legality and all DIMACS clauses without a SAT solver."""
from pathlib import Path
from itertools import combinations, product
import sys


def require(ok):
    if not ok:
        raise ValueError("certificate mismatch")


def load():
    states=[]
    for bit in (0,1):
        for degree in range(4):
            if not 0<=degree-bit<=2:
                continue
            cap=5 if degree in (1,2) else 1
            states.extend((bit,degree,a) for a in range(cap))
    bare=[]
    for c,d,h in states:
        mask=0
        for i,(q,k,z) in enumerate(states):
            if c==q and d!=k and (d in (0,3) or k in (0,3) or h+z>=5):
                mask|=1<<i
        bare.append(mask)
    data=[(True,bare)]
    for line in Path("profiles.txt").read_text().splitlines():
        t,tag,cnt,*rows=line.split()
        masks=[int(r) for r in rows]
        require(t in ('0','1') and len(masks)==22)
        require(all(0<=r<1<<22 for r in masks))
        require(sum(r.bit_count() for r in masks)==int(cnt))
        data.append((t=='1',masks))
    data.sort(key=lambda t:sum(m.bit_count() for m in t[1]))
    require(len(data)==78 and data[0]==(True,bare))
    # Independently enumerate the incidence triples and order them as in the templates.
    vertices=[]
    for w in product(range(22),repeat=3):
        terms=[states[i] for i in w]
        bits,degrees,caps=map(tuple,zip(*terms))
        d=sum(bits)
        if degrees!=(d,d,d):continue
        if d in (1,2) and (sum(caps)!=4 or 0 not in caps):continue
        vertices.append((bits,caps,w))
    vertices=[w for _,_,w in sorted(vertices)]
    require(len(vertices)==74)
    return vertices,data


def verify(kind):
    vertices,data=load()
    if kind=='tetrahedron':
        n=4
        connected=lambda a,b:True
    elif kind=='bipartite':
        n=6
        connected=lambda a,b:a<3<=b
    elif kind=='prism':
        n=6
        connected=lambda a,b:(a//3==b//3 or b-a==3)
    else:
        raise ValueError(kind)
    E=[(i,j) for i,j in combinations(range(n),2) if connected(i,j)]
    ports=[[e for e in E if v in e] for v in range(n)]
    require(all(len(p)==3 for p in ports))
    r=len(data)
    def number(e,p): return 1+r*E.index(e)+p
    cnf=[]
    for e in E:
        lits=[number(e,p) for p in range(r)]
        cnf.append(lits)
        cnf.extend([[-x,-y] for x,y in combinations(lits,2)])
    cnf.append([number(e,p) for p,(proper,_) in enumerate(data) if not proper for e in E])
    for a,b,c in combinations(range(n),3):
        tri=[(a,b),(b,c),(a,c)]
        if all(e in E for e in tri):
            cnf.append([-number(e,0) for e in tri])
    gates={}
    rows=Path(kind+'.txt').read_text().splitlines()
    for line in rows:
        ids=list(map(int,line.split()))
        require(len(ids)==n and all(0<=i<len(vertices) for i in ids))
        selected=[vertices[i] for i in ids]
        disjunction=[]
        for e in E:
            u,v=e
            i=selected[u][ports[u].index(e)]
            j=selected[v][ports[v].index(e)]
            unavailable=tuple(number(e,x) for x,(_,M) in enumerate(data) if (M[i]>>j)&1==0)
            if not unavailable:continue
            require(len(unavailable)<r)
            if unavailable not in gates:
                gates[unavailable]=len(E)*r+1+len(gates)
                cnf.append([-gates[unavailable],*unavailable])
            disjunction.append(gates[unavailable])
        cnf.append(disjunction)
    with open(kind+'.cnf',encoding='ascii') as fp:
        require(fp.readline().split()==['p','cnf',str(r*len(E)+len(gates)),str(len(cnf))])
        for row in cnf:
            require(list(map(int,fp.readline().split()))==row+[0])
        require(fp.read()=='')
    print(kind,len(rows),'templates',len(gates),'gates',len(cnf),'clauses verified')


if __name__=='__main__':
    for kind in sys.argv[1:] or ['tetrahedron','bipartite','prism']:
        verify(kind)
