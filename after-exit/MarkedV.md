# A free spin at the defect and a fixed contact on the other side

Use the adjacent configuration \(x\in A,\ y,u,v\in B\) with \(xu\) an edge, \(p\) the other neighbor of \(x\), and \(a\) the neighbor of \(u\) besides \(x,v\). Let \(u,a\) be cubic, and let the two neighbors \(m,n\) of \(a\) besides \(u\) avoid \(p,y\). Neither can be \(v\) by triangle exclusion. Assume at most one of \(m,n\) carries a mark and that \(H\) is bridgeless. In the application in Section 22 neither carries a mark, \(p\) is cubic, and the second attachment of the tail is the specified neighbor of \(y\).

**Proposition.** If \(v\) carries a mark, \(r\) is saturable. The same holds when the portion containing \(v\) is a bipartite same-side tail attached by two edges, one from \(u\) and the other from a vertex \(z\in A\). The tail has the usual marks, with all bridges separating its two boundary positions. The vertices \(x,y,p,a,m,n\) are outside it. For the tail version assume that the second attachment leaves a neighbor of \(y\).

Indeed it suffices to saturate \(u\) and the second attachment vertex with arbitrary, independently chosen bits. A marked \(v\) then becomes isolated mixed. For a nonempty same-side tail, take both ends mixed with these two bits by the same-side tail estimate of OddEdge. In the tail version its second attachment is never inside a reversed paired part since this would cost four positions, two for the pair and one each for the attachment and the edge to \(y\). The proof below uses bridgelessness of \(H\), with the tail reinserted.

## The ordinary rows

Saturate \(u\) at \(U\), initially using the real variables \(A-\{x,a\}\) outside the tail. The constraints are the ordinary unmarked triples on the other side except \(p,y,m,n,u\) and vertices of the tail. Let \(W\) consist of the two off-positions at each of \(m,n\) away from \(a\), and let \(Y\) be the two positions facing \(y\). The phase and pattern conventions are those of Fixed and RepeatedW.md. The six positions are counted with multiplicity. No subgraph of difference two contains all six. It would exhaust its slots, and adjoining \(m,n,a,y\) would leave just \(au\) to the rest. The two \(Y\) positions are in different phases by the same bridge argument adjoining \(y\) to a putative common part. Thus \(Y\) can be split.

With \(Y\) split, either exposure \(t\) at \(x\) is accepted also by \(y\). We usually choose this exposure last to complete the mixed edge \(xp\), whose other inputs are \(U\) and the off-pair at \(p\). A mark at \(p\) can take either input in this calculation.

For the mixed path \(m,a,n\) take an odd list \(W\) with \(U\) opposite its majority, or a constant list with \(U\) equal to its common spin. A mark in \(W\) gives the odd list directly and its charge fits. Henceforth \(m,n\) are unmarked. With four different phases in \(W\), the rows for odd \(W\) and split \(Y\) are independent and pass by the six-slot exclusion. The same holds with three positions of \(W\) in one phase. In that case the triple of positions leaves no room for \(Y\) in its phase, so the two rows are still independent. A tight part has only three slots.

## One paired part

Let \(C\) hold a pair of \(W\), and write \(J,K\) for the other two spins, in different phases. An ordinary pattern or any replacement pattern with saturated contacts may be used in \(C\).

Try odd \(W\) with split \(Y\). Failure of the row count gives a subgraph of difference two containing \(J,K,Y\). This includes coincidence of the supports, using the two singleton phases. The subgraph cannot contain \(C\), by the six-slot exclusion. In particular \(C\) has no position of \(Y\).

If \(C\) allows a positive pair at \(D,D\), now impose \(D=J\) and split \(Y\). These rows pass. Another failure would give a subgraph of difference two containing \(C,J,Y\), and the two subgraphs have intersection of difference at least two because of \(Y\). Their union would have difference at most two and contain \(W,Y\), impossible. With these spins \(W\) is constant or odd, as needed.

