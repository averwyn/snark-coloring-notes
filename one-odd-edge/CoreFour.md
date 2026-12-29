## Four distinct tight parts at the defect suffice

Use the hypotheses and notation of *Two four-position rows in the central piece*. In particular \(a,b\in B\) are terminals and \(p,q,u,v\in A\) are distinct ordinary cubic vertices. The defective edge is \(uv\), and \(p,q\) are the neighbors of \(a\). The central piece \(K\) is connected and bridgeless.

**Theorem.** If the support of \(F\) has size four, then the terminal alternative holds for different tail parities, with no condition on the support of \(W\).

It remains by the two-row result to treat \(W\) with empty support and every repeated pair forced to have negative product. Thus two disjoint maximal tight pieces \(T_1,T_2\), each with variables in \(B\), contain two positions of \(W\) each. The contact vertices in each piece are distinct, and their spins are opposite in every original assignment.

Each piece has one remaining position \(z_i h_i\), with \(z_i\in T_i\cap B\) and \(h_i\in A\) outside \(T_1,T_2,p,q,a\). Indeed if either remaining position were free, the nonempty exterior containing \(u,v\) could attach by at most one edge. In particular \(b\) is in the exterior. Also \(h_1\ne h_2\), since adjoining a common neighbor would leave at most one edge toward the nonempty remainder containing \(b\). The third position may repeat one of the two designated contact vertices in its own piece. Each \(h_i\) may be an end of the defect. Keep the exterior \(B\) vertices saturated, including \(b\). We shall make \(a\) mixed.

### Exterior assignments

Use ordinary triples in the exterior except at \(u,v\), at marks, and at those \(h_i\) that will meet a mixed \(z_i\). For any contact from a retained saturated \(z_j\) to an ordinary triple \(h_j\), represent its bit by a degree-one variable. Its bit can be fixed at the end by complementation, as long as the other exterior requirements are parities. A tight subgraph involving this variable lifts to an original tight subgraph by replacing the variable by \(T_j\). No tight exterior subgraph contains two exterior positions of \(F\).

If \(h_i\notin\{u,v\}\) meets a mixed \(z_i\), either parity of the two remaining positions at \(h_i\) is available. A mark supplies it freely. Otherwise a failure of the one-row test puts the two positions in a tight exterior subgraph. It cannot involve a degree-one artificial variable because that would need a further two spare slots. Adding this subgraph and \(h_i\) to \(T_i\) strictly enlarges \(T_i\) at difference one, which contradicts maximality.

When neither \(h_i\) meets the defect, one such parity and odd weight on \(F\) can be imposed together. The two-row test cannot fail using just tight components, as the four \(F\) positions in distinct tight components cannot all be canceled by a two-position row. In a failure involving a component of difference two, both rows must be even on every component. Thus all six positions belong to that one component. It cannot contain any artificial variable. Adding \(u,v,h_i\) to it leaves only the edge \(h_i z_i\) to the rest of \(K\), a contradiction. This also works when the other triple \(h_j\) is omitted.

When \(h_i\) is ordinary and \(h_j\) is a defect endpoint with \(z_j\) saturated, impose the required parity at \(h_i\) first. The other three defect contacts are exterior positions. Complement the exterior to give odd weight on the four contacts of the defect. Finally, when both \(h_i\) are defect endpoints, the two remaining exterior contacts at \(u,v\) can take any prescribed spins. The one-row test for their relative sign passes because they belong to distinct maximal tight pieces. Complementation fixes their phase.

### Reversing one piece

For now exclude the case where both third positions repeat their respective contact at the same neighbor of \(a\). Choose a piece \(T_i\) to reverse, preferring an index with \(h_i\notin\{u,v\}\) whenever possible. Write \(T_j\) for the other piece. We describe the interior, leaving \(z_i\) mixed and \(z_j\) saturated. Any temporary third input at \(z_i\) will be discarded. The following constructions also occur in the one-mark even tail proof.

