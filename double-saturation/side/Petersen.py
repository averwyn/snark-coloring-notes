"""Independent bit and graph checks for Petersen.md. Python 3.9+, standard library."""
from collections import Counter
from itertools import permutations, product

J = [(0,2),(0,3),(1,4),(1,5),(2,6),(4,6),(2,7),(5,7),(3,8),(4,8),
     (7,8),(3,9),(5,9),(6,9)]
S = [(b,d,h) for b in range(2) for d in (b,b+1,b+2)
     for h in range(3 if d % 3 else 1)]


def sat(s):
    return s[1] % 3 == 0


def majority(s):
    return s[0] == (s[1] - 1)


def link(s,t):
    return (s[0]==t[0] and s[1]!=t[1] and
            (sat(s) or sat(t) or s[2]+t[2]>=3))


def witnesses():
    good = {}
    for bits in product(range(2),repeat=16):
        d = [*bits[:2]]+[0]*8
        for (i,j),b in zip(J,bits[2:]):
            d[i]+=b
            d[j]+=b
        if any(d[i]==d[j] for i,j in J):
            continue
        deg=Counter(k for i,j in J if d[i]%3 and d[j]%3 for k in (i,j))
        if any(n>1 for n in deg.values()):
            continue
        key=tuple((bits[i],d[i],2-deg[i] if d[i]%3 else 0) for i in (0,1))
        good.setdefault(key,bits)
    return good


def rule(s,t):
    if sat(s) or sat(t):
        if sat(t):
            t,s=s,t
        return sat(t) or t[2]>=1 or s[0]==t[0]
    h,k=sorted((s[2],t[2]))
    if h==0:
        return k==2 and s[0]==t[0]
    return majority(s)!=majority(t) or (k==2 and s[0]==t[0])


def tables():
    good=witnesses()
    print('J witnesses',len(good))
    for pair,bits in sorted(good.items()):
        print(tuple(S.index(x) for x in pair),''.join(map(str,bits)))
    A={}
    for s,t in product(S,repeat=2):
        for (u,v),bits in good.items():
            if link(s,u) and link(t,v):
                A[s,t]=bits
                break
    mismatches=[(S.index(s),S.index(t),rule(s,t))
                for s,t in product(S,repeat=2) if ((s,t) in A)!=rule(s,t)]
    print('pairs',len(A),'mismatches',mismatches)
    assert not mismatches
    return A


def make(cycles,matching):
    V={u for C in cycles for u in C}
    assert len(V)==sum(map(len,cycles))
    M={u:v for e in matching for u,v in (e,e[::-1])}
    assert len(M)==2*len(matching)
    cyc={u:i for i,C in enumerate(cycles) for u in C}
    for u,v in M.items():
        if cyc[u]==cyc[v]:
            C=cycles[cyc[u]]
            assert (C.index(u)-C.index(v))%len(C) not in [0,1,2,len(C)-1,len(C)-2]
    return V,M


def selectors(cycles,M,r=None,saturated=None):
    options=[]
    for C in cycles:
        if len(C)%2:
            choices=[]
            for i in range(len(C)):
                for j in (1,-1):
                    D=C[i::j] + (C[:i] if j==1 else C[i+1:][::-1])
                    if r in C and (r in D[:2] or (D.index(r)%2==0)!=saturated):
                        continue
                    choices.append(D)
        else:
            choices=[C]
            if r in C and (C.index(r)%2==0)!=saturated:
                choices=[C[1:]+C[:1]]
        options.append(choices)
    for oriented in product(*options):
        forbidden={v for C in oriented if len(C)%2 for v in C[:2]}
        if not any(M.get(C[0]) in forbidden for C in oriented if len(C)%2):
            yield oriented


def pairs_and_bits(cycles,M,inputs):
    # Enumerate the A/B orientations and solve the dependency digraph
    # from sinks. No use is made of the independent transversal theorem.
    P={i:C[0] for i,C in enumerate(cycles) if len(C)%2}
    Q={i:cycles[i][1] for i in P}
    inv={v:i for i,v in Q.items()}
    pairs=[(i,inv[M[q]]) for i,q in Q.items() if M.get(q) in inv and i<inv[M[q]]]
    both={i for i in P if P[i] not in M and Q[i] not in M}
    S={u for C in cycles for u in C[(2 if len(C)%2 else 0)::2]}
    for selected in product(*pairs):
        B=set(selected)|{i for i in both if inputs[P[i]]==inputs[Q[i]]}
        changing={v for i in B for v in (cycles[i][-1],cycles[i][2])}
        fixed={v:0 for v in S-changing}
        b={}
        while len(b)<len(P):
            done=len(b)
            for i,p in P.items():
                if i in b:
                    continue
                if p not in M:
                    b[i]=0
                elif M[p] not in S:
                    b[i]=1
                elif M[p] in fixed:
                    b[i]=fixed[M[p]]
                else:
                    continue
                if i in B:
                    fixed[cycles[i][-1]]=b[i]
                    fixed[cycles[i][2]]=1-b[i]
            if len(b)==done:
                break
        if len(b)==len(P):
            return P,Q,B,fixed,b
    raise AssertionError('no dependency ordering')