We may therefore assume the pair in \(C\) forced negative in every pattern. If any ordinary assignment of the exterior with split \(Y\) gives \(J=K\), using \(C\) forward and completing its remaining triple by its phase works whenever this is the only omitted triple and it is ordinary. In the argument below we make precise when such restoration is needed.

## Two paired parts

Unequal pair products supply odd \(W\). With two positive pairs equate their two common spins and split \(Y\). The rows pass since their joint difference-two obstruction would contain \(W,Y\), again including coincident supports. Thus both pairs can be assumed forced negative in every pattern. At least one last slot is away from \(y\), since otherwise the two parts together give the forbidden six-slot subgraph.

## Preparing a negative reversal

Choose a paired part \(C\) to reverse whose remaining slot is not at \(y\). Write \(z'\) for its last contact and retain the notation \(J,K\) for the other two \(W\) spins. The three contact vertices of \(C\) are different by the balanced-piece theorem. Use a reversal with equal constant off-pairs at its designated contacts, both at a sign \(D\), by fact 3 of RepeatedW.md. Retain the off-pair \(F\) at \(z'\) and drop its temporary input. The phase of this reversal will remain free.

If \(z'\) has a mark, it is isolated mixed. If it goes to the marked \(v\), complete \(z'v\) by that mark after choosing \(U\). If it goes to \(p\) we give the completion below. For a remaining neighbor \(g\) with a mark, the edge \(z'g\) uses that mark. If \(g\) is ordinary, omit it and impose on its other pair \(L\) the product opposite that of \(F\). The two phases at \(L\) differ by maximality and remain distinct on removing \(C,g\). We must also split \(Y\).

A failed joint count puts \(L,Y\) together in difference two. Restoring \(C,g\) to this subgraph preserves difference and covers the two positions of \(W\) in \(C\) as well as \(Y\). With one paired part the union with the earlier obstruction on \(J,K,Y\) is impossible. With two paired parts this failure is already impossible if the other part meets \(Y\). Otherwise either part can be tried, and failures for both again give the impossible union. These arguments use that each intersection contains both distinct phases of \(Y\), and also cover a common ordinary attachment. Thus retain a successful trial. In the cases with no extra row, the single row on \(Y\) suffices.

## Completing the paths

With a single paired part, if \(J=K\) after these exterior choices, restore \(C\) forward, so \(W\) is odd. Its phase completes its remaining ordinary triple if one was omitted. A single such triple has no other contact in \(C\). If the last slot is at \(p\) or the marked \(v\), use the ordinary completion with the edge \(xp\) and the isolated mixed \(v\). This also covers a last mark. With two negative pairs \(J,K\) are already opposite.

Thus take \(J=-K\). In the parallel arrangement both designated contacts face \(m\), say. Saturate \(m\) at \(-D\) and use \(U=-D\) so that \(an\) is a mixed edge with one constant and one split pair. In the crossed arrangement use the five-vertex mixed path from the contact at \(m\) through \(m,a,n\) to the contact at \(n\). Set \(U=D\). Its lists are
\[
                (D,D),(J),(D),(-J),(D,D)
\]
and consecutive edge spins are \(-D,-J,J,-D\). Thus in either arrangement \(U\) changes sign with reversal of the part, independently of the exterior inputs.

If \(z'\) leads to \(p\) and \(p\) is marked, saturate \(p\) at the temporary input retained in the reversal at \(z'\). The vertex \(x\) is isolated mixed with its exposure chosen last. If \(p\) is unmarked, let \(I\) be its remaining input. Take the path \(x,p,z'\) with lists
\[
                           (U,t),(I),F .
\]
For split \(F\) orient the reversal to give \(U=-I\) and take \(t=-I\). For constant \(F\) orient it so its two spins are \(-I\), then use \(t=-U\). This uses no independent choice between \(F\) and \(U\). At any other attachment simply complete \(xp\) as before. The split \(Y\) allows every resulting \(t\), and \(r\) is saturated at this spin.
