"""An explicit P2 witness on the entire family, checked in all local roles."""
from Chain import chain, edges, need
def witness(k):
    need(k>=1)
    H,X=chain(k)
    def ones(i):
        if k==1:return {9,10,13,15,16,19,21}
        if i==0:return {0,5,9,13,21}
        if i==k-1:return {1,2,5,7}
        return {2,5,10,13,15,16,21}
    one={(i,a)for i,a in X if a in ones(i)}
    labels={}
    for u,v in sorted(edges(H)):
        if u in X or v in X:
            labels[u,v]=int(u in one or v in one)
        else:
            w=len(H[u]&one)+len(H[v]&one)
            need(w in {1,3})
            labels[u,v]=int(w==1)
    d={v:sum(labels[min(u,v),max(u,v)]for u in H[v])for v in H}
    need(all(d[u]!=d[v]for u,v in labels))
    need(X=={v for v in H if d[v]%3==0})
    need(all(len(H[v]-X)<=1 for v in H if v not in X))
    return labels
if __name__=='__main__':
    # A port's bits depend only on the role of its own and neighboring blocks.
    # All triples of adjacent roles already occur through order k=5.
    for k in range(1,6):print(k,len(witness(k)),'edge assignments verified')
