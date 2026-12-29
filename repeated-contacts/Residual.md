# Further reductions for one forced negative pair at the terminal

Use the setup of OnePair.md with \(a=-a'\) in every ordinary assignment of \(C\). In particular \(a,a'\) are distinct vertices. Write \(z\) for the vertex holding the last slot of \(C\). This slot is a mark or an edge \(zh\). In the parallel layout \(p\) sees \(a,a'\) and \(q\) sees \(b,c\). In the crossed layout \(p\) sees \(a,b\) and \(q\) sees \(a',c\).

Suppose throughout that the terminal alternative fails. There is an ordinary assignment with odd \(F\) and split \(Y\) by the two-row observation of Zero.md. There is also an assignment with odd \(F\) and \(b=c\), since failure of the two-row test requires a subgraph of difference two capturing \(F,b,c\), excluded in OnePair.md. In any such assignment both positions at \(Y\) must have spin \(-b\), since \(t=-b\) is feasible on the path \(p,x,q\). Thus neither \(b\) nor \(c\) is a vertex at \(Y\). Also in every assignment with odd \(F\) and split \(Y\) we have \(b=-c\).

## Parallel layout off the defect

Here the slot at \(z\) must be an edge since \(C\cup\{p\}\) has only one other outgoing position. Suppose \(h\) is outside the defect. Reverse \(C\), using a common input from \(p\) at \(a,a'\), and saturate \(p\) at that input \(P\). This is possible by the three-contact identity. Discard the temporary input at \(z\), retaining its other two spins and their product. The mixed edge \(xq\) works for \(t=-Pbc\).

Outside \(C\), keep \(A\setminus\{x\}\) saturated, imposing ordinary triples except at \(h\). The two exterior rows prescribing odd \(F\) and the required parity at \(h\) for the mixed edge \(zh\) pass by the same argument as in CoreFour.md. Indeed a tight subgraph with both exterior positions at \(h\) would enlarge \(C\) on adding \(h\), and a subgraph of difference two with all six positions gives a bridge on adding \(h,u,v\). A mark at \(h\) handles its own row. If \(h=y\), use just the row on \(F\) and choose \(t\) for the edge \(zh\). For \(h\ne y\), choose \(t\) for the isolated \(y\). Complement the reversed \(C\) including \(p\) if necessary to get the required \(P\), preserving the product at \(z\). This proves that a parallel failure needs \(h=u\) or \(h=v\).

## An extension lemma for a subgraph of difference two

Assume there is a subgraph \(J\) of difference two as in the first outcome of OnePair.md, carrying \(b,c,Y\). It excludes \(C\), since a subgraph of difference two carrying \(W,Y\) was excluded. Write
\[
                 U=J\cup C\cup\{x,p,q,y\}.
\]
There are just three spare positions in \(U\), two in \(J\) and the slot at \(z\), all on side \(A\). Each is a mark or goes to the exterior. In particular neither \(u\) nor \(v\) is in \(U\).

**Lemma.** Any spins prescribed on the positions from \(U\) into the exterior can be extended there with the exterior \(A\) saturated, the defect mixed edge legal and all other exterior \(B\) vertices isolated mixed.

Use an artificial variable for each incoming position to an ordinary exterior triple, with one incidence there. At a marked exterior vertex the incident spins from \(U\) do not need a row. Let \(k\) count the prescribed positions at the defect, and let \(l\le 3-k\) count the artificial variables. There are \(4-k\) exterior defect positions. Necessarily \(k\le 2\), since for \(k=3\) adding the defect to \(U\) leaves a single edge out. No tight exterior subgraph contains two of the exterior defect positions. A tight subgraph without an artificial variable is a tight subgraph of the original system and one with such a variable has at most one further spare slot. Two artificial variables cannot be in one tight subgraph.

Use the phase system of the exterior. If \(k=2\), one nonzero row imposes the required product on the exterior pair, and complementation fits at most one artificial variable. If \(k=1\), require the product of the remaining three positions. For \(l=0\), use complementation alone. Otherwise prescribe their product relative to the first artificial variable, and prescribe the relative sign of the two artificial variables when \(l=2\). In the latter case a rank failure with all components tight would have to cancel three distinct defect parts against just one artificial part. A component of difference two capturing the three defect positions and both variables would need seven spare slots. This proves availability for \(k=1\), including the one-row case.

Let \(k=0\). For \(l\le 2\), use the row on all four defect positions and at most one pair row on artificial variables. The four distinct parts cannot be canceled by two, and a difference-two component cannot capture eight positions.

When \(k=0,l=3\), impose the two relative signs on the artificial variables and odd \(F\). In a violating subfamily let \(m\) components meet the three artificial variables. The space of combinations of the first two rows even on every component has dimension \(3-m\), exactly as in the last argument of OnePair.md. Hence either the \(m\) components have total difference at most two or they have total difference three and carry the entire defect list. The former uses six spare slots for the three artificial variables alone. Replacing these variables by their contacts in \(U\) gives a closed component missing the defect. The latter needs ten slots, impossible. This proves the lemma.

The lemma allows the spins on the three crossing positions to be specified independently even at coincident vertices. In applications they are prescribed inputs to the exterior. Consistency at their other ends is checked separately.

## A single switch in the crossed layout with \(J\) of difference two

Choose an assignment in \(J\) with \(Y\) split. By the extension lemma every such assignment has \(b=-c\). For a contradiction suppose \(b\) is not a vertex of either of the two spare positions in \(J\). Then \(b\) has two internal triple neighbors. If both off-pairs at these vertices were split, \(b\) could be flipped in isolation. Thus at least one off-pair is constant, and every constant off-pair has spin \(-b\). Switch \(b\) alone in \(J\) to mixed and saturate \(p\) at spin \(P=-b\) if both pairs are constant, \(P=b\) if just one. This gives a legal path of order three centered at \(b\). The mixed edge \(xq\) can be completed by the free \(t\) since \(Y\) is split.

The partner of \(b\) at \(p\) is \(a\). We switch \(a\) in \(C\) to mixed as well. If \(a\ne z\), the same argument about two internal off-pairs applies, using the forced opposite spins \(a,a'\). Complement the assignment of \(C\) to fit the prescribed \(P\) for the three-vertex path centered at \(a\). Apply the extension lemma to the unchanged positions going to the exterior. This works also for \(a'=z\).

If \(a=z\), its unique internal neighbor \(g\) has its pair off \(a\) constant, since \(a\) cannot be flipped in isolation. The spin \(E\) of this pair is freely selectable by complementing \(C\), independently of \(P\). A mark at \(a\) allows the one-mark edge \(ga\).

Otherwise apply the extension lemma with a temporary spin \(-P\) crossing to \(h\) and the actual spins crossing from \(J\). If \(h\) is outside the defect, its other two contacts are either constant at \(P\) or split, since \(-P\) gives a nonconstant triple. A possible mark is included in this pair. In the constant case put \(E=P\) and in the split case put \(E=-P\). The path \(g,a,h\) works in either case, with at most one endpoint mark.

If \(h=u\), write \(I\) for the remaining spin at \(u\) and \(D,L\) for the pair at \(v\). The temporary solution gives \(P=IDL\). Replace the temporary edge at \(a\) and the old mixed edge \(uv\) by the mixed path \(g,a,u,v\). The choices are the following.
\[
\begin{array}{c|cc|ccc}
(D,L)&E&P&ga&au&uv\\ \hline
(I,I)&-I&I&I&-I&-I\\
D\ne L&I&-I&-I&I&-I\\
(-I,-I)&I&I&-I&-I&I
\end{array}
\]
These are the four-vertex rules of CoreFour.md. The case \(h=v\) is symmetric. The products and nonconstant triples at the other vertices have not changed. Set \(t\) for \(xq\) after all phases have been chosen.

Consequently in any crossed failure with \(J\) of difference two, **both spare positions of \(J\) are at the very vertices \(b,c\)**, one each. A mark there is impossible, since the one internal neighbor and its mark allow the one-mark mixed edge for either \(P\) in the same proof. Each must therefore be a crossing edge. In particular neither \(b\) nor \(c\) has two internal neighbors. Each has one, say \(g_b,g_c\), which must have constant off-pair at \(-b,-c\) respectively whenever \(Y\) is split. This follows again by flipping a single variable and using extension. The two internal neighbors are distinct, since \(b=-c\) precludes both pairs being constant at a common neighbor.

## The second outcome with a subgraph of difference three

Let \(J\) now have difference three and contain \(b,c,Y,F\) as in the second outcome of OnePair.md. Write \(w\) for the vertex of its one last position. Opposite \(J\) is \(C\) with its last position at \(z\). The two remaining positions are both marks or give a nonempty even tail \(L\) with vertices \(h_C,h_J\) facing \(C,J\), respectively. The parallel layout was already excluded since \(h_C\) cannot be on the defect.

Inside \(J\) choose an assignment with odd \(F\) and split \(Y\), which exists by restriction of the global assignment. Then \(b=-c\). More generally every such assignment has \(b=-c\), since the two positions of \(C,J\) can both stay saturated with arbitrary spins. Indeed marks accept them and any intervening even tail can make \(h_C,h_J\) both mixed with any prescribed relative sign of their free spins.

If \(z\) differs from \(a,a'\), reverse \(C\) so that both off-pairs at \(a,a'\) are constant at the same spin \(D\), as in Zero.md. Complete the mixed path \(a,p,x,q,a'\) with consecutive edge spins \(-D,-b,b,-D\) and \(t=D\). All five vertices are unmarked. The third position of \(C\) is on an isolated mixed vertex. When marked, choose its bit freely to complete the triple. In the even-tail case, fix the free bit at \(h_J\) to match \(w\) and require \(h_J\) mixed. By the even-tail bound for \(Y\) in BipartiteTails.md an isolated mixed \(z\) with four units at the crossing always fits. A forced minority bit is accepted in either spin and a majority bit, when available, can be selected with either spin.

If \(z=a\) or \(a'\), the same reversal and path work whenever \(L\) admits \(h_J\) mixed and \(h_C\) saturated. First fit the bit at \(h_J\) to \(w\) by complementation, then set \(D\) to the bit supplied by \(h_C\). This replaces the temporary bit needed in the off-pair at \(z\). By EvenDoubleMark.md this leaves just the cases of two marks instead of \(L\), a marked singleton \(L\), or a four-cycle \(L\) whose two other vertices have marks \(P,P\).

Assume by relabelling that \(z=a\). If \(c\) is neither a contact vertex of \(F\) nor \(w\), then \(c\) has two internal ordinary neighbors and no contact at \(Y\). At least one off-pair at its internal neighbors is constant, since \(c\) cannot flip independently without changing \(F\) or \(Y\). Thus switch \(c\) and \(a'\) to mixed, making \(q\) saturated as in the single-switch proof. The slot at \(z\) remains saturated. Fit \(z,w\) to the marks or the tail as above, and complete \(xp\) by the free bit at \(x\).

If \(b\) is neither a contact vertex of \(F\) nor \(w\), switch \(b\) instead, saturating \(p\) at its required spin \(V\). Switch \(a=z\) to mixed, with \(g\) its internal neighbor having constant pair off \(a\). A mark at \(a\) gives the one-mark edge \(ga\). For the marked singleton \(h=h_C=h_J\), choose its mark opposite the spin at \(w\), giving a split pair off \(a\). In the square, make the two marked vertices saturated at opposite spins. Thus \(h_J\) is isolated mixed and \(h_C\) has a split pair off \(a\). In either case choose the constant pair off \(a\) at \(g\) to have spin \(-V\), giving the path \(g,a,h_C\). Finish \(xq\) by the free bit as before.

Consequently a failure in the second outcome requires both \(b,c\) to be in the set consisting of the four contact vertices of \(F\) and \(w\). In particular at least one is a physical vertex of \(F\).

### A prescribed switch at the other contact

For the exceptional cases with \(z=a\), we need a slightly more flexible version of the switch in \(C\).

**Lemma.** For either sign \(Q\), make \(a\) saturated at \(-Q\) and \(a'\) mixed with input \(Q\) from a saturated \(q\). This is possible regardless of whether \(a\) has a mark or a remaining outgoing position. In the latter case its outgoing spin is \(-Q\).

Take an original assignment with \(a=-Q,\ a'=Q\). At the two neighbors \(d_1,d_2\) of \(a'\) inside \(C\), at least one off-pair is constant at \(-Q\), by the forced opposite spins. If just one pair is constant in some solution, switching \(a'\) to mixed suffices by the three-vertex rule. Suppose both are constant in every solution.

Delete \(a',d_1,d_2\) from the incidence system of \(C\). In every assignment of this smaller system, both off-pairs must be constant. Otherwise the assignment would extend by choosing the spin at \(a'\) to satisfy the other pair, contradicting the supposition. By the single-row test the two positions of each pair lie in a maximal tight part \(T_i\) of this smaller system. The parts are disjoint since one tight part has only three slots. Neither contains \(a\), which already needs two slots of its own. Each has one more slot, necessarily an edge to an ordinary vertex \(r_i\) of \(B\) outside these parts and the deleted vertices. The parts are unmarked.

Reverse \(T_1\) and saturate \(d_1\) at \(-Q\), giving the same input at the two designated contacts of \(T_1\). This is possible by the three-contact identity. The vertex of the last slot of \(T_1\) is mixed, with a fixed pair away from that slot. Retain an original assignment in \(T_2\), with phase free. Thus \(d_2\) sees a constant pair away from \(a'\). The mixed edge \(a'd_2\) works since the other pair is \(Q,-Q\).

Keep \(A\) saturated in the remaining region of \(C\). Make \(r_1\) and the last contact of \(T_1\) a mixed edge. Represent the input supplied by \(T_2\) by an artificial degree-one variable at \(r_2\) when \(r_1\ne r_2\). We can impose the required parity on the off-pair at \(r_1\). If \(r_1=r_2\), choose the phase of \(T_2\) directly. Otherwise, failure of the single-row test would give a tight part containing both off-pair positions. It cannot use the artificial variable, which requires two further spare positions. Adjoining that tight part and \(r_1\) to \(T_1\) contradicts its maximality in the smaller system. Complement the remaining region including \(T_2\) if needed to set \(a=-Q\), preserving both mixed edges. This proves the lemma.

### Finishing the second outcome

In all that follows we may use either of two assignments in \(J\), one with odd \(F\) and split \(Y\), the other with odd \(F\) and \(b=c\). The first gives \(b=-c\). In either one, switching \(b\) to mixed with \(p\) saturated at \(V\) allows us to take \(a'=-V\) and \(t=c\), so the edge \(xq\) works. Indeed switch \(a\) to mixed as in the preceding argument. Its internal neighbor \(g\) has constant off-pair at \(a'\), which we choose as \(-V\). With a remaining tail use the split pair at \(h_C\) there as long as \(w\) stays saturated. If \(a\) is marked, the one-mark edge \(ga\) suffices. Similarly, when switching \(c\) to mixed with \(q\) saturated at \(Q\), use the prescribed-switch lemma for \(a=-Q\) and put \(t=b\), giving the edge \(xp\). These choices of \(t\) are legal even when \(b=c\), since the two \(Y\) contacts are then opposite to \(b\).

First suppose \(w\) is one of \(b,c\) and is not a contact vertex of \(F\). Start with split \(Y\). The unique internal neighbor of \(w\) has constant off-pair at \(-w\), since \(w\) cannot flip independently. Switch \(w\) to mixed. A mark at \(w\) gives a one-mark edge, so suppose there is an intervening even tail.

* If \(w=c\), take \(Q=c\). At \(h_J\) use a split pair, by choosing the mark opposite the saturated \(a\) in the singleton or saturating the two marked vertices of the square at opposite spins. This gives the three-vertex path centered at \(c\).
* If \(w=b\), both ends \(a,b\) facing the tail are mixed and \(p\) is saturated at \(V\). Make \(h_C,h_J\) saturated at the same spin \(-V\), allowed both in the singleton and the square. The two mixed edges from \(a,b\) to their respective internal neighbors work, since each sees the split pair \(V,-V\) at \(a,b\).

Thus assume \(b,c\) are both physical contact vertices of \(F\). We can always choose one of our two assignments so that the unique minority position of \(F\) is adjacent at a defect endpoint to a position of \(b\) or \(c\). If \(b,c\) meet the same endpoint, use split \(Y\), so one of \(b,c\) is the minority position. Otherwise use \(b=c\), so one of the other positions is the minority. In either case let \(d\) be the contact among \(b,c\) sharing that endpoint with the minority, and name the endpoint \(u\). Write \(D\) for the majority spin. The spins before the switch are \(D,-D\) at \(u\), with \(d=D\), and \(D,D\) at \(v\).

Make \(d\) mixed and saturate its neighbor in \(\{p,q\}\) at spin \(R\). When \(d\ne w\), it has one further neighbor \(j\), an ordinary triple vertex. The pair at \(j\) away from \(d\) is either constant at \(-D\) or split. The path \(j,d,u,v\) works in the former case with \(R=-D\) and successive spins \(D,D,-D\), and in the latter with \(R=D\) and successive spins \(-D,D,-D\). Complete the side at \(C\) and the edge incident with \(x\) as above.

If \(d=w\) has a mark, the path \(d,u,v\) works with a split pair at \(d\) by using the mark opposite \(R\). If \(d=w=b\) faces the tail, put \(R=V\) and take \(h_C,h_J\) saturated at \(-V\), as above. This gives both the split pair at \(d\) and the legal mixed edge at \(a\).

It remains that \(d=w=c\) faces the tail. For the square use \(R=Q=D\), with \(a=-D\). Give \(h_J\) a split pair by saturating the marked vertices at opposite spins. This gives the same four-vertex path with split first pair, with \(h_J\) in place of \(j\). For the singleton \(h=h_J=h_C\) with mark \(P\), use the same path with \(Q=D,\ a=-D\) and mark bit \(D\). Its first edge has spin \(-D\), so the mark is a minority bit and costs one as required.

For the singleton with mark \(N\), change the assignment in \(J\). Keep \(c\) at \(u\), write \(I\) for its partner there, \(K,L\) for the pair at \(v\). When \(b,c\) are at the same endpoint, choose \(b=c\), giving \(K\ne L\). Otherwise choose split \(Y\), so \(b=-c\). If \(K=L\) in this case, the two spins equal \(b\), and odd \(F\) gives \(I=b\). Thus either \(K=L=I\) or \(K\ne L\).

* For \(K=L=I\), take \(Q=I,\ a=-I\) and use mark spin \(-I\) at \(h\). The path \(h,c,u,v\) uses successive spins \(I,-I,-I\).
* For \(K\ne L\), take \(Q=-I,\ a=I\) and use mark spin \(I\) at \(h\). The path uses successive spins \(-I,I,-I\).

In both cases the mark bit is in the majority at \(h\), as required for cost one. The prescribed-switch lemma supplies the rest of \(C\) and \(t=b\) works. This proves the terminal alternative whenever the second outcome of OnePair.md occurs.

## Completion of the crossed layout in the first outcome

Return to \(J\) of difference two, with the spare positions at \(b,c\), both outgoing edges. We need two observations.

### The available signs after deleting one boundary vertex

Fix the spin \(c\) arbitrarily. In \(J\) we will switch \(b\) to mixed. We can arrange **either prescribed constant spin** at the off-pair of \(g_b\), while keeping \(c\) saturated at its chosen spin and \(y\) isolated mixed with \(t=c\). The same holds interchanging \(b,c\).

Indeed a solution with split \(Y\) has \(b=-c\) and gives the constant spin \(c\) at the pair of \(g_b\), as shown above. To get the opposite spin, consider
\[
                        T=(J-\{b,c\})\cup\{y\}.
\]
Viewed with \(B\) as variable side, this is a three-contact tight part. Its three available positions are the two toward \(b,c\) at \(g_b,g_c\), and the free position at \(y\). The difference of counts is one in that orientation. It is connected, since every component would have positive difference. The vertices \(g_b,g_c,y\) are distinct.

In the reversed orientation of this part, which restores the original saturation of \(A\), the three input spins \((b,c,t)=(D,D,-D)\) are impossible for either \(D\). In fact all assignments of \(J\) with \(b=c=D\) have both positions of \(Y\) equal to \(-D\), by the exterior extension lemma and the assumed failure. By the three-contact identity all forward solutions on \(T\) must therefore have boundary vector \(\pm(1,1,-1)\). In particular the remaining six reversed input vectors are equiprobable. Explicitly, their probabilities are
\[
 \frac18\left(1-\frac{bc-bt-ct}{3}\right)=\frac16 ,
\]
where the spins in this formula are the three specified inputs. The probabilities count assignments uniformly, since the vertex weights are constant on the allowed tuples.

Compare the assignments with \(b=c=t\) and with \(b=-c,\ t=c\), keeping \(c\) fixed. If in all assignments of the former kind the pair at \(g_b\) were split, each could be mapped injectively to the latter kind just by flipping the input at \(g_b\). This map would be onto by equal counts. But the latter assignments include a split \(Y\) assignment whose pair at \(g_b\) is constant, impossible for an image. Thus some assignment of the former kind has the pair constant, necessarily at \(-c\). This proves the observation.

### A choice of side in the prescribed switch

We can choose a contact \(d\) of \(C\) among \(a,a'\) so that for either prescribed spin \(V\), \(d\) can be made mixed with input \(V\) from its saturated neighbor among \(p,q\), keeping the other contact saturated at \(-V\) and the vertex \(z\) saturated. If \(z\) repeats a contact, choose the other contact by the prescribed-switch lemma. Suppose \(z\) distinct from both.

For each candidate \(d\), repeat the proof of that lemma with \(d\) in place of \(a'\). If the off-pairs of the two internal neighbors of \(d\) can include a split pair, we are done. Otherwise obtain the two disjoint tight parts \(T_1,T_2\) in the smaller system as there. If one remaining slot is an edge to an ordinary vertex in the smaller system, use this piece as \(T_1\) and reverse it as in that proof. This leaves the other designated contact and \(z\) saturated because neither is in \(T_1\). In case \(T_2\) has no third edge to an ordinary vertex, simply omit the artificial variable from the exterior calculation. Its own independent phase can still be chosen. Complement the retained vertices outside the reversed part if needed to fit \(-V\) at the other contact.

It remains possible that the third slots of the two parts are precisely the two positions at the other contact and \(z\). In this event deleting \(d\) from \(C\) separates those two vertices. Indeed each \(T_i\) together with the respective internal neighbor of \(d\) is a component of \(C-d\). This obstruction cannot hold for both candidates, since if \(a\) separates \(a'\) from \(z\), there is a path from \(a\) to \(z\) avoiding \(a'\). Thus a suitable side exists.

### Joining the switches

Relabel to take \(d=a\), so \(p\) is saturated at \(V\) and \(a'\) is saturated at \(-V\). Fix the spin at \(c\) and set \(t=c\). The edge \(xq\) is legal since its off-pairs are \(V,c\) and \(-V,c\). The first observation allows arbitrary common spin \(E\) on the pair at \(g_b\), retaining \(c,t\).

Apply the exterior extension lemma with the actual spins from \(z,c\) and a temporary spin \(-V\) from \(b\). If \(z\) is marked, use just the other two inputs. At the outgoing neighbor of \(b\) we now proceed exactly as in the single switch with \(a=z\). Outside the defect a constant pair must be \(V,V\), in which case choose \(E=V\), or the pair is split, in which case choose \(E=-V\). This completes the path through \(b\) with center input \(V\). If the outgoing neighbor is a defect endpoint, the temporary assignment gives \(V=IDL\), and the displayed four-vertex table with \(P=V\) gives the required \(E\) for the mixed path starting at \(g_b,b\). A repeated outgoing neighbor of the other positions causes no problem since \(z,c\) stay saturated. The choice of \(E\) changes no spin supplied to the exterior. All mixed marks are isolated or on a path of order at most three. This completes every crossed case.