* If \(T_i\) meets \(p\) twice and \(T_j\) meets \(q\) twice, saturate \(p\). Reverse \(T_i\) with this common input on its first two positions, possible by the three-contact identity. Use the mixed edge \(aq\), setting odd weight by the free bit at \(a\). The same construction applies on exchanging \(p,q\).
* Suppose each piece meets both \(p,q\). If \(z_i\) repeats neither contact, reverse \(T_i\) to obtain constant off-pairs of the same spin \(D\) at its two designated contacts, using their forced negative product in the original orientation. Keep the other piece in its original orientation with contacts \(S,-S\) at \(p,q\). The path from the first reversed contact through \(p,a,q\) to the second uses successive spins \(-D,-S,S,-D\), with free spin \(D\) at \(a\). The mixed sums alternate.
* If \(z_i\) repeats the contact at \(p\), call the reversed contacts \(z_i,\alpha'\) and call the contacts of \(T_j\) at \(p,q\) respectively \(d,d'\). Here \(d\ne z_j\) by exclusion of the common-neighbor case. Take an original assignment on \(T_j\) with \(d=D,d'=-D\), and switch \(d\) to mixed. At least one of the off-pairs at its two internal neighbors is constant, or \(d\) could be flipped in isolation. Every constant pair is \(-D\). The mixed path centered at \(d\) works with \(p\) saturated at \(V=-D\) for two constant pairs and at \(V=D\) for one. In the reversed \(T_i\) use the following choices. For \(V=-D\), take both off-pairs at \(z_i,\alpha'\) constant at \(-V\) and use free bit \(-V\) on \(a\). For \(V=D\), impose incoming spins \(V,-V\) at \(z_i,\alpha'\), then discard the second input. The off-pair at \(\alpha'\) is constant \(V\) or nonconstant. Use free spin \(-V\) at \(a\) in the first case and \(V\) in the second. In both cases the list for \(a,q,\alpha'\) is odd with majority \(D\), fitting its center contact \(-D\).

If \(h_i\) is ordinary, complete the mixed edge \(z_i h_i\) and the mixed edge \(uv\) by the exterior observations. A marked \(h_i\) requires no parity equation. Otherwise both \(h_i,h_j\) are defect endpoints, say \(u,v\) respectively. The mixed path \(z_i,u,v\) has one fixed pair at \(z_i\) and a fixed spin from \(z_j\) at \(v\). If the pair is nonconstant, repeat the spin of \(z_j\) at \(v\) and put its opposite at the center contact of \(u\). If the pair is constant, make the pair at \(v\) nonconstant and use the opposite of the repeated bit at the center. Both assignments use the two independent exterior contacts.

### Both third positions repeat at the same neighbor

Suppose both \(z_1,z_2\) meet \(p\). They have one internal neighbor each, denoted \(g_1,g_2\). Its off-pair must be constant in every original assignment, since otherwise changing the spin of \(z_i\) would preserve all internal constraints and destroy the forced negative product. Its spin is adjustable by complementing the piece. Saturate \(p\) at spin \(V\).

If at least one \(h_i\) is outside the defect, keep both original orientations except for switching \(z_1,z_2\) to mixed. Complete \(aq\) as a mixed edge using the free position of \(a\) after both phases are chosen.

* If both \(h_i\) are outside the defect, omit their triples and impose odd weight on \(F\) along with a nonconstant off-pair at \(h_1\). At a marked \(h_i\) choose its input to make the pair nonconstant. There is at most one constant exterior pair. Choose \(V\) to equal its spin if present, otherwise freely. For each path \(g_i,z_i,h_i\), choose the off-pair at \(g_i\) constant at \(V\) when the exterior pair is constant, and at \(-V\) when it is nonconstant. This completes both paths and the mixed edge \(uv\).
* Suppose \(h_1\) lies outside the defect and \(h_2=u\). Make the off-pair at \(h_1\) nonconstant. Denote the remaining exterior spin at \(u\) by \(U\) and the pair at \(v\) by \(P,R\). For the path \(g_2,z_2,u,v\) choose the constant spin \(G\) at the off-pair of \(g_2\), the spin \(V\) at \(p\), and the successive edge spins by the table below. Choose the off-pair at \(g_1\) constant at \(-V\), completing the path \(g_1,z_1,h_1\).
\[
\begin{array}{c|cc|ccc}
(P,R)&G&V&g_2z_2&z_2u&uv\\ \hline
(U,U)&-U&U&U&-U&-U\\
P\ne R&U&-U&-U&U&-U\\
(-U,-U)&U&U&-U&-U&U
\end{array}
\]

Finally suppose \(h_1=u,\ h_2=v\). Prescribe exterior spins \(V,-V\) at \(u,v\) respectively. In the original \(T_1\) choose \(z_1=-V\), giving spin \(V\) at the contact to \(q\) and the off-pair \(V,V\) at \(g_1\). Change \(z_1\) alone to mixed. Reverse \(T_2\), obtaining constant off-pairs \(V,V\) at \(z_2\) and at its other contact \(\alpha'\) toward \(q\). At \(z_2\) the pair includes the internal spin and a temporary input at the third position. Discard both temporary boundary inputs at \(z_2\), retaining the internal spin \(V\). The spin \(V\) from \(p\) now gives the required constant pair off the path. The path
\[
                       g_1,z_1,u,v,z_2
\]
has successive edge spins \(-V,-V,V,-V\), and its majority spins alternate. The path \(a,q,\alpha'\) has constant list \(V\) by taking the free spin \(V\) at \(a\), and its center contact is also \(V\).

In each construction \(a\) is mixed, \(b\) remains saturated, and any mixed mark is isolated or an endpoint on a path of order at most three. This completes the proof.

## Four distinct tight parts at the other list

**Theorem.** The same conclusion holds if the support of \(W\) has size four, with no condition on the support of \(F\). Thus either support of size four suffices.

Only empty support of \(F\) remains. Its four contacts are paired in two maximal tight pieces \(T_1,T_2\). If the two products can be chosen different, choose such internal assignments and prescribe odd weight on \(W\) in the contracted phase system as in the two-row result. This one row succeeds because its four nonzero coordinates lie at distinct maximal parts. The negative product on \(F\) is unchanged. We may therefore assume the two pieces force a common sign for their designated products.

Each third position of \(T_i\) is an actual edge \(z_i h_i\) toward the exterior of \(T_1,T_2,u,v\). Otherwise that set would attach by at most one edge to the rest, which contains \(a\). The exterior also contains \(b\), and \(h_1\ne h_2\) by the same bridge argument. If each piece meets both \(u,v\), apply the crossed-pair construction of the one-edge theorem. Its exterior now has two free positions at \(a,b\), enough for the independence of the two attachment spins in that proof. It saturates the exterior \(A\) vertices, leaving \(a,b\) isolated mixed, as required by the mixed-terminal case for tails of different parities.

Suppose instead that \(T_1\) meets \(u\) twice and \(T_2\) meets \(v\) twice. Interchange the names of the pieces and defect endpoints to ensure \(h_1\notin\{p,q\}\) whenever possible. Saturate \(u\), reverse \(T_1\) with this common input at its first two positions, and discard the temporary third input at \(z_1\). Keep \(T_2\) in its original orientation, choosing its phase so that \(v\) is isolated mixed with its given contact from \(u\). Keep the exterior \(B\) vertices other than \(a\) saturated.

If \(h_1\notin\{p,q\}\), the exterior argument above gives odd weight on \(W\) and the needed parity on the two remaining positions at \(h_1\) when unmarked. Explicitly, with \(h_2\notin\{p,q\}\), represent its incoming position by a degree-one variable if its ordinary triple is present. The one-row test for the pair at \(h_1\) follows by maximality of \(T_1\). The four \(W\) contacts cannot cancel against that pair on tight components. Failure with a component of difference two would place all six positions there. Adding \(p,q,a,h_1\) leaves only the edge \(h_1z_1\) to the rest of \(K\), impossible. Complementation matches the artificial bit when present. If \(h_2\in\{p,q\}\), prescribe the parity at \(h_1\) alone and complement the exterior to set odd weight on \(W\), since exactly three of its positions are exterior. Thus \(z_1 h_1\) is a feasible mixed edge, and \(p,a,q\) uses the free bit of \(a\).

Finally let \(h_1=p,h_2=q\), after exchanging \(p,q\) if necessary. Write \(G,H\) for the pair off \(z_1p\) at \(z_1\), and \(S\) for the saturated spin at \(z_2\). The remaining positions at \(p,q\) have exterior spins \(P,R\), which may be prescribed independently by the one-row test since they occupy different maximal tight pieces. Use the mixed path \(z_1,p,a,q\). For \(G=H\) take \(P=-G,\ R=-S\), free spin \(G\) at \(a\), and successive edge spins \(-G,G,-G\). For \(G\ne H\) take \(P=R=S\), free spin \(-S\) at \(a\), and successive edge spins \(-S,S,-S\). In both cases its sums alternate. This gives \(a\) mixed and \(b\) saturated and completes the proof.
