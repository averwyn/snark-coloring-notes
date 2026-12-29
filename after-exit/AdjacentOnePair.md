# One repeated pair on the variable side of the adjacent case

Keep the assumptions and notation of FiveContacts.md. Write \(y,z\) in a contact list for the two spins \(Y_1,Y_2\), retaining \(y\) as the terminal name outside such lists. Assume the seven positions
\[
                  b,c,\ i,\ j,k,\ Y_1,Y_2
\]
occupy exactly six maximal tight parts of the \(A\)-side system after omitting \(x\) and its branch triple \(p\).

**Theorem.** Suppose no incidence subgraph of difference two contains \(b,c,Y_1,Y_2\). Then either \(r\) is saturable or it has minority capacity at least three.

The extra hypothesis holds in the absence of a subgraph of difference two carrying \(x,Y_1,Y_2\) in the system retaining \(x,p\). Indeed adding \(x,p\) preserves the difference. As in FiveContacts.md, no subgraph of difference two can contain \(b,c,i,j,k\), since adding \(x,p,u,v\) would leave at most one edge toward \(y\). The two positions of \(Y\) cannot occupy the same tight part by the analogous argument at \(y\).

## An extra local test

In addition to the two tests of FiveContacts.md, we permit
\[
                    b=c,\qquad j\ne k,\qquad Y_1\ne Y_2                 \tag{A1}
\]
when \(i\) is not a member of the repeated pair. For this test keep all variables outside the repeated part saturated in their ordinary orientation. The repeated part may use any pattern keeping its boundary vertices saturated.

If \(i=b\), use the path \(p,x,u,v\) with \(t=-b\). Otherwise try flipping the actual variable at \(i\) to \(b\). It occurs nowhere else on the seven-position list. Its two other neighbors when present are outside the repeated part. At a marked neighbor the mark can adjust. If the flip fails, some unmarked other neighbor has a constant off-pair, necessarily at \(-i\). Make the vertex at \(i\) mixed and saturate \(u\) at a spin \(U\). For two constant pairs use \(U=-i\); for one constant pair and one split pair use \(U=i\). The three-vertex path centered at \(i\) works. A marked neighbor can supply a split pair, costing at most two. If \(i\) itself has a mark, use the one-mark edge to its remaining neighbor. No endpoint here is the terminal \(y\), since \(i\) has no other listed position.

Now \(v\) is isolated mixed by \(j\ne k\). The edge \(xp\) works with \(t=-Ubc\), accepted by \(Y\). This proves (A1).

## The reservation table

Let \(A_0\) denote the phase of the repeated pair, denoted simply by \(A\) in the table. Normalize the labels by interchanging \(b,c\), interchanging \(j,k\) or interchanging the two \(Y\) slots. The sign in column two is the product on the repeated pair in the chosen saturated pattern. Each two-letter entry in the last column is a pair of phases. If these two can be reserved together, a successful assignment exists whatever the other four phase values.

| Pair | Product | Reservations |
|---|---|---|
| \(bc\) | \(+\) | \(Ai,Aj,Ak\) |
| \(ci\) | \(+\) | \(Ab,Aj,Ak\) |
| \(ck\) | \(-\) | \(Ab,Ai,Aj\) |
| \(ik\) | \(-\) | \(Ab,Ac,Aj\) |
| \(jk\) | \(+\) | \(Ab,Ac,Ai\) |
| \(cy\) | either | \(Ab,Az\) |
| \(iy\) | \(+\) | \(Ab,Ac,Aj,Ak\) |
| \(ky\) | \(+\) | \(Ab,Ac,Az\) |
| \(ky\) | \(-\) | \(Ab,Ac,Ai,Aj\) |
| \(jk\) | \(-\) | \(bc,bi,by,bz,ci,cy,cz,iy,iz,yz\) |
| \(ck\) | \(+\) | \(Ab,Aj,bi,jy,jz\) |

The finite claim is verified by AdjacentOnePair.py. For each reservation and each of the \(16\) fixed sign lists it tries the four settings of the reserved phases, with the indicated product determining the second occurrence of \(A\). It tests the path and edge words of FiveContacts.py and also (A1) when \(i\) is outside \(A\). This accounts for \(720\) cases, counting the two signs in the row for \(cy\) separately.

