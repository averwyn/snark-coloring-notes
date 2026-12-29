# Two terminals adjacent to the defect

In the last geometry of Section 17 use the sufficient terminal statuses in Central.md. Both \(a,b\) are adjacent to the defect. Neither is an endpoint and \(u,v\) are unmarked.

## Different endpoints

Let \(a\) meet \(u\) and \(b\) meet \(v\). Saturate \(B-\{u\}\), leaving \(b\) isolated mixed. Let \(c\) be the neighbor of \(u\) besides \(v,a\). On \(a,u,c\) the off-lists are \((P,t),(V),(D,E)\), where \(V\) is the spin at \(v\) and \(t\) is free. A sufficient equation is \(PVDE=+1\). For \(D=E\), use \(P=V,t=D\) for a constant or odd list, and for \(D=-E\) use \(P=t=-V\). A mark at \(c\) can meet this equation at cost at most two. Otherwise use the single-row test on the ordinary triples at other unmarked vertices of \(A\) except \(b\). Failure requires two tight pairs. The part containing \(V\) has two spare positions at \(v\) itself, toward \(u,b\). Its third contact differs since none of \(P,D,E\) is at \(v\) by triangle exclusion. Section 3 permits either product there while preserving saturated contacts.

## A common endpoint

Let \(u\) meet \(a,b\). Write \(p,q\) for their respective other neighbors and \(d,e\) for the neighbors of \(v\) other than \(u\). First suppose at most one of \(d,e\) is marked. Saturate \(B-\{v\}\). The spin at \(u\) is entirely free since \(a,b\) are isolated mixed. Thus on \(d,v,e\) it suffices that the four outside spins be constant or odd. With one mark use it for odd parity at cost at most two.

Otherwise ask for odd parity. Failure requires two tight pairs. Different products work immediately, and two positive products can be aligned by the single-row test. Allow any modified internal pattern preserving saturated contacts. Hence assume both products forced negative. The last vertex of each part differs from its designated contacts by Section 3. Choose a part whose third slot does not lead to \(b\). At most one such edge exists away from \(u\). Reverse this part as in Section 8, with \(u\) supplying a free input to \(v\). The other part has opposite contacts. The two cases give a mixed edge or a path of order five. If the last slot leads to an ordinary vertex, prescribe the product of its two other inputs by the single-row test since they are in distinct phases. A mark there or the free position at \(a\) permits the same prescription. If the last slot is a mark itself, that vertex is isolated mixed. In all cases \(a\) is mixed and \(b\) isolated mixed.

## Both \(d,e\) marked

Saturate \(A-\{a,b\}\), omitting \(p,q,u,v\) and marked mixed vertices from ordinary triples. Write \(Z\) for the pair at \(d,e\). They occupy distinct phases since their marks and two positions toward \(v\) need four slots. Either product on \(Z\) is available.

Try \(a\) mixed and \(b\) saturated at \(G\). For unmarked \(p\), let \(L\) be its other pair. On \(p,a,u,v\) the off-lists are \(L,(t),(G),Z\). With \(t\) free the exact table from alternating majorities is
\[
\begin{array}{c|c}
 L & \text{allowed } Z\\ \hline
(G,G)&\text{split or }(-G,-G)\\
\text{split}&(-G,-G)\\
(-G,-G)&(G,G).
\end{array}
\]
Interchanging \(a,b\) is allowed since the statuses differ.

If \(p=q\) it is unmarked by bridgelessness. Give \(b\) the spin of the third neighbor of \(p\), choosing \(d,e\) split. Assume \(p\ne q\). For unmarked branches write \(R\) for the analogous pair at \(q\). The unused branch must be nonconstant after adjoining \(G\). The table in either direction succeeds for different products of \(L,R\), opposite constant pairs, or two split pairs with \(Z\) constant. Ask first for different products. Failure forces two tight pairs among the four positions. Unequal products within the parts finish directly. For two positive products put opposite spins on the parts. This gives opposite constants in the parallel layout but two split pairs in the crossed layout. For two negative products the parallel layout gives split pairs. In the crossed layout \(L,R\) are opposite constants or both split.

