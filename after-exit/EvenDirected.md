# An empty tail and a same-side tail opposite the defect

Let \(H=G-r\) have a nonbipartite bridgeless central piece \(K\). Retain its two free positions at \(a,b\). The side of \(a\) is empty, so \(x=a\) is a neighbor of the exit. The other side has a nonempty bipartite tail whose near end \(h\) and far end \(y\) are in the same class. The bridge to it is \(bh\). Suppose \(K-uv\) has classes \(A,B\) with \(a,b\in A\), \(u,v\in B\). The vertices \(a,b\) have degree two in \(K\) and are unmarked. Every other vertex of degree two there has its prescribed mark, as do all ordinary ports of the tail.

**Theorem.** If \(u,v\) are cubic in \(K\), the exit \(r\) can be saturated. With a marked defect endpoint, either the exit is saturable or both mixed types have capacity four.

This gives the requested capacity conclusion even when the tail is a single marked vertex or a four-cycle with two opposite \(P\) marks. The construction with a prescribed mixed \(a\) is needed because an interchange of \(a,b\) does not in general preserve the tail conditions.

## Joining the tail

Use spins and the path budgets of Section 1 of Fixed.pdf. We seek \(a\) mixed with exposed spin \(t\), and \(y\) mixed with the same exposed spin. Then \(r\) is saturated at \(t\). The even-tail estimate in the bipartite tail supplement of OddEdge gives the following sufficient conditions at \(b\).

* A saturated \(b\) works for any spin, since \(h,y\) may be mixed with arbitrary relative bits.
* An isolated mixed \(b\), with the spin on \(bh\) still to choose, always works. With a constant pair at \(b\) use the forced minority bit with four units. With a split pair either majority bit can be given four units and one is accepted.
* A mixed \(b\) on an unmarked mixed edge works if its bridge position is a minority bit with three units. Both minority bits are accepted at that capacity. More generally if the bit at \(a\) is independently adjustable, either type at \(b\) with three units suffices. Normalize \(y\) to bit zero, complement the center to supply an accepted bit of the chosen type, then adjust \(a\) to zero.

In particular no assertion about accepting a prescribed minority bit at capacity two is necessary. For a singleton with input \(P\), at that capacity only the minority bit equal to the exposed bit of \(y\) need be accepted.

## Earlier cases and a marked defect endpoint

For cubic \(u,v\), when \(a\) avoids the defect, assertion 2 of Section 21 of Fixed.pdf gives precisely one of these conditions. Its additional case keeps \(b\) unchanged when adjusting \(a\). When \(a\) meets \(u\) and \(b\) does not, Section 19 gives a mixed \(a\) and a saturated or isolated mixed \(b\). This includes \(b\) meeting \(v\). When \(a,b\) both meet \(u\), let \(d,e\) be the neighbors of \(v\) besides \(u\). If at most one of \(d,e\) is marked, use the first common-end construction of Section 20. It keeps \(a\) mixed and \(b\) isolated mixed, including the reversal there. The case of two marks at \(d,e\) is proved below without interchanging the roles of the terminals.

Suppose instead that \(u\) is marked. Move it across the bipartition, so that the new defect is \(ud\) on the side of \(a,b\), where \(d\) is its other neighbor. If \(d=a\) or \(d=b\), move that terminal and its tail across the partition as well. The other edge of the terminal becomes the only defect, and \(x,y\) are now in the same class since they started in opposite classes. Restoring \(r\) gives the hypothesis of the whole-block capacity theorem in WholeCapacity.md.

Otherwise saturate the class opposite the new defect. Use \(ud\) as a mixed edge and leave both \(a,b\) isolated mixed with free positions. One or two marks on the edge suffice unless both are \(P\). For two \(P\) marks request opposite spins at their other neighbors, distinct by triangle exclusion. A tight part containing the two contacts is impossible. Adjoining \(u,d\) would leave at most one edge toward the nonempty remainder containing \(a,b\), contradicting connectedness and bridgelessness of \(K\). Thus one row gives the required product. All other ordinary mixed triples are handled by the forest rule.

## The common neighbor with two marks opposite it

Assume \(u\) meets \(a,b,v\), and \(v\) meets \(u\) and the two marked vertices \(d,e\). Write \(p,q\) for the other neighbors of \(a,b\) respectively. They lie in \(B\), differ from \(u,v\) by simplicity and triangle exclusion, and may coincide with each other. The uppercase letters \(U,G,D,E\) denote saturated spins at \(u,b,d,e\) when the corresponding vertices are saturated.

### Coincident branches

