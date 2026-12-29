"""Direct checks for Rank.md. Standard library, Python 3.9+."""
from itertools import product
from Petersen import J, witnesses, link, inspect


def audit_bound():
    # T=1 is possible at delta=3. An odd number of all marked
    # contact occurrences cannot cancel by the dual-basis argument.
    total=0
    for h in range(17):
        for k in range(1, h+6):
            for w in range(3):
                for T in range(3*k-h-w+1):
                    for v in range(3*k-h-w-T+1):
                        z=3*k-h-w-T-v
                        maxweight=4*h+T+2*v
                        # Weights here are doubled.
                        target=8*(k-1)
                        if maxweight<target or (maxweight==target and not w):
                            continue
                        delta=k-h+z
                        assert delta<=3
                        if delta==3:
                            if not w:
                                assert T<=1
                                if T:
                                    assert maxweight-1<=target
                                assert maxweight-2<=target
                                assert (T+v)%2
                            else:
                                assert maxweight==target and w==1 and T==0
                            continue
                        assert delta<=2
                        assert z<=(h+1)//2+1
                        if 2*h<=v+z:
                            assert z<=2
                        total+=1
    print('checked excess patterns',total)


def prism(m):
    k=4*m
    # k,..,2k-1 is the second ring, and 0,2k,2k+1 form the triangle.
    cycle=[0,2*k,2*k+1]+list(range(1,k))+list(range(2*k-1,k-1,-1))
    chords=[(0,2*k+1),(2*k,k-1),(k,2*k-1)]+[(i,i+k) for i in range(1,k-1)]
    assert len(cycle)==8*m+2 and len(chords)==4*m+1
    edges=list(zip(cycle,cycle[1:]+cycle[:1]))
    assert all({x,y} not in [set(e) for e in edges] for x,y in chords)
    return edges,chords


def build(m,last):
    edges,chords=prism(m)
    n=len(edges)
    avoid={x for i in [*range(1,8*m,8),n-1] for x in edges[i]}
    safe=[e for e in chords if not set(e)&avoid][:m]
    assert len(safe)==m
    other=[e for e in chords if e not in safe]
    grouped=[[e]+other[3*i:3*i+3] for i,e in enumerate(safe)]
    chord_order=[e for group in grouped for e in group]+[other[-1]]
    values=[i%2 if i%8!=1 else 0 for i in range(n)]
    values[-1]=last
    values+=[int(e not in safe) for e in chord_order]
    E=[]
    for j,(u,v) in enumerate(edges+chord_order):
        E.extend([(n+j,u,values[j]),(n+j,v,values[j])])
    new=n+len(values)
    t=new-1
    for i in range(m):
        u,v,x,y,a,b,c,d=range(new,new+8)
        new+=8
        # B-defect with external pattern 0111.
        E.append((u,v,0))
        for j in range(4):
            k=8*i+2*j+1
            E.append((n+k,u if j<2 else v,values[k]))
        # A-defect. The first end sees 00,01 and the second 01,01.
        # Keep the second end saturated with bit 1.
        E.append((x,y,1))
        for j,z in enumerate((a,b,c,d)):
            k=8*i+2*j
            ell=n+4*i+j
            E.extend([(n+k,z,values[k]),(n+ell,z,values[ell]),
                      (z,x if j<2 else y,int(j!=1))])
    r=new
    E.extend([(2*n-2,r,0),(2*n-1,r,last)])
    assert r+1==28*m+6
    return E,r,t


def check_family(m,last,W):
    E,r,t=build(m,last)
    free={r:1-last,t:1}
    inspect(E,free,{t:'N'},r,False)
    assert free[r]+last==1
    rs=(free[r],1,2)
    ts=(1,3,0)
    bits=next(bits for (s,u),bits in W.items() if link(rs,s) and link(ts,u))
    off=r+1
    E.extend([(r,off,bits[0]),(t,off+1,bits[1])])
    E.extend((off+i,off+j,b) for (i,j),b in zip(J,bits[2:]))
    inspect(E,{}, {})
    adj={v:set() for v in range(off+10)}
    for u,v,_ in E:
        adj[u].add(v)
        adj[v].add(u)
    assert len(adj)==28*m+16
    assert all(not adj[u]&adj[v] for u,v,_ in E)
    # Independent bridge check by DFS.
    disc={}
    def visit(u,parent):
        disc[u]=len(disc)
        low=disc[u]
        for v in adj[u]-{parent}:
            if v not in disc:
                below=visit(v,u)
                assert below<=disc[u]
                low=min(low,below)
            else:
                low=min(low,disc[v])
        return low
    visit(0,None)
    assert len(disc)==len(adj)


if __name__=='__main__':
    audit_bound()
    W=witnesses()
    for m,last in product(range(1,31),range(2)):
        check_family(m,last,W)
    print('checked 60 block and closed graph assignments, m=1 through 30')

