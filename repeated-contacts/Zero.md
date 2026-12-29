# Two repeated pairs in the four positions at the terminal

Use the hypotheses of *Separated contacts without a cyclic cut condition* up to the two contact restrictions. Thus \(H=G-r\) is bridgeless, \(H-uv\) has parts \(A,B\), and \(x\in A,\ p,q,y,u,v\in B\) are distinct cubic vertices of \(G\), with \(p,q\) the neighbors of \(x\) in \(H\). Use variables \(A\setminus\{x\}\), ordinary triples at the cubic vertices of \(B\setminus\{p,q,y,u,v\}\), and the four, two and four positions \(W,Y,F\) at \(p,q\), at \(y\) and at \(u,v\), respectively.

**Theorem.** Suppose the four positions of \(F\) lie in four distinct maximal tight parts, and the four positions of \(W\) lie in two maximal tight parts with two in each. Then the terminal alternative holds. There is no restriction on overlaps between the lists.

A tight part has three spare positions. The two contacts of \(Y\) are in distinct maximal tight parts, since adding \(y\) to a part containing both leaves at most one edge to the nonempty remainder. Call the two parts at \(W\) \(T_1,T_2\). Their third slots are edges \(z_i h_i\), with \(z_i\in A\cap T_i\) and \(h_i\in B\) in the exterior of
\[
                     U=T_1\cup T_2\cup\{p,q,x\}.
\]
Indeed this set has only two slots left in \(H\) and the outside contains \(y,u,v\). They must lead to different vertices, since adding a common endpoint would again leave at most one edge to a nonempty remainder. In particular both pieces are unmarked.

## Phases before any reversals

Fix an ordinary assignment within each maximal tight part, retaining one phase bit to complement its spins. Every remaining triple meets three different parts by maximality, so gives a signed nonconstant triple on the phases. The incidence test applies as in *Two four-position rows in the central piece*. Expanding a phase subgraph preserves its difference and captures all the positions of the lists in the parts involved. The only tight components in the phase system are singleton variables.

The two rows prescribing odd parity on \(F,Y\) can always be imposed together. In an all-tight obstruction their different support sizes exclude cancellation. Otherwise the only possible failure involves one component of difference two containing all six positions. Adding \(u,v,y\) would close a component of \(H\) missing \(x\). This is impossible.

If the products of the two designated spins in \(T_1,T_2\) can be different, choose such internal solutions before solving these rows. Then \(W\) is odd irrespective of phase. The path \(p,x,q\) determines the saturated exit spin \(t\), the split pair at \(y\) accepts it and \(uv\) works. It remains to consider two products forced to the same sign in all separate assignments.

### Both products are positive

Write \(s_1,s_2\) for the two parts. Prescribe odd parity on \(F\), equality of the two repeated spins in \(s_1\) with the two in \(s_2\), and inequality of a chosen contact of \(Y\) with the common spin. This makes \(W\) constant at \(t\), and \(y\) accepts \(t\). Let \(j\) be the part of the chosen contact. Use only choices with \(j\notin\{s_1,s_2\}\), of which there is at least one since \(h_1,h_2\) are distinct.

In phase coordinates the three supports are the four parts of \(F\), \(\{s_1,s_2\}\), and \(\{s_1,j\}\). They are independent since three parts cannot contain all four. We claim that rank failure gives an incidence subgraph of difference two containing \(s_1,s_2,j\). In the rank test let \(d\) denote the dimension of combinations even on every component. All-tight failures are excluded by independence.

* For \(d=2\) there is one component of difference two and all others are singletons. All nonzero coefficient columns on the singletons are identical. Count the nine positions consisting of \(F,W\) and the chosen contact. At least three must be on the singletons. The columns of \(s_1,s_2,j\) are distinct from one another and from the column of a part carrying just \(F\) among these positions. The part \(j\) accounts for at most two positions. Either \(s_i\) could account for three only if it also contains a position of \(F\). In that event adding this singleton to the component of difference two gives a subgraph of difference three containing all nine positions. This is impossible as shown below. Thus only positions in parts outside \(s_1,s_2,j\) can be on the singletons.
* For \(d=3\) no used part is a singleton, and \(s_1,s_2,j\) must be in a common component by the two pair rows. A single component of difference three covering all nine positions is impossible. The common component therefore has difference two.

Indeed a subgraph of difference three covering all nine positions uses all its spare positions. Adding \(p,q,x,u,v,y\) leaves at most one edge out in \(H\), the second contact of \(y\). It cannot exhaust \(H\) since that second contact would require a tenth spare position. This proves the claim.

If the other contact of \(Y\) already belongs to \(s_1\) or \(s_2\), the claimed subgraph covers all of \(W,Y\). Otherwise a failure for each choice gives two such subgraphs. Their intersection includes two distinct maximal parts, so has difference at least two. Their union has difference at most two and covers \(W,Y\). In both cases adding \(x,p,q,y\) would close a component missing \(u,v\). Some choice must therefore succeed.

## Both products are negative