If \(p=q\), it is unmarked. Otherwise the vertices \(u,a,b,p\) would have only \(uv\) to the rest. Saturate \(A-\{a\}\) and reserve the mixed path \(p,a,u,v\). Impose \(D=-E\) by one row, as the two marks and the two slots toward \(v\) preclude a single tight part containing both. Choose \(G\) equal to the spin at the third neighbor of \(p\) besides \(a,b\). This choice is free since both graph edges at \(b\) lead to the reserved path. The lists on the path are
\[
                     (G,G),(-G),(G),(D,-D).
\]
They work with the free input \(-G\) at \(a\). Here \(b\) is saturated.

### A marked branch at the tail

Let \(p\ne q\) and suppose \(q\) is marked. Let \(j\) be its other neighbor besides \(b\). Saturate \(B-\{u,q\}\) and \(b\). The only mixed edges are \(au,qj\). The edge \(qj\) has the mark at \(q\) and possibly a second at \(j\). If both are \(P\), set \(G\) opposite the other actual input at \(j\). This input comes from a saturated vertex, since \(j\) differs from \(a,b\) and cannot meet \(u\). All other mark pairs, or a single mark, impose no restriction on \(G\). The free input at \(a\) completes \(au\) with the three other spins already given. This also covers \(j=d,e\), and either type of mark at \(p\).

### An unmarked branch at the tail

Let \(p\ne q\) and \(q\) be unmarked. Initially saturate \(A-\{a,b\}\) and \(u\). Use ordinary nonconstant triples at unmarked vertices of \(B-\{p,q,u,v\}\). Write \(R_1,R_2\) for the two inputs at \(q\) away from \(b\). Consider the two rows
\[
                       DE=-1,\qquad R_1R_2=+1. \tag{E1}
\]
If they pass, let \(R_1=R_2=C\) and set \(U=-C\). The vertex \(v\) is isolated mixed. Use the unmarked mixed edge \(bq\) with spin \(-C\) on it and spin \(C\) toward the tail. At \(b\) that spin is a minority bit with three units, as required. Complete the mixed edge \(ap\) by the free input \(t\) at \(a\), using any mark at \(p\) as an endpoint charge. All remaining marked mixed vertices are isolated.

We verify (E1) by the phase count unless the two \(R\) positions lie in a common maximal tight part. The two positions at \(d,e\) are in distinct parts because their marks and the positions toward \(v\) already require four slots. If the rows on the phases coincide, their two phases give a subgraph of difference two carrying the four positions of (E1). If they are independent, failure of the two-row test would again give a subgraph of difference two carrying both supports. In either event all six slots are consumed by the four positions and the two marks. Adjoin \(q,b,u,v\). The result has only \(ua\) toward the rest, a bridge since \(a\) lies outside. This is impossible. This argument counts positions separately even when \(d\) or \(e\) is an actual neighbor of \(q\).

### Reversing a common tight part

Let \(T\) be a common maximal tight part at \(R_1,R_2\). Neither \(d\) nor \(e\) can lie in it, since either would use two additional positions beyond the pair toward \(q\). Reverse \(T\) in the ordinary way, now saturating \(q\) with a common input spin accepted at its two contacts. This is possible by the three-contact identity of Section 5 of Fixed.pdf, since the absolute mean product is at most \(1/3\). Keep the off-pair at its third position \(z\), which may repeat one of the contact vertices. The vertex \(b\) will now be isolated mixed between the saturated \(u,q\).

If \(z\) is a mark, use it at its isolated mixed vertex. If its edge goes to \(g\ne p\), complete the mixed edge \(zg\). Here \(g\) is either marked or an ordinary triple. A mark suffices, and otherwise the required off-product is one row on two distinct phases after omitting \(T,g\). Indeed an ordinary triple at \(g\) meeting the same phase twice would contradict maximality of the part containing that phase. Removing \(T,g\) in the contracted system cannot create a new nonsingleton tight subgraph. In both cases choose \(U\) to make \(v\) nonconstant after the other assignments. Complete \(ap\) by the free input of \(a\) as above.

It remains that the edge at \(z\) goes to \(p\). Then \(p\) is unmarked, since otherwise \(T\cup\{p,q,a,b,u\}\) would have just \(uv\) to the rest. Outside \(T\) still impose \(D=-E\) by one row, leaving \(U\) completely free. Let \(L\) be the remaining spin at \(p\) and \(F\) the retained off-pair at \(z\). Use the unmarked mixed path \(a,p,z\) with lists
\[
                         (U,t),(L),F.
\]
For \(F=(L,L)\) take \(U=t=L\). For \(F=(-L,-L)\) take \(U=-t\). For \(F\) split take \(U=t=-L\). In each case the edge to \(q\) at a possible repeated contact is still an edge to a saturated neighbor. The isolated mixed \(b\) can be joined to the tail for the resulting choice of \(t\). This proves the theorem.

## Verification

EvenDirected.py checks the local lists and the two marks on a mixed edge, the exposed minority with three units, and the two possible signed singleton profiles used to attach the tail. The phase count and structural reductions are in the text.
