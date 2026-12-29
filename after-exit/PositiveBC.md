# Positive pairs across the two branches

Use the setting of FiveContacts.md. Suppose the seven positions
\[
                 b,c,\ i,\ j,k,\ Y_1,Y_2
\]
meet two distinct maximal tight parts \(R_1,R_2\) in exactly \(b,j\) and \(c,k\), respectively. In each of these two parts suppose the indicated pair has positive product in every pattern keeping all boundary vertices saturated and all mixed paths of order at most three. A physical coincidence within either pair is permitted.

**Theorem.** Either \(r\) can be saturated or it has minority capacity at least three. There is no restriction on overlaps between \(i,Y_1,Y_2\).

We use the one-row count, the balanced-piece theorem and the three-contact identity from Fixed, and the replacement theorem of Transfer.md. A letter denoting a contact may also denote its spin. As usual, the two positions at \(y\) cannot lie in the same tight part, since adjoining \(y\) would leave at most one edge toward \(x\) in \(H\).

The following three conclusions suffice.

1. The neighbors \(x,y\) are mixed with the same exposed spin. Restore a saturated \(r\).
2. Both are saturated with the same spin. Give the free position at \(r\) the opposite spin and capacity four.
3. One is saturated with spin \(X\) and the other is isolated mixed with both its other inputs \(-X\). Use spin \(X\) on both edges at \(r\), and \(-X\) at its free position with capacity three. The resulting mixed edge can receive capacities one and four.

In the ordinary orientation with \(b=j,c=k\) and \(Y_1=Y_2=S\), conclusion 3 follows from
\[
              i b c=S,\qquad b=S\ \text{or}\ c=S.                  \tag{B1}
\]
Indeed saturate \(x\) at \(-S\). The second condition makes \(p\) mixed, and the first gives the mixed edge \(uv\).

## One adjustable contact pair

Suppose one part, say \(R_2\), permits either ratio of its common pair spin to its third spin. We can change \(c=k\) freely while retaining the spin at the third position. Complement the chosen pattern as needed. The same freedom holds if the third position is marked.

First suppose the vertex at \(i\) is distinct from both neighbors of \(y\) in \(H\). Choose \(Y_1=Y_2=S\) by a single row in the ordinary orientation. With \(c\) free, (B1) works unless \(i=S,b=-S\). Try changing the vertex at \(i\) alone to \(-S\), adjusting neighboring marks if needed. Success gives (B1). Otherwise at least one of its other neighbors has constant off-pair \((-S,-S)\). At an unmarked neighbor this is the only possible constant, and at a marked one choose the off-pair split.

Make \(i\) mixed and saturate \(u\) at \(U\). With two constant off-pairs choose \(U=-S\), and with one constant and one split choose \(U=S\). The three-vertex path centered at \(i\) works with at most one marked endpoint. If \(i\) itself is marked, use \(U=S\) and choose its mark for the mixed edge to its one remaining neighbor. None of the affected neighbors can be internal to \(R_1\) or \(R_2\), as each would include \(i\) in its part. Set \(c=-U\). Then \(v\) is isolated mixed and the mixed edge \(xp\) requires exposed spin \(t=-Ubc=-S\) at \(x\), accepted by \(y\). This gives conclusion 1.

Now let \(i\) be the actual vertex at \(Y_1\). Omit this variable and its other ordinary triple \(m\), if present. Choose \(b=Y_2=S\) by a single row. The two parts were distinct before the omission and deleting a triple cannot put them together in a new tight subgraph. When \(i\) or its other neighbor is marked, or the off-pair at \(m\) differs from \((S,S)\), restore \(i\) saturated at \(S\) and take \(c=S\) in (B1). Otherwise saturate \(u\) at \(S\), take \(c=-S\), and let \(t=S\). The mixed path \(m,i,y\) has all four off-spins \(S\) and middle input \(S\). The edge \(xp\) works since \(-Ubc=S\), and \(v\) is isolated mixed. Again conclusion 1 holds.

## Reduction to physical vertices

