# Saturating the exit in the bipartite deletion case

Assume the prescribed-exit setting with at least one ordinary input, and let \(x,y\) be the neighbors of the exit \(r\). The underlying graph \(G\) is simple, connected, bridgeless and triangle-free, with degrees two and three.

**Theorem.** If \(H=G-r\) is bipartite, \(r\) can always be saturated.

The graph \(H\) is connected, and every bridge separates \(x,y\). If \(x,y\) lie in the same part simply saturate the part of \(G\) containing \(r\), imposing nonconstant triples in the opposite part. Thus assume \(x\in A,\ y\in B\) in \(H\). We seek mixed \(x,y\) with the same exposed spin \(t\).

## A bridge of H

Take any bridge, with ends \(p,q\) on the sides of \(x,y\), respectively. Each side is a bipartite tail with its two free positions at \(x,p\) or \(y,q\). In each tail all bridges separate its two positions. Both tails have opposite-color ends or both have same-color ends. Use the results of the bipartite tail supplement of OddEdge and the two-mark supplement of OddEdge in OddEdge.

If both tails have opposite-color ends, take the second to contain an ordinary mark, by relabeling if necessary. The corollary of EvenDoubleMark makes \(x,p\) both mixed. Complement to expose bit zero at \(x\). On the second tail the opposite-color marked estimate \(Y\supseteq Q\) accepts this mixed state of \(p\) and gives \(y\) mixed with exposure zero.

Suppose both tails have same-color ends. If the first tail is not exceptional in EvenDoubleMark, make \(x\) mixed with exposure zero and \(p\) saturated. The second tail accepts this by \(Y\supseteq T\). The same argument applies in reverse.

The only exceptional tails are a marked singleton and a four-cycle with the ends opposite and the other two vertices marked \(P\). Two singletons are excluded by triangle-freeness of \(G\). For two cycles saturate the two marked vertices of the first at opposite spins and those of the second at the same spin \(-t\). The edge \(pq\) has one split and one constant off-pair, and \(x,y\) accept \(t\). For a singleton \(p=x\) and a cycle on the other side, saturate the cycle's two marks at opposite spins. Put \(t\) at the mark of \(p\), so the same edge test works with one mark. This proves the case of a bridge.

## Two marked neighbors

Assume now \(H\) is bridgeless, so \(x,y\) are cubic in \(G\). Write \(p,q\) for the neighbors of \(x\) in \(H\). Suppose first that both carry marks. Delete \(p,x,q\), giving their other neighbors \(i,j\) free positions. These are distinct since a common neighbor would give a bridge toward \(y\). The remainder is connected and all its bridges separate \(i,j\). There is a path from \(i\) to \(y\) avoiding \(j\). Otherwise the component of \(y\) after deleting \(j\) has at most one edge to \(j\), which has degree at most two in the remainder and must also face the component of \(i\). This contradicts the bridge property.

By the bipartite path observation of BothMarked.md we can keep \(j\) saturated while making \(i,y\) mixed. Restore \(p\) saturated at the spin of \(i\). The edge \(xq\) is mixed with one mark, so \(x\) can copy any exposed spin of \(y\). This application of the observation permits a mark at the starting vertex \(i\).

## At most one marked neighbor

Use variables \(A-\{x\}\) and the ordinary triples in \(B-\{p,q,y\}\). Denote the four remaining positions at \(p,q\) by \(W\) and the two at \(y\) by \(Y\). We count a possible mark among the positions of \(W\). No maximal tight part contains both \(Y\) positions, since adjoining \(y\) would leave at most one edge toward \(x\). A single row therefore splits \(Y\), and if one branch is marked we may choose its mark for odd \(W\), use \(p,x,q\) with center spin \(t\) opposite the majority, and let \(y\) copy that spin.

Now \(p,q\) are unmarked. A tight piece cannot contain three \(W\) positions, since adjoining \(p,x,q\) would leave only one edge toward \(y\). No subgraph of difference two covers \(W,Y\). All six slots would be used and adjoining \(p,x,q,y\) would close the graph with no mark. This last exclusion uses the ordinary input hypothesis.

Use maximal tight parts and their complementary phases, including the saturated boundary patterns of RepeatedW.md. With all four \(W\) parts distinct the two rows for odd \(W\) and split \(Y\) pass by the six-slot exclusion.

Suppose one pair is repeated, on part \(C\), with remaining spins \(b,c\) in distinct parts. If \(C\) supplies equal spins \(a,a\), impose \(b=-c\) and \(a=j\) for one position \(j\) of \(Y\) outside \(C\). This gives \(t=-a\) at both terminals. The rows are independent, and failure of the count requires a subgraph of difference two carrying \(W,j\). If both positions of \(Y\) are outside \(C\), failures for both would give a union of difference at most two since the intersection contains the distinct phases of \(W\). This violates the six-slot exclusion. If one is inside \(C\) one failure already does so.

With two repeated pairs of different products the majority is the common spin of the positive pair. Equate it to a position of \(Y\) outside that part by one row. With two positive pairs equate their spins \(a_1,a_2\) and set \(a_1=-j\) for a position \(j\) of \(Y\) outside both parts. Such a position exists by the six-slot exclusion, which also ensures one choice passes the two-row test by the same union argument. Use \(t=a_1\).

## A forced negative pair

It remains to consider a pair forced opposite in all patterns of \(C\). This also treats two forced negative pairs. Its last vertex \(z\) differs from both designated vertices by the balanced-piece theorem. Write \(b,c\) for the other two \(W\) spins. Reverse \(C\) and retain the product \(\rho\) of the off-pair at \(z\), dropping its temporary third input. The reversal choices below are fixed up to complement.

If \(z\) has a mark, keep it isolated mixed. If its remaining edge reaches a vertex \(g\ne y\), use the mixed edge \(zg\). The product \(-\rho\) on the other two positions at \(g\) is possible by its mark or by a single row after omitting \(C,g\). Indeed their phases are distinct by maximality, and deleting these rows does not create nonsingleton tight phase subgraphs. The only remaining possibility is \(g=y\). Then with \(l\) the remaining input at \(y\), we need \(t=-\rho l\). In all cases solve these ordinary rows before choosing the phase of the reversal.

* For a pair facing \(p\) twice, take equal incoming spins \(P,P\) from the saturated \(p\) by the three-contact identity. The mixed edge \(xq\) requires \(t=-Pbc\). Complement the reversal and \(p\) for the required \(t\), choosing any spin accepted by an isolated \(y\) when \(g\ne y\) or \(z\) has a mark.
* In the crossed case take equal constant off-pairs \(D,D\) at both designated vertices, by fact 3 of RepeatedW.md. If \(b=-c\) choose \(D=t\) and use the five-vertex path of RepeatedW.md. Both signs of \(t\) are again possible. If \(b=c\) first restore \(C\) forward and take \(t=-b\), making \(W\) odd. When \(g=y\) this always works by orienting \(C\) so the input from \(z\) equals \(b\). Otherwise the phase of \(C\) can complete \(g\) when present. This works unless both \(Y\) spins are \(-b\). In that event retain the reversal and use \(D=-b,\ t=b\) on the five-vertex path.

All changes away from the two terminals either use isolated mixed vertices, obey the budgets of the saturated patterns, or use a mixed edge with at most one mark. These constructions prove the theorem. The terminal path calculations are the ones checked in RepeatedW.py and MarkedAdjacent.py.
