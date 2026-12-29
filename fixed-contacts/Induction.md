# Completing the case of a deletion with bridges

**Theorem.** In the notation of Section 1 let \(H=G-r\) be nonbipartite and have at least one bridge. If \(H-uv\) is bipartite, the terminal alternative holds without restrictions on order or marks beyond the block hypotheses.

By Section 17 and the earlier reductions consider a bridgeless nonbipartite central piece \(K\) with unmarked terminals \(a,b\in A\), each of degree two with one free position, and unmarked cubic endpoints \(u,v\in B\). The classes are those of \(K-uv\). Other vertices are cubic or have one ordinary mark. The tail at \(a\) is empty and the tail at \(b\) even. The central problem allows zero marks.

Prove together by strong induction on the order of \(K\) the following statements.

1. There is a solution with at least one terminal mixed.
2. If \(a\) is not adjacent to the defect, there is a solution with \(a\) mixed and \(b\) saturated or isolated mixed, with one further possibility. We also allow \(b\) on an unmarked mixed component of order two if the exposed bit at \(a\) is adjustable. This means it may take either value while changing states only at \(a\) and at most one marked neighbor of \(a\), leaving every other vertex fixed.

These suffice as follows. If \(a\) meets the defect use OneNear.md with this order of the terminals when \(b\) does not, and BothNear.md when both do. Both results give statement 1 and supply the required statuses for joining the even tail by Central.md. If \(a\) avoids the defect use statement 2. In its additional case \(b\) can use three units at the free position. The even-tail estimate accepts some bit of either mixed type at that capacity. Complement the piece to fit the accepted bit, then adjust the exposed bit at \(a\) to zero without changing \(b\). This use of the extra case is independent of the size of the even tail.

For available \(a\) the construction in Central.md with \(x=a\) gives statement 2. We thus only need to prove it when both neighbors of \(a\) are marked. The other terminal \(b\) is unrestricted.

## Removing three vertices

Let \(p,q\) be the marked neighbors of \(a\) and \(i,j\) their respective other neighbors. These are distinct, since otherwise the four-cycle has at most one edge out to the defect. Put \(D=K-\{p,a,q\}\), retaining positions at \(i,j\) toward the removed path with all original marks and the free position at \(b\). Every bridge of \(D\) separates \(i,j\) and \(D\) is connected by bridgelessness of \(K\). One of \(i,j\) may be \(b\).

It suffices to make at least one of \(i,j\) mixed and keep \(b\) saturated or isolated mixed. For each mixed end saturate its adjacent removed vertex to match. For two mixed ends this leaves \(a\) isolated mixed. For just one, say \(i\), make \(q\) mixed and complete the mixed edge \(aq\) by its mark and the free position at \(a\). For either exposed bit at \(a\) the mark at \(q\) gives the required product. This makes the bit adjustable, with the sole charge fitting. No mixed path in \(D\) grows.

If \(D\) is bipartite, use the ordinary orientation making \(i\) mixed. At a vertex with two free or marked positions at most one is an ordinary mark. All mixed vertices are isolated.

If \(D\) is bridgeless and nonbipartite then \(i,j,b\) are distinct, unmarked and of degree two, since a lower degree is impossible. If one of \(i,j\), say \(i\), avoids the defect, impose a temporary mark at \(j\) and use statement 2 for \(i,b\) on the smaller piece. The defect still has cubic ends since \(i,j\in A\). In the additional case of statement 2, if \(j\) is saturated the restored edge \(aq\) provides adjustability. If \(j\) is mixed, adjust the exposed bit at \(i\) to be opposite that at \(j\). The latter does not change since \(j\) is in the same class as \(i\). Restore \(p,q\) saturated at opposite spins. This gives isolated mixed \(a\) with either free bit. The temporary mark can be dropped and no mixed paths grow.

If both \(i,j\) meet the defect, choose one, say \(i\), whose defect neighbor is not adjacent to \(b\). This is possible by the degree bound if they have the same defect neighbor and by triangle exclusion otherwise. Apply OneNear.md to \(i,b\) with a temporary mark at \(j\). This supplies the first restoration.

## The new bridges

Assume \(D\) nonbipartite with bridges. They form a chain of pieces with just one nonbipartite piece \(C\) since all odd cycles use \(uv\). Toward \(i,j\) write \(w_i,w_j\) for the facing vertices of \(C\). On a nonempty side let \(h_i\) or \(h_j\) be the vertex across the bridge, in the corresponding bipartite tail. On an empty side \(w_i=i\) or \(w_j=j\). There is at least one nonempty side. Each vertex of \(C\) has at least two neighbors there, so the facing vertices are distinct and unmarked of degree two. If \(b\) belongs to \(C\) it is likewise distinct from both.