In the remaining case each \(R_\ell\) has a fixed boundary vector up to complementation. It is constant by the rigid boundary lemma of Section 12 of Fixed applied to any opposite pair. By the closure argument of Section 15 of Fixed, each part is a singleton or has simple 3-connected det-extremal closure. Indeed a two-edge cut separating a boundary contact from the added row permits independent choice at that contact by the balanced-piece theorem. If no such cut separates any contact, a two-edge cut elsewhere permits either product on a chosen pair by the binary-row argument of Section 4 of Fixed. Both constructions use mixed paths of order at most three. With two-edge cuts excluded, the three-contact identity forbids equal reverse inputs, and the all-positive cubic incidence system therefore has all its perfect matching signs equal.

Contract each such part to a single vertex. The replacement theorem of Transfer.md lifts the resulting 74-word assignment while preserving all exterior states, including the states needed at the terminals and any mark. The contraction preserves connectivity and bridgelessness, since every cut lifts. It creates no parallel edges since the two incidences go to \(p,v\), and a third actual edge goes to a different vertex of \(B\). We now have physical vertices \(b,c\), each adjacent to both \(p\) and \(v\). At most one is marked, since otherwise \(x,p,u,v,b,c\) would have only the edge \(ui\) to the rest of \(H\).

Use the opposite orientation, with \(B-\{p,u,v\}\) saturated, including \(y\) of spin \(Y\), and ordinary triples on \(A\) except \(x,b,c,i\) and the marked vertices. Denote the remaining inputs of \(b,c\) by \(D,E\), and those of \(i\) away from \(u\) by \(I,J\). Count a mark as an input where necessary.

We claim that
\[
                              DEIJ=-1                              \tag{B2}
\]
suffices.

* If \(D\ne E\) and \(I=J\), saturate \(x\) at \(Y\) and \(v\) at \(-Y\). Use the path \(b,p,c\) with off-pairs \((D,-Y),(E,-Y)\) and middle input \(Y\). The edge \(ui\) fits by the split at \(u\) and constant pair at \(i\). This gives conclusion 2.
* If \(D=E=T\) and \(I\ne J\), first suppose \(Y=T\). Saturate \(x,v\) at \(Y\). Use \(b,p,c\) with all off-spins and middle input \(Y\), and the edge \(ui\) with its split at \(i\), giving conclusion 2. If \(Y=-T\), saturate \(p,u\) at \(T\) instead. The mixed path \(b,v,c\) has all off-spins and middle input \(T\). The vertex \(i\) is isolated mixed, and \(x\) is isolated mixed with both inputs \(-Y\). This gives conclusion 3.

Each three-vertex path uses at most one mark and so does the mixed edge \(ui\). Hence a mark among \(D,E,I,J\) can set (B2) directly. Otherwise a single row suffices unless two distinct maximal tight parts each contain two of these four positions. No part has four slots. If the two pair products can be made different, choose the two patterns and then solve the ordinary exterior rows on their phases. Thus we may suppose both products are forced to the same sign \(\epsilon\) in all saturated boundary patterns. In particular \(b,c,i\) are now unmarked.

## Parallel parts

Let \(R\) carry \(D,E\) and \(Q\) carry \(I,J\). Each has one slot left. The last slot of \(Q\) must be an edge, since otherwise adjoining \(i\) leaves just the bridge \(iu\). The last slot of \(R\) must also be an edge. Indeed the two parts together with \(x,p,u,v,b,c,i\) have only these two slots, and the edge from \(Q\) leads outside the union since all its named \(A\)-vertices are full. Thus \(y\) is in neither part, as its free position would occupy a slot.

For \(\epsilon=+1\), let \(D=E=T\). Choose \(Y=-T\) by a single row between the phase of \(R\) and that of \(y\). Adjoining \(i\) to \(Q\) gives a balanced piece with ends \(i\) and the last contact of \(Q\). Keep the chosen saturated spin at the latter and use the balanced-piece theorem to make \(i\) mixed receiving \(T\) from \(u\). Now saturate \(p,u\) at \(T\) and use \(b,v,c\) and \(x\) as in the last case of (B2). This gives conclusion 3. No mixed path in the balanced piece extends through \(u\).

