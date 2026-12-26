"""A small certificate for substituting the 13-vertex graph at a vertex set."""
from itertools import product
from plain.check import validate, graph, tait, need, bound, enumerate_bits
E=graph("LC\x60QPW_C?C?F?M")
A=validate(E)
S=[(b,d,h) for b in (0,1) for d in range(b,b+3) for h in range(5 if d%3 else 1)]
def fast():
    # Enumerate by propagating finite local choices from the two saturated
    # positions. Every stored string is a direct bit certificate.
    sig={}
    for i in range(3):
        for bits in product(range(2),repeat=3):
            order=[v for v in range(3) if v!=i]+[i]
            while len(order)<13:
                order.append(max((v for v in range(3,13) if v not in order),
                                 key=lambda v:len(A[v]&set(order))))
            d={}
            vals={}
            def rec(m):
                if m<13:
                    v=order[m]
                    for x in product(range(2),repeat=len(A[v])):
                        if v<3 and v!=i and set(x)!={bits[v]}:continue
                        q=sum(x)+(bits[v] if v<3 else 0)
                        if v==i and q%3==0:continue
                        z=dict(zip(sorted(A[v]),x))
                        if any(q==d[w] or vals[w][v]!=z[w] for w in A[v] if w in d):continue
                        d[v]=q
                        vals[v]=z
                        rec(m+1)
                        del d[v],vals[v]
                    return
                if bound(A,d)>5:return
                path=[i]
                for v in path:
                    for w in A[v]:
                        if d[w] in (1,2) and w not in path:path.append(w)
                cap=5-len(path) if sum(d[v]%3!=0 for v in A[i])<2 else 0
                key=(i,bits,d[i])
                st="".join(str(vals[x][y]) for x,y in E)
                if key not in sig or sig[key][0]<cap:sig[key]=cap,st
            rec(0)
    return sig
if __name__=="__main__":
    need(not tait(E))
    full=enumerate_bits(A,E)
    need(set(full)==set(product(range(1,8),range(8))))
    filled=E+[(i,13)for i in range(3)]
    cuts=[sum(((mask>>u)^(mask>>v))&1 for u,v in filled) for mask in range(1,1<<13)]
    need(min(cuts)==3)
    print("Three-edge-connected closure checked on",len(cuts),"cuts.")
    sig=fast()
    n=0
    for r in range(3):
        for j in range(1,21):
            b,d,h=S[j]
            minority=(b,d) in [(1,1),(0,2)]
            for y,z in product(range(2),repeat=2):
                bits=list((y,z))
                bits.insert(r,b)
                bits=tuple(bits)
                if (r==2 and y==z and h>=2) or (r!=2 and (y==z)==minority and h>=1):
                    need((r,bits,3-d) in sig and sig[r,bits,3-d][0]+h>=5)
                    n+=1
    print("Conditional mixed contacts passed",n,"tests and",len(sig),"exact boundary records.")