The two designated vertices within each part are now distinct and have opposite spins in the original orientation. In reverse, by the three-contact identity, we can arrange that the off-pairs at these two vertices are both constant at the same spin. Indeed the reversed product has mean \(1/3\). Conditional on all positions except the two designated inputs, they are independent and their product has mean zero unless both are forced. A positive mean therefore yields the indicated two constant pairs. Their common spin can be prescribed by complementation. We may discard the two temporary inputs after fixing the off-pairs. One of the vertices can also be \(z_i\).

We distinguish the layout with both contacts of one part at \(p\) and both of the other at \(q\), called parallel, from the crossed layout in which each part meets both \(p,q\). A repetition at \(z_i\) means it is one of the two designated vertices in its part.

### Exterior rows

Keep \(A\) saturated outside \(U\) for now. Omit triples at \(u,v,y\) and at every \(h_i\) that will meet a mixed \(z_i\). When \(z_j\) is retained saturated, a position from \(z_j\) to an ordinary triple at \(h_j\) can be represented by a degree-one variable. Its chosen spin is met by the phase of \(T_j\). A tight subgraph using this variable would lift to a tight subgraph of the original system by replacing it with \(T_j\). Thus any exterior positions of \(F\) remain in different tight parts.

If \(h_i\) is unmarked and outside \(u,v,y\) and is to meet a mixed \(z_i\), either parity is available on its two exterior neighbors. Failure gives a tight exterior subgraph containing both positions. It cannot contain an artificial variable since that would require two further spare slots. Adjoining it together with \(h_i\) enlarges \(T_i\) at unchanged difference one, impossible.

If neither \(h_i\) is an endpoint of \(uv\), we can impose one such parity and odd weight on \(F\) simultaneously. The four distinct tight parts at \(F\) prevent an all-tight failure. Any other rank failure would put all six positions in one component of difference two. Adding \(h_i,u,v\) would leave only the crossing to \(z_i\). Likewise if neither endpoint is \(y\) and neither meets the defect, odd weight on \(F,Y\) is available simultaneously, as before. When both \(h_i\) are defect endpoints, the two remaining exterior positions of \(F\) can be prescribed any relative parity by the one-row test.

### One reversed piece with an independent exit spin

In the parallel layout choose either piece \(T_1\) to reverse, naming its common neighbor \(p\). In the crossed layout this construction uses a piece \(T_1\) with no repetition at \(z_1\). Keep \(T_2\) in its original orientation.

* In the parallel layout saturate \(p\) at spin \(t\). Reverse \(T_1\) with both incoming spins \(t\), using a temporary third input. Such equal spins are possible by the three-contact identity. The edge \(xq\) then works with exit spin \(t\), since the other two contacts of \(q\) are opposite.
* In the crossed layout use the two constant off-pairs of spin \(t\) in \(T_1\). For spins \(S,-S\) in \(T_2\) at \(p,q\), respectively, use the path from the first reversed contact through \(p,x,q\) to the second. Its edge spins in order are \(-t,-S,S,-t\). Its majority spins alternate and the exposed spin at \(x\) is \(t\).

The two positions at \(z_1\) other than the crossing have now been fixed. Discard the temporary third input. Complementing \(T_1\) and changing \(t\) together preserves the product of the off-pair at \(z_1\). The phase at \(T_2\) may be chosen independently.

If \(h_1\) is not a defect endpoint, use the mixed edge \(z_1h_1\). For \(h_1\ne y\) the necessary parity there follows by the exterior rows, or directly from its mark. If \(h_2\) is on the defect, set the phase at \(T_2\) to give odd parity on \(F\), otherwise use the row on \(F\). Choose \(t\) last to keep \(y\) isolated mixed. When \(h_1=y\), no row there is needed. Set \(t\) last to give odd parity on the edge \(z_1y\), using the unchanged product at \(z_1\).

If \(h_1=u,\ h_2=v\), write \(I,J\) for the exterior contacts at \(u,v\). Use the mixed path \(z_1,u,v\). If the fixed pair at \(z_1\) is split, impose \(I=-J\) and take \(z_2=J\). Either phase at \(T_1\) works. If the pair has repeated spin \(D\), impose \(I=J\). For \(D=I\) take \(z_2=J\), obtaining a constant list. For \(D=-I\) take \(z_2=-J\), obtaining an odd list with majority \(-I\). Again either phase works, so \(t\) is available to complete \(y\).

### A repeated contact facing a vertex off the defect

We use the following facts for a crossed piece \(T_i\) with \(z_i\) at \(p\). Call its contact at \(q\) \(e_i\). The vertex \(z_i\) has one internal neighbor \(g_i\). In every original solution the pair at \(g_i\) away from \(z_i\) must be constant at the spin of \(e_i\). Otherwise changing \(z_i\) alone preserves the triples and contradicts the opposite spins. In reverse we can put any spin \(G_i\) at \(g_i\) and make the off-pair at \(e_i\) constant at \(G_i\), by the two constant off-pairs above. Discard both temporary outside inputs at \(z_i\) after fixing \(g_i\). These statements also hold upon exchanging \(p,q\).

