"""Build and check the DIMACS inputs for the three finite examples.
Checking the stored formulas needs only Python, no SAT software.
Use --produce only to regenerate the proofs with Python-SAT.
"""
from build import *
import sys

def setup(n,E,k):
    g=[sorted(x) for x in adjacency(n,E)]
    I={e:i for i,e in enumerate(E)}
    def idx(u,v):return I[min(u,v),max(u,v)]
    Q=[]
    if k==-1:
        for j in range(len(E)):
            bits=[3*j+i for i in range(1,4)]
            Q.append(bits); Q.extend([[-a,-b] for a,b in combinations(bits,2)])
        for u in range(n):
            for a,b in combinations(g[u],2):
                Q.extend([[-3*idx(u,a)-i,-3*idx(u,b)-i] for i in (1,2,3)])
        return Q
    m=len(E)
    def d(v,c):return 1+m+4*v+c
    def sat(v):return 1+m+4*len(g)+v
    for v in range(n):
        X=[1+idx(v,u) for u in g[v]]
        for z in product(range(2),repeat=3):
            a=[-x if i else x for i,x in zip(z,X)]
            Q.append(a+[d(v,sum(z))])
            Q.append(a+[(1 if sum(z) in [0,3] else -1)*sat(v)])
        if k>0:Q.append([sat(v)]+[sat(u) for u in g[v]])
    for u,v in E:
        for i in range(4):Q.append([-d(u,i),-d(v,i)])
    if k>=2:
        banned=set()
        def dfs(p):
            if (len(p)>2 and p[0] in g[p[-1]]) or len(p)>k:
                banned.add(tuple(sorted(p)))
                return
            for v in g[p[-1]]:
                if v not in p:dfs(p+[v])
        for v in range(n):dfs([v])
        for p in sorted(banned):Q.append([sat(v) for v in p])
    return Q


def dimacs(q):
    count=max(abs(x) for r in q for x in r)
    return f'p cnf {count} {len(q)}\n'+''.join(' '.join(map(str,r))+' 0\n' for r in q)

def main(produce):
    for (n,E),g in [(short(1),4),(ring(0),4),(longring(1),5)]:
        require(verify_graph(n,E)==g)
        base='G'+str(n)
        def fixed(file,data):
            if produce:Path(file).write_bytes(data.encode('ascii'))
            require(Path(file).read_text('ascii')==data)
        fixed(base+'.txt',edgelist(n,E))
        for k,tag in [(-1,'tait'),(4,'p4')]:
            name=base+'-'+tag
            q=setup(n,E,k)
            fixed(name+'.cnf',dimacs(q))
            if produce:
                from pysat.solvers import Glucose4
                with Glucose4(bootstrap_with=q,with_proof=True) as s:
                    require(s.solve() is False)
                    proof=s.get_proof()
                    require(proof)
                    Path(name+'.rup').write_bytes(('\n'.join(proof)+'\n').encode('ascii'))
            print(name,len(q),'clauses, DIMACS matches',flush=True)
if __name__=='__main__':
    require(sys.argv[1:] in ([],['--produce']))
    main(bool(sys.argv[1:]))
