"""Direct bit model for input X=P and the failed trial 7.
No incidence tables are used. Only regeneration of RUP needs python-sat.
"""
from itertools import product
from pathlib import Path
import sys
here=Path(__file__).resolve().parent

def need(x):
    if not x:
        raise ValueError("bad graph or certificate")

def formula():
    E=[tuple(map(int,row.split()))for row in (here/"G60.txt").read_text("ascii").splitlines()]
    need(len(E)==89 and E==sorted(set(E)))
    adj=[{} for _ in range(60)]
    for j,(u,v) in enumerate(E,1):
        need(0<=u<v<60)
        adj[u][v]=adj[v][u]=j
    # Edge bits 1..89. Free bits 90,91 at input and exit respectively.
    # S(x) means saturated, D(x,t) asserts a particular sum.
    def S(x):return 92+x
    def D(x,t):return 152+4*x+t
    C=[]
    costs=[]
    for x in range(60):
        q=list(adj[x].values())
        if x in (0,59):q.append(90+(x==59))
        need(len(q)==3)
        for b in product((0,1),repeat=3):
            t=sum(b)
            L=[-i if j else i for i,j in zip(q,b)]
            C.append(L+[D(x,t)])
            C.append(L+[(1 if t in (0,3) else -1)*S(x)])
            if x==59:
                # M[7] means bit 0, sum 0 or sum 1 with capacity 4.
                if b[-1] or t>1:C.append(L)
                elif t==1:
                    for y in adj[x]:C.append(L+[S(y)])
            if x==0 and t in (1,2):
                minority=(b[-1]==1 and t==1) or (b[-1]==0 and t==2)
                costs.append((L,1 if minority else 2))
                # A positive boundary demand needs at most one mixed neighbour.
                C.append(L+[S(y)for y in adj[x]])
        C.append([S(x)]+[S(y)for y in adj[x]])
    for x,y in E:
        for t in range(4):C.append([-D(x,t),-D(y,t)])
    def walk(p):
        x=p[-1]
        if len(p)==6 or (len(p)>2 and p[0] in adj[x]):
            C.append([S(y)for y in p])
            return
        if p[0]==0:
            for L,h in costs:
                if len(p)+h>5:
                    C.append(L+[S(y)for y in p[1:]])
        for y in adj[x]:
            if y not in p:walk(p+[y])
    for x in range(60):walk([x])
    return C

def main():
    C=formula()
    m=max(abs(x)for row in C for x in row)
    text=f'p cnf {m} {len(C)}\n'+''.join(' '.join(map(str,row))+' 0\n'for row in C)
    path=here/'bad7.cnf'
    if sys.argv[1:]==['--produce']:
        from pysat.solvers import Glucose4
        with Glucose4(bootstrap_with=C,with_proof=True)as solver:
            need(solver.solve() is False)
            proof=solver.get_proof()
            need(proof and '0' in proof)
            (here/'bad7.rup').write_bytes(('\n'.join(proof)+'\n').encode('ascii'))
            path.write_bytes(text.encode('ascii'))
    else:need(len(sys.argv)==1)
    need(text==path.read_text('ascii'))
    print('Rebuilt bad7.cnf matches.',m,'variables,',len(C),'clauses.')
if __name__=='__main__':main()