For \(\epsilon=-1\), reverse \(Q\) with equal incoming spins at \(I,J\) from a now saturated \(i\). Such an ordinary reverse assignment exists by the three-contact identity, which forbids at most one complementary pair of input triples. Retain the product of the off-pair at its last contact \(w\) and discard the temporary input there. The exterior neighbor \(g\) at \(w\) has a mark or two other inputs in different phases, by maximality of \(Q\). In the latter assertion, if the two belonged to one tight part, adjoining \(g\) and \(Q\) to it would give a larger tight part. Omit \(g\) as a row and impose the opposite product there by its mark or a single row. This completes the mixed edge \(wg\). Keep \(R\) in its ordinary orientation. Saturate \(x,v\) at \(Y,-Y\), respectively, and use \(b,p,c\) as in the first case of (B2). The vertex \(u\) is now isolated mixed, giving conclusion 2.

## Crossed parts

Let \(Q_1\) carry \(D,I\) and \(Q_2\) carry \(E,J\). Again the two parts and \(x,p,u,v,b,c,i\) have only two slots left. Either both are edges to the exterior, or the union is all of \(H\) and one slot is the free position at \(y\), the other a mark. A single exterior edge would be a bridge. There are no internal edges to pair the two slots since both are on the same side.

**Two exterior edges.** Saturate \(A\) in the exterior and make \(y\) mixed. Impose \(Y_1=Y_2=S\) by a single row as before. Both inputs are exterior, since otherwise \(y\) would be a member of a part. Let \(h_1,h_2\) be the spins entering the parts on the exterior edges. Choose saturated spins at \(b,c,i\) satisfying (B1) and making both incoming triples \((b,i,h_1)\) and \((c,i,h_2)\) nonconstant. If \(h_1=h_2=-S\), use \(b=c=i=S\). If \(h_1=S\), take \(b=i=-S,c=S\), and in the remaining case take \(c=i=-S,b=S\). Each part accepts its incoming triple with mixed contacts by Corollary 2 of Section 4 of Fixed, or directly for a singleton. Conclusion 3 follows from (B1).

**A free position and a mark.** Relabel so \(y\) belongs to \(Q_1\). It cannot be the vertex of \(D\), since \(b\) has no incidence to \(y\). Nor can it be the vertex of \(I\), since then the third position is physically repeated at \(I\ne D\), and the balanced-piece theorem gives both products on \(D,I\) as in Section 4 of Fixed. Thus \(y\) has two internal neighbors.

Reverse \(Q_1\) in the ordinary orientation with \(A\) saturated. Represent \(b,i\) by two separate degree-one variables, and omit the row \(y\). A single row gives \(Y_1=Y_2=S\). Indeed a tight subgraph containing both would use two spare positions there and hence cannot include either degree-one variable, each of which costs two more. Adjoining \(y\) would leave at most one edge toward \(b,i\), impossible in \(H\).

In \(Q_2\) either pair of prescribed signs at \(c,i\) can be received in an ordinary reversal, with the third mark adjusted. To see this, use two fresh degree-one variables for these positions, omitting the marked row. Each nonempty set of ordinary rows has at least one more variable than rows by the degree count and connectivity. If it uses both fresh variables, the four unused incidences force difference at least two. Thus Hall's condition matches all rows away from the two prescribed variables. Direct arcs from each matched variable to the others in its row. Each matched variable reaches an unmatched one, since a closed matched set would have difference zero. Give the unmatched variables their prescribed or arbitrary values and each matched variable the opposite spin to a successor one step nearer the unmatched set. At the marked row the mark can always be filled, including for a singleton.

Take \(b,i\) from the reversal of \(Q_1\). Unless \(b=-S,i=S\), use \(c=Sbi\) and (B1). In the exceptional case try flipping the input at \(I\) alone to \(-S\), which would again give (B1) with a suitable \(c\). If this fails its off-pair is \((-S,-S)\). Use an ordinary reversal at \(Q_2\) receiving \(c=i=S\). If the off-pair at \(J\) is constant, it is also \((-S,-S)\). Keep \(c=S\) and take \(U=-S\). If it is split, complement this entire reversal, so \(c=-S\), and take \(U=S\).

In either case discard the temporary inputs from \(i\) and make \(i\) mixed, with \(u\) saturated at \(U\). The path \(I,i,J\) works, with at most the mark at \(J\). This includes a contact sharing its vertex with another position in its part, as the other input was included in its off-pair. Since \(c=-U\), the vertex \(v\) is isolated mixed and \(xp\) works with \(t=-Ubc=-S\), accepted by \(y\). This gives conclusion 1 and proves the theorem.

PositiveBC.py checks the local path and edge choices against the 74-word rule. The global incidence and replacement arguments above are mathematical steps.
