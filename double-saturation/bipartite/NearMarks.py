"""Local tests for the nearby-mark theorem. Import the word table in Bipartite.py."""
from Bipartite import S,W,edge,sat,accepts,bits,marks,product,center
def branch(X):
    return {(i,j) for a,b,c in W if accepts(c,X) for i in range(22) for j in range(22)
            if edge(i,a) and edge(j,b)}
def main():
    count=0
    for tag in marks:
        for a,b,c,v in product(bits,repeat=4):
            if (a+b+c+v)%2:
                assert center((a,tag,b,c),1-v)
                count+=1
    assert count==16
    print('All 16 uses of the second single-row rule passed.')
    B={X:branch(X) for X in marks}
    count=0
    for X,Y,t in product(marks,marks,bits):
        attainable={j for a,b,e in W if edge(e,sat(t)) for c,d,f in W
                    if (a,c) in B[X] and (b,d) in B[Y]
                    for j in range(22) if edge(j,f)}
        needed={j for j,(bit,s,h) in enumerate(S) if h>0 and (bit==t or bit!=s-1)}
        assert needed<=attainable and len(needed)==12
        count+=len(needed)
    assert count==96
    print('All 96 four-cycle tests passed.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