On any side with no requested status accept any state at the facing vertex by using the opposite status at the near end of its tail. An ordinary bipartite orientation does this, complemented to fit the spin. Any \(b\) in the tail is saturated or isolated mixed. For an empty side simply retain the free position. Thus a temporary mark may be imposed on an unrestricted side and then dropped.

Suppose \(b\in C\), choosing a nonempty side \(i\). We want \(i\) mixed.

* If \(h_i,i\) are in opposite classes, use the one-edge theorem on \(C\) with exit \(b\) and temporary marks at both facing vertices. This makes \(b\) saturated or isolated mixed. A mixed \(w_i\) accepts a saturated \(h_i\), with \(i\) mixed by the ordinary orientation. For saturated \(w_i\) use the opposite-color corollary in EvenDoubleMark.md to make both tail ends mixed. Complement the tail to fit.
* If \(h_i,i\) are in the same class, \(w_i\in B\). When neither facing vertex is an endpoint of \(uv\), apply the opposite-class construction of Section 17 to \(w_i,b\), with a temporary mark at \(w_j\). It makes \(w_i\) isolated mixed and \(b\) saturated or isolated mixed. If a facing vertex is an endpoint of \(uv\), simply saturate \(A\) and use its free bit to satisfy the odd product on \(uv\). Here \(b\) is saturated and \(w_i\) isolated mixed or on that edge. In the latter case all three available units can go to \(w_i\), since the other end is unmarked or unrestricted. The even-tail estimate in BipartiteTails.md accepts some bit of each mixed type at capacity three. Complement \(C\) to fit. This gives \(i\) mixed.

## The free vertex in a tail

Now let \(b\) belong to the tail toward \(i\). If the \(j\)-side is nonempty, use \(w_j\) as the exit of \(C\) with a temporary mark at \(w_i\). It can be saturated or isolated mixed by the one-edge theorem (OneEdge.md) if \(w_j\notin\{u,v\}\), and by the bipartite deletion theorem (Double.pdf, Theorem 1) otherwise. Indeed in the latter case \(C-w_j\) is bipartite. In either case \(C\) has both required ports. Make \(j\) mixed as in the previous two cases, using the opposite-color corollary for an odd tail or the even-tail estimate for an even tail. Use the unrestricted orientation toward \(i\). This keeps \(b\) saturated or isolated mixed.

Suppose the \(j\)-side is empty and put \(h=h_i,w=w_i\). If \(h\in B\), then \(w,j\in A\). Both ends of the defect are still cubic in \(C\) since only \(w,j\) could have lost incidences. Statement 1 on the strictly smaller piece \(C\) gives at least one mixed vertex among \(j,w\). For mixed \(j\) use the unrestricted tail. For mixed \(w\) saturate \(B\) in the tail, giving isolated mixed \(i,b\).

Finally suppose \(h\in A\), hence \(w\in B\). As above use \(w\) as exit and \(j\) as temporary mark to obtain \(w\) saturated or isolated mixed. For mixed \(j\) use the unrestricted tail. Suppose henceforth that \(j\) is saturated, so restoration at \(a\) provides adjustability. Saturated \(w\) allows \(B\) saturated in the tail, fitting the input at the mixed \(h\) by complementation. Then \(i,b\) are isolated mixed.

With \(w\) isolated mixed, again use \(B\) saturated in the tail and omit the triple at \(h\). Seek a mixed edge \(wh\), requiring the product on the other two positions of \(h\) opposite the product at \(w\). A free position or mark at \(h\) suffices. Otherwise apply the single-row test. Thus success keeps \(i\) mixed and \(b\) isolated mixed unless \(b=h\). In that event \(wh\) is an unmarked mixed edge as required, including the case \(b=h=i\).

Failure gives a maximal tight part \(T\) containing both neighbors of \(h\) away from \(w\). Its third slot must be an edge \(zg\) to the rest of the tail since \(i,b\) were omitted as triples and lie outside \(T\cup\{h\}\). The part is unmarked. Reverse \(T\) with equal incoming spins from \(h\), now saturated to fit \(w\). This is possible by the three-contact identity of Section 5, since the absolute reverse pair mean is at most \(1/3\). Keep the off-pair at \(z\), dropping the temporary input there, even when \(z\) is one of the contacts toward \(h\).

Outside \(T\) keep \(B\) saturated and omit the triple at \(g\). Complete \(zg\) by a mark or free position there, or prescribe the product on the pair at \(g\) by the single-row test. Failure would give a tight part which together with \(g\) enlarges \(T\) at unchanged difference. Thus \(i\) is mixed and \(b\) is isolated mixed or, when \(g=b\), on the unmarked mixed edge \(zg\). All mixed edges just introduced have at most one ordinary charge. This proves statement 2 and completes the simultaneous induction. Restoring the tails as in Section 17 proves the theorem.