def build(cycles,M,inputs,A):
    P,Q,B,fixed,b=pairs_and_bits(cycles,M,inputs)
    E=[]
    third=dict(fixed)
    caps={v:0 for v in fixed}
    for i,p in P.items():
        third[p]=b[i]
        third[Q[i]]=b[i] if i in B else 1-b[i]
        caps[p],caps[Q[i]]=0,1
        E.append((p,Q[i],1-b[i] if i in B else 1))
    for C in cycles:
        for u,v in zip(C,C[1:]+C[:1]):
            if u in fixed or v in fixed:
                E.append((u,v,fixed.get(u,fixed.get(v))))
        for j,v in enumerate(C):
            if v not in third:
                near=[fixed[C[j-1]],fixed[C[(j+1)%len(C)]]]
                assert min(near)==0
                third[v]=third[M[v]] if max(near)==1 and M.get(v) in Q.values() else 1
                caps[v]=2
    d=dict(third)
    for u,v,t in E:
        d[u]+=t
        d[v]+=t
    state={u:(third[u],d[u],caps[u]) for u in d}
    n=max(d)+1
    for u,v in M.items():
        if u<v:
            bits=A[state[u],state[v]]
            E.extend([(u,n,bits[0]),(v,n+1,bits[1])])
            E.extend((x+n,y+n,t) for (x,y),t in zip(J,bits[2:]))
            n+=10
    return E,{v:t for v,t in third.items() if v not in M}


def inspect(E,ports,inputs,r=None,saturated=None):
    # Recompute every sum and every mixed component of the expanded graph.
    adj={}
    d=Counter(ports)
    for u,v,t in E:
        for x,y in [(u,v),(v,u)]:
            d[x]+=t
            assert y not in adj.setdefault(x,set())
            adj[x].add(y)
    assert all(len(adj[v])+(v in ports)==3 for v in adj)
    assert all(d[u]!=d[v] for u,v,_ in E)
    mixed={v for v in adj if d[v]%3}
    if r is not None:
        assert (r not in mixed)==saturated
        if not saturated:
            assert not adj[r]&mixed
    todo=set(mixed)
    while todo:
        start=todo.pop()
        path={start}
        stack=[start]
        edges=charge=0
        while stack:
            v=stack.pop()
            neighbors=adj[v]&mixed
            assert len(neighbors)<=2
            edges+=len(neighbors)
            if v in inputs:
                assert len(neighbors)<=1
                charge+=1+((ports[v]==d[v]-1)==(inputs[v]=='P'))
            for w in neighbors-path:
                stack.append(w)
                path.add(w)
                todo.remove(w)
        assert edges==2*(len(path)-1)
        assert len(path)<=3 and len(path)+charge<=5


def examples(A):
    count=0
    C=[list(range(5*i,5*i+5)) for i in range(4)]
    for perm in permutations(C[1]):
        V,M=make(C[:2],list(zip(C[0],perm)))
        found=False
        for ordered in selectors(C[:2],M):
            inspect(*build(ordered,M,{},A),{})
            found=True
            count+=1
        assert found
    # Four cycles with competing directed cycles in the A/B dependency graph.
    matching=[(0,9),(5,4),(10,17),(15,12),(1,11),(6,16)]
    V,M=make(C,matching)
    inputs={v:'P' for v in V-M.keys()}
    inspect(*build(C,M,inputs,A),inputs)
    count+=1
    examples=[(C[:1],[]),(C[:2],[(0,5),(1,6),(2,7)]),
              ([list(range(6)),list(range(6,13))],[(0,6),(1,9),(3,10),(5,11)])]
    for cycles,matching in examples:
        V,M=make(cycles,matching)
        for r in V-M.keys():
            others=sorted(V-M.keys()-{r})
            for saturated in [True,False]:
                ordered=next(selectors(cycles,M,r,saturated))
                for types in product('PN',repeat=len(others)):
                    inputs=dict(zip(others,types))
                    inspect(*build(ordered,M,inputs,A),inputs,r,saturated)
                    count+=1
    print('expanded-graph checks',count)


if __name__=='__main__':
    examples(tables())