Suppose exactly one of \(h_1,h_2\) is a defect endpoint. Name it \(h_2=u\). If the preceding construction does not apply, the layout is crossed and \(z_1\) repeats a contact, say at \(p\). This time saturate \(x,y\) together. Outside \(U\) saturate all of \(B\) except \(u\), in particular \(h_1,v\). The other neighbor \(I\) of \(u\), besides \(v,z_2\), is an exterior vertex of \(A\). Use ordinary triples at all unmarked exterior vertices of \(A\) except \(I\). Make \(Iu\) a mixed edge, setting the spin at \(z_2\) by the phase of the retained \(T_2\) to give odd parity. A mark at \(I\) allows either phase.

Write \(S,-S\) for the two spins now supplied by \(T_2\) at \(p,q\). Saturate \(x\) at \(S\) and reverse \(T_1\) with \(G_1\) opposite the spin at \(h_1\). The mixed edge \(pz_1\) sees a constant pair at \(p\) and a split pair at \(z_1\). The mixed edge \(qe_1\) sees a split pair at \(q\) and a constant pair at \(e_1\). This proves the assertion when exactly one attachment reaches the defect.

### Both third positions repeat

Only the crossed layout with repetitions in both pieces and either zero or two attachments to the defect remains. Return to \(A\) saturated in the exterior. In a simultaneous reversal put saturated spins \(P,Q\) at \(p,q\). In each piece choose \(G_i\) opposite the spin of the neighbor of \(e_i\) among \(p,q\). Then \(e_i\) is isolated mixed. The off-pair at each \(z_i\) has product \(-PQ\).

**Neither attachment reaches the defect.** If neither \(h_i\) equals \(y\), impose odd weight on \(F,Y\). The pair at \(y\) accepts either \(t\). If one \(h_i\) is \(y\), impose just the row on \(F\). At each \(h_i\) consider its other two contacts, one being \(t\) when \(h_i=y\). A mark in such a pair is freely selectable. If the two pair products can be made equal, take \(PQ\) equal to this common product. The two mixed edges \(z_i h_i\) now work. Choose the simultaneous sign of \(P,Q\) to make \(x\) isolated mixed for the chosen \(t\). This includes every case with \(h_i=y\) or with a marked \(h_i\).

Assume the pair at \(h_1\) is split and the pair at \(h_2\) is constant at spin \(D\). Both are unmarked and \(y\) accepts either \(t\).

* Suppose \(z_1,z_2\) meet \(p\). Use the original assignments in the two pieces, with \(e_1=-D,\ e_2=D\), then switch both \(z_i\) to mixed. Saturate \(p\) at \(D\). The path \(g_1,z_1,h_1\) uses an odd list with majority \(-D\), and \(g_2,z_2,h_2\) uses a constant list at \(D\). The mixed edge \(xq\) works with \(t=D\).
* Suppose \(z_1\) meets \(p\), \(z_2\) meets \(q\). Keep \(T_2\) in the original orientation at \(z_2=-D,\ e_2=D\), making \(h_2\) isolated mixed. Change \(e_2\) to mixed. Its two internal neighbors were ordinary triple vertices, with at least one pair away from \(e_2\) constant at \(-D\), since otherwise \(e_2\) could be flipped alone. Every constant pair has this spin. Use the path with center \(e_2\), saturating \(p\) at \(P=-D\) if both are constant, \(P=D\) if just one is. Reverse \(T_1\) with \(G_1=P\). The edge \(z_1h_1\) works since the pair at \(h_1\) is split. Take \(t=-D\). The mixed path \(x,q,e_1\) has center contact \(-D\). Its off-list is constant \(-D\) when \(P=-D\) and has odd weight with majority \(D\) otherwise.

**Both attachments reach the defect.** Name them \(h_1=u,\ h_2=v\) and denote their exterior spins by \(I,J\). If \(z_1\) meets \(p\) and \(z_2\) meets \(q\), impose \(I=J\) and reverse both pieces with \(P=-Q\) as above. The path \(z_1,u,v,z_2\) has constant off-pairs at \(P,Q\), and successive edge spins \(-P,-I,-Q\). The terminal \(x\) is isolated mixed with arbitrary \(t\).

If both meet \(p\), impose \(I=-J\). We may choose \(t\) to be either one of \(I,J\) by exchanging the indices in the following construction. Take \(t=I\) and saturate \(p\) at \(I\). In the first piece use \(z_1=-I,\ e_1=I\), then switch \(z_1\) to mixed. Its internal neighbor \(g_1\) has off-pair \(I,I\). Reverse the second piece with \(G_2=I\). The mixed path \(g_1,z_1,u,v,z_2\) has successive edge spins \(-I,-I,I,-I\), giving alternating mixed sums. The path \(x,q,e_2\) has constant list at \(I\) and center contact \(I\). In both constructions choose \(t\) to complete the isolated mixed vertex \(y\).

This exhausts the layouts and attachments. Every mixed component of order four or five is unmarked. The only possible marked edges outside isolated marked vertices have at most one mark and order two. This proves the theorem.