In a failure each listed pair belongs to an inclusion-maximal nonsingleton subgraph of difference two, by the reservation argument of FiveContacts.md. Distinct such subgraphs meet in at most one phase. Each occurrence of a phase in these subgraphs costs it at least one ordinary incidence, and different subgraphs through it use different incidences. The phase \(A\) therefore belongs to at most one such subgraph.

In the first nine rows the single subgraph through \(A\) must thus contain all of \(b,c,i,j,k\) or all of \(b,c,Y_1,Y_2\), both excluded. In the penultimate row every pair among \(b,c,i,Y_1,Y_2\) must lie together in such a subgraph. One subgraph must contain at least three of these phases because each phase has at most two ordinary incidences. A phase outside this subgraph would then need at least three distinct subgraphs through it. Thus all five lie together, again excluded.

### The last row

The subgraph \(P\) through \(A\) contains \(b,j\). It excludes \(i\) by the five-position exclusion, and it misses at least one of \(Y_1,Y_2\) by the four-position exclusion. The requirement \(bi\) therefore uses an incidence of \(b\) outside \(P\), and at least one of \(jy,jz\) uses an incidence of \(j\) outside \(P\). These two incidences and \(b,c,j,k\) exhaust the six slots. In particular both \(Y\) positions are exterior. Only \(b,j\) occur in exterior triples.

Any assignment of \(P\) extends with any one chosen exterior phase flippable while keeping all others fixed. To see this, retain \(b,j\) in the exterior. Prescribe them and the chosen phase. Any difference-two subgraph there containing all three would enlarge \(P\) at unchanged difference. The Hall and directed-path argument of FiveContacts.md now gives the assertion.

Take \(b=-j\) by one row in \(P\). If \(c=k=j=-b\), use the freedom to flip \(i\). For any \(Y_1,Y_2\) at least one sign works by the first two local tests. Otherwise \(c=k=b\). Use the freedom to flip \(Y_1\), choosing \(Y_1=b\). Either sign at \(i\) works by those tests and (A1). Both assertions are checked by the second loop of AdjacentOnePair.py.

## Products outside the table

The remaining four possibilities need be considered only when the product in the repeated part is forced over all its saturated patterns. Otherwise use the table. In each, the two designated contact vertices are distinct, by the negative product or, for \(ik\), by triangle exclusion. The third vertex is distinct from both by Section 3 of Fixed.

**A negative \(bc\).** Let the third slot go to \(h\). A mark at the third slot instead would leave \(px\) as a bridge on adjoining \(p\). The vertex \(h\) is not \(y,u,v\), since that would give a third listed position in the part. Reverse the part taking equal inputs \(P,P\) at \(b,c\) from the saturated \(p\), using the three-contact identity. Keep the product off its last slot and discard the temporary input. In the exterior omit the part and \(h\). For a cubic \(h\), request the opposite product on its remaining pair, and also split \(Y\). Its pair uses distinct phases by maximality. Failure of the two rows, including coincident supports, gives a difference-two subgraph containing that pair and \(Y\). Restoring the part and \(h\) preserves difference and adds \(b,c\), contradicting the four-position exclusion. A marked \(h\) needs only split \(Y\), since its mark supplies the product. This completes a mixed edge at the last slot. For arbitrary \(i,j,k\) the path \(x,u,v\) with pairs \(P,t\) and \(j,k\) and middle input \(i\) works for some \(P,t\). The former is free by complementing the reversal, and the latter by split \(Y\).

**The other three products.** Apply the switch of Section 13 of Fixed at \(i\), asking for the opposite of the forced product. We obtain a mixed vertex accepting \(U\) from a saturated \(u\), while its designated partner is saturated at \(-U\). The third contact stays saturated. Thus there is still a signed phase for the exterior rows. The edge \(xp\) needs \(t=-Ubc\).

* For a positive \(ik\), \(v\) is isolated mixed since \(k=-U\). Simply split \(Y\) by one row.
* For a negative \(ci\), \(c=-U\) gives \(t=b\). Ask for \(Y_1=-b\) and one of \(j,k\) equal to \(-U\).
* For a negative \(iy\), \(Y_1=-U\) after labeling. Ask for \(b=-c\) and one of \(j,k\) equal to \(-U\). This gives \(t=U\).

In the last two cases, failure of both two-row counts would put the supports of both trials together in a subgraph of difference two. Indeed the individual obstructions share the two phases of the unchanged pair row. Their union would capture all of \(b,c,i,j,k\), impossible. This finishes the proof.