When needing split pairs together with constant \(Z\), choose \(Z\) constant first. In the crossed positive layout we also need opposite spins on the two repeated parts. The two equations pass the rank test unless a subgraph of difference two holds all four branch slots and two slots toward \(v\), impossible since \(d,e\) need two further slots for their marks.

With just one branch marked let it be \(q\). Then \(G\) is unrestricted. Odd parity on \(L,Z\) suffices. Failure puts \(d,e\) in parts each holding one position of \(L\). By Section 3 either relative product may be changed when the other contact differs from its marked vertex. Otherwise \(p\) meets both \(d,e\), and \(ub\) is the only edge leaving \(\{a,u,v,p,d,e\}\), contrary to bridgelessness of \(K\).

## Both \(p,q\) also marked

Let \(i,j\) be the neighbors away from \(a,b\) of \(p,q\) respectively. If \(p\) has mark \(N\), the same four-vertex path works for any spin at \(i\) and any \(Z\). For split \(Z\) set \(G\) and the mark equal to the spin at \(i\). For \(Z=(D,D)\), if \(i\) has spin \(D\) choose \(G=-D\) and mark \(-D\). Otherwise choose \(G=D\) and mark \(-D\). These are majority marks. Symmetry covers \(q\) marked \(N\).

Let both marks be \(P\). It suffices to attain \(d=e=D\) and \(i=-D\) in spin. Set \(G=-D\) and use the mark \(D\) at \(p\), a minority. The mark at the unused branch completes its isolated triple. We can also exchange \(i,j\).

If either of \(i,j\) is physically one of \(d,e\), say \(i=d\), this vertex is an independent singleton. Choose \(e=-j\) by the single-row test or Section 3 if they share a part but differ as vertices. Then set \(d=e\). If \(j=e\) as vertices as well, the whole graph consists of the two length-four paths between \(u,v\) and the defect. Saturate \(v,p\) at \(+1\) and \(b\) at \(-1\). On \(ua\) the off-pairs are \((-1,+1),(+1,+1)\) in the order \(u,a\). The vertex \(d\) is isolated mixed, and on \(qe\) the off-pairs are \((-1,+1),(+1,+1)\) in the order \(q,e\), with the second spin the mark. Use spin \(-1\) on both mixed edges. At \(q\) the minority mark costs one and at \(e\) the mark costs at most two.

Suppose there are no physical coincidences with \(d,e\). If neither target \(d=e=-i\) nor \(d=e=-j\) can be met, subgraphs of difference two contain \(d,e,i\) and \(d,e,j\) respectively by the two-equation count, including coincident phases via two singletons. Since \(d,e\) occupy distinct phases their union has difference two. Its six slots are exhausted by the two marks, the two positions toward \(v\), and the positions toward \(p,q\). Choose \(d=e=D\). Both \(i,j\) must then have spin \(D\). Change \(i\) to mixed. Every ordinary neighbor of \(i\) with constant off-pair has that pair at \(-D\), and there is at least one such neighbor, since otherwise \(i\) could flip independently.

If \(i\ne j\), its two neighbors besides \(p\) are ordinary by the exhausted slots. Saturate \(p\) at \(-D\) if both off-pairs are constant and at \(D\) if just one is. The mixed path centered at \(i\) now works. If \(i=j\), its only ordinary neighbor has constant pair \(-D,-D\). Saturate \(p\) at \(-D\) and give \(q\) mark \(-D\). In both cases saturate \(b\) at \(-D\). For \(i=j\) this gives the constant list on the path through \(i\) ending at \(q\), whose sole mark fits. Otherwise \(q\) is isolated mixed. Finally the path \(a,u,v\) has center input \(-D\), last pair \(D,D\), and first pair made split by the free bit of \(a\). This finishes the proof.

