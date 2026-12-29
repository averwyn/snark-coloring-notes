# An active subgraph for three shared parts

Use the hypotheses and notation for \(m=3\) in Shared.md. Thus \(a,b\) are the private parts meeting \(W,F\), respectively, and \(s_1,s_2,s_3\) the three shared parts. A symbol also denotes the actual spins, with \(s_i\) denoting the spin on \(W\). Write \(\lambda_i\) for the ratio of the \(F\) spin to the \(W\) spin on the \(i\)-th shared part and \(\delta=\lambda_1\lambda_2\lambda_3\).

In addition to ordinary assignments of a maximal tight part, allow any internal solution in which all three contact vertices stay saturated. Call these admissible choices. We still have a phase variable for each part, and every selected edge to the exterior is between a saturated and a mixed vertex. Consequently the phase argument of Shared.md applies unchanged, including the necessary implication in a failure of the terminal alternative
\[
                 ab=\delta \quad\Longrightarrow\quad
                 Y_1=Y_2=-a.                                      \tag{1}
\]
It applies to every assignment of the subgraph \(C\) of difference two there, with any admissible choices on its maximal parts. This use of (1) needs the two private phases and the \(Y\) positions, but no shared phase, in \(C\). By the six-slot split and maximality, the structural \(C\) of Shared.md has exactly this property.

**Sign rigidity.** Each \(\lambda_i\) is fixed over all admissible choices. Otherwise both values of \(\delta\) are possible independently of \(C\), so that (1) always gives \(Y_1=Y_2\), contradicting the one-row test inside \(C\). The two \(Y\) positions are in distinct parts.

We will use the following consequence of Wire.md. Suppose in a tight part with three boundary positions all three relative signs are fixed over admissible choices. Then **all three signs are equal**.

To prove this, add a vertex \(m\) in the triple class joined to all three positions. If a two-edge cut exists, take the side \(U\) away from \(m\). At most one boundary position faces \(m\) from \(U\). If there is one, the side \(U\) is a balanced piece of Wire.md, with that contact on the saturated side. Keep any ordinary assignment on the other side after discarding \(m\). By Theorem 1 of Wire.md the spin at the contact in \(U\) can now be chosen independently. This contradicts rigidity. If there is a cut but none separates \(m\) from any contact, pick any pair of contact positions and ask for the product opposite to its fixed value. The binary-row argument of PairAlternative.md in the section on small cuts, using those two positions at the binary row \(m\), gives an admissible assignment with that product. The forest condition is unchanged when the signs on the binary row are chosen to require inequality instead of equality. The third boundary edge does not belong to any two-edge cut as required in that argument.

If there is no two-edge cut, a singleton tight part already has the claim. The other closures are simple and 3-connected. Suppose a boundary vector \(w\) of mixed signs is forced up to complementation. The three-contact identity forbids the reverse assignment with inputs \(w\). Using \(m\) as a saturated variable and signing its three occurrences according to \(w\), with common inversion to leave exactly one negative edge, would thus give an unsatisfiable cubic signing. By the signed-incidence lemma in Wire.md this is a Pfaffian signing, impossible by Lemma 4.9 of Funk et al. The claim follows.

## Reducing the number of phases that need to agree

Use the two-root assignment in \(C\) from Shared.md, leaving \(b\) independent and every other phase a fixed signed copy of \(a\). At least one \(Y\) position is off \(b\) and therefore stays at \(-a\) for both choices of \(b\), by (1). For this family of assignments it suffices to impose
\[
                        s_1=s_2=s_3=-\delta b.                      \tag{2}
\]
This suffices also for admissible internal choices, since the path \(p,x,q\) can take \(t=a\) and the defect has odd weight.

In the exterior phase system, represent \(C\) by the two roots \(a,b\), keeping the signs on every occurrence. Every remaining ordinary triple uses three distinct phases, since no exterior triple can use two positions of \(C\). Every nonempty incidence subgraph has positive difference, and one of difference one is a singleton. Indeed a nontrivial tight subgraph avoiding the two roots would already be an original tight subgraph. If it contains a root, each root has at most one exterior incidence in the case where \(b\) has an exterior incidence. If not, \(b\) is isolated and we use the single contracted root for \(C\) together with this isolated variable. In either case the subgraph involving one root expands by adding one to the difference if the whole of \(C\) is restored. Maximality of \(C\) excludes a nonsingleton tight part. A tight part containing both roots would require four spare slots when both have one incidence. These claims also follow directly by expanding the root system into the one-root contraction of Shared.md.

For each subset of the phase variables
\(\{s_1,s_2,s_3,b\}\), call its members prescribed if the relative signs given by (2) are required. Their relative signs can all be assigned if every incidence subgraph contains at most its difference in prescribed variables. This is the independent-representative count for the full space of even rows on the prescribed set, as in Shared.md. Conversely a failure of the count requires a subgraph of difference smaller than the number of prescribed variables it contains.

Take a maximal subgraph \(E\) of the following obstructing type.

* A subgraph of difference two containing three prescribed phases.
* If no such subgraph exists, a subgraph of difference three containing all four.

Either type may be disconnected at first. Since each prescribed phase has at least two spare positions, a subgraph of the first type uses all its slots, has no unused edge to another ordinary triple, and its three prescribed phases each have one triple incidence in it. There is at most one such subgraph. Two would share at least two of the four phases and have union of difference at most two, impossible for four prescribed phases. When it exists, the other prescribed phase is in an independent component and imposes no restriction on the three signs. In the second type each prescribed phase has exactly one incidence within the subgraph, since an isolated one could be dropped leaving the first type. Its eight unused positions leave just one further slot. Neither type contains the other root \(a\). For the second type this uses the fact that \(b\) has one exterior incidence and hence \(a\) has at most one.

In the second type every component has at least as many units of difference as prescribed phases, unless it already contains all four. Thus \(E\) is connected. It has at most one edge to another ordinary triple, so any assignment in \(E\) extends to the remaining phase system. To see this, represent the incoming bit there by a fresh degree-one variable if needed, use the forest rule, and complement to fit it. Degree count prevents a closed cubic component. In the first type connectedness follows the same way since there are no nonsingleton tight components. The other prescribed phase can be fitted by complementation outside. These arguments apply to any solution within \(E\) that keeps the vertices at its exterior positions saturated.

Call the prescribed phases in \(E\) active. Arbitrary relative signs can be imposed on any proper subset of the active phases, by minimality of the obstruction in this count. If an active shared part could change the sign at its third position while retaining its other two spins, prescribe the remaining active phases as required in (2), and use that freedom to give this part the required spin without changing its unique incident triple in \(E\). This is impossible in a failure. Thus by sign rigidity and the consequence of Wire.md above, all three contacts in every active shared part always have equal signs.

## The obstruction on three phases

Expand the phases to their physical tight parts, then delete the three active parts from the difference-two obstruction. The remainder has all its free positions on the old triple side, with exactly three such positions, and the old variable side has all degrees three. It is connected, since each component must have positive difference in the reverse direction. It is thus a reverse tight piece. A component without a boundary position would be a closed component, which is impossible.

If this piece has more than one vertex, Corollary 2 of PairAlternative.md provides any prescribed incoming spins on the three positions, with mixed endpoints and mixed paths of order at most three. This supplies the assignment of \(E\) just needed for (2). Consequently the only remaining obstruction of the first type is **a single ordinary cubic vertex incident to the three active parts**. The required spins at this vertex would be constant, or (2) would still work.

## The private phase in an active obstruction

When \(b\) is active it has only one contact in \(C\) besides the private position at \(F\), since one goes into \(E\). This contact may be at \(Y\) or at a triple of \(C\). In the former case (1) fixes its spin relative to the private position, since \(ab=\delta\) can be attained for all internal choices by a single pair row. In the latter case choose a split \(Y\) assignment of \(C\). Changing the spin on \(F\) while preserving the one triple incidence of \(b\) in \(C\) is impossible, since one of the two choices would give \(ab=\delta\) and violate (1). Thus the two spins have a fixed ratio in this case also. If the third sign could change independently, we could adjust the phase \(b\) in (2) by the same argument as for a shared part. It follows that all signs on the active part \(b\) are equal.

In particular a three-phase obstruction containing \(b\) requires \(\delta=-1\), and the one inactive shared part has negative ratio. If all four phases are active then \(\delta=+1\), \(b\) cannot carry a position at \(Y\) by (1), and its additional unique contact in \(C\) belongs to an ordinary triple there.

## Every active part is a single vertex

A nonsingleton active part would have a simple 3-connected closure by the rigidity proof above. Its three contacts are at distinct vertices. Its cubic closure is det-extremal since the three-contact identity forbids equal reverse inputs. Indeed adding the new variable \(m\) with all-positive entries gives an unsatisfiable cubic incidence system, so all matching signs agree.

Impose (2) on all the other active phases, with the chosen signs on the inactive phases as well. For the three-phase obstruction the inactive phase can be set independently as explained above. Let \(V\) be the spin now required at the selected part. Its sole remaining triple in \(E\), say \(h\), must have both other spins equal to \(V\). Otherwise setting the part to \(V\) in an ordinary assignment would already give (2). This third incidence is the one to \(E\), with the other two prescribed positions kept saturated.

Write \(z\) for the contact vertex facing \(h\). In the closure choose either neighbor \(t\ne m\) of \(z\). Use the local change of Wire.md with common spin \(-V\) on the neighbors of \(t\) before the change. The other two neighbors of \(m\) necessarily have spin \(V\) by property 3 there. After the change they are still saturated, \(z\) is mixed, and \(m\) is the endpoint of a mixed path of order three through \(z\). Replace this endpoint \(m\) by \(h\), using its two given spins \(V,V\). The path and all other constraints remain valid. In particular both prescribed positions outside \(E\) still transmit \(V\). This solves (2), a contradiction. Hence every active part is a singleton.

## The obstruction on three phases containing the private phase

Write \(1,2\) for the two active shared vertices, \(b\) for the private vertex on \(F\), and \(h\) for their common neighbor in \(E\). Write \(R\) for the inactive shared part, with contact vertices \(w,f\) toward \(W,F\) respectively and last vertex \(z\). The product on its designated positions is always negative in every admissible assignment. By Theorem 3 of PairAlternative.md the three vertices are distinct, and we can reverse \(R\) with split off-pairs at both \(w,f\). Discard the temporary input at \(z\).

The two remaining positions of \(C,R\), one each, are marks or connect to a nonempty even bipartite tail by the final count in Shared.md. In \(C\) the position stays saturated. A mark at the isolated mixed vertex \(z\) causes no difficulty. With a tail, the position facing \(C\) is required to be mixed with prescribed input. The even-tail bound for \(Y\) in BipartiteTails.md allows the isolated mixed \(z\) with four units at its crossing. Both spins of minority type are accepted and, if the other two spins at \(z\) are split, we can choose an accepted majority spin.

Take \(a=+1\) in \(C\), with split \(Y\), possible by the single-row test and complementation. Thus \(b=+1\) by (1), since \(\delta=-1\). Write \(g\) for the neighbor of \(b\) besides \(h\) and its neighbor on the defect. If \(g\ne y\), its two contacts off \(b\) are both negative. Otherwise \(b\) could flip alone in \(C\) while \(Y\) stays split. In this case \(y\) stays isolated mixed with exposed spin \(t=-1\). If \(g=y\), the other contact of \(y\) is negative since \(b=+1\), so \(t=-1\) again gives the negative pair off \(b\).

Relabel so \(a\) faces \(p\) and \(b\) faces \(u\). The reduced graph has off-list \((+)\) at \(p\), \((-)\) at \(x\), \((-,-)\) at \(g\), and split pairs at \(w,f\). Use the edge order
\[
                    xp,\ xq,\ uv,\ bu,\ bh,\ 1h,\ 2h,\ bg
\]
followed by the six edges in the middle column of the table. The named boundary vertices \(p,x,g,w,f\) are mixed throughout. Exhaustion of the five layouts uses only exchange of the labels \(1,2\).

| Neighbors of \(w,f\) | Remaining edges in order | Spins on the fourteen edges |
|---|---|---|
| \(p,u\) | \(q1,q2,v1,v2,pw,uf\) | +---++++-----+ |
| \(p,v\) | \(q1,q2,u1,v2,pw,vf\) | +---++++--+--- |
| \(q,u\) | \(p1,q2,v1,v2,qw,uf\) | +---++++-----+ |
| \(q,v\) | \(p1,q2,u1,v2,qw,vf\) | -+-+++-++++-+- |
| \(q,v\) | \(p1,q2,u2,v1,qw,vf\) | -+++-+-++++++- |

The edge sums in each row give opposite majorities along all mixed edges and no adjacent saturated vertices. The longest mixed path has order four. Every vertex on such a path is unmarked. Thus the obstruction on three phases containing \(b\) cannot occur in a failure.

## The obstruction on the three shared phases alone

Here \(s_1,s_2,s_3\) are actual single vertices, and the ordinary vertex \(g\) meets all three. These four vertices with \(x,p,q,u,v\) have just the two attachments to \(a,b\), at \(p,u\) after relabelling. Take an ordinary assignment of the remaining system splitting \(Y\), possible by the single-row test. In the following table use bits, with complementation to give the private \(W\) input at \(p\) bit zero. Take exposed bit one at \(x,y\). Call the common vertices \(0,1,2\), where \(0\) meets \(p\). Swapping \(1,2\) leaves just two choices for the vertex \(i\) at \(u\). Give the edges the following ordered bits, using order
\[
             px,xq,uv,p0,q1,q2,g0,g1,g2
\]
followed by the three defect contacts in order of their common vertex \(0,1,2\).
\[
\begin{array}{ccc}
i &\text{private input at }u &\text{edge bits}\\ \hline
0&0&010111000100\\
0&1&010111111000\\
1&0&011100100100\\
1&1&010111111000
\end{array}
\]
In each row \(p,u,x\) are mixed. The sums differ along all edges and the mixed vertices induce paths of order at most five. The program Literal.py reconstructs the witnesses and checks the full word relation, including the two saturated attachments. This proves the remaining three-phase case.

## The obstruction on four phases

Write \(h\) for the triple at \(b\) in \(E\), and \(g\) for its neighbor in \(C\). By the preceding reductions \(b,s_1,s_2,s_3\) are actual single vertices, and \(g\ne y\). No phase at a shared position reverses its sign between \(W\) and \(F\), so \(\delta=+1\). Take \(a\) to face \(p\), and \(b\) to face \(u\).

We use two choices in \(E\).

* For either prescribed \(b\), we can take \(s_1=b\) and \(s_2=-s_3\). The two pair equations pass the incidence test, since no subgraph of difference two contains all four phases. Complementation gives the prescribed spin at \(b\). Then if \(a=b\), the path \(p,x,q\) accepts \(t=-a\), and the defect is odd. This choice needs \(a,b\) saturated and \(y\) mixed with free spin \(-a\). In particular any split \(Y\) suffices.
* We may instead impose \(s_1=s_2=s_3=S\) for either \(S\), by the proper-subset observation. In this assignment the other two contacts at \(h\) must both be \(-S\). Otherwise we could change \(b\) alone in \(E\) to \(-S\) and fulfill (2). This statement concerns the assignment in \(E\) before fitting \(C\).

Throughout, the remaining slots at \(w\) in \(C\) and at \(w'\) in \(E\) are marks or the two attachments of an even bipartite tail, by the same count as above. They can both be kept saturated at arbitrary spins, since an even tail accepts either pair of inputs at mixed ends by the ordinary signed incidence lemma. We will also allow \(w\) isolated mixed, with \(w'\) saturated, by the same even-tail profile used in the preceding section. The vertex \(w\) is not \(b\), since \(b\) already has all three positions occupied.

### A balanced subgraph at the private contact

Set \(D=(C-\{b\})\cup\{y\}\), on the expanded physical vertices. In \(D\) the two color classes have equal size. The free positions are at \(a,w\) in \(A\) and \(g,y\) in \(B\). The positions can coincide in \(A\), but \(g\ne y\).

If \(a=w\), delete \(a\) from \(D\). The remaining piece is tight on the \(B\) side, with free positions at \(g,y\) and the internal neighbor of \(a\). Indeed all remaining \(A\) triples are complete and the difference on the \(B\) side is one. Every component must have positive difference as a closed cubic component is impossible. The piece is not a singleton since it contains \(g,y\). Use Corollary 2 of PairAlternative.md there, prescribing incoming spins \(+1,-1,+1\) at these three positions in the indicated order. Restore \(a,b\) saturated at \(+1\) and use the first choice in \(E\). The two restored vertices meet mixed contact vertices. Thus \(y\) is mixed and has free spin \(-1\) as required.

Now let \(a\ne w\). In the ordinary system on \(D\) saturate \(B\), using the triples on \(A\) except at \(a,w\). We claim that the two neighbors of \(a\) can be given equal spins. Otherwise a tight subgraph \(R\) of this system contains both. They use two positions on \(R\). The last position is not the free position at \(g\), since then \(R\cup\{a,b\}\) is a tight incidence subgraph in the original orientation containing the two distinct parts at \(a,b\). Nor is it at \(y\), since then \((R\cup\{a\})-\{y\}\) is an original tight subgraph containing both positions of \(Y\). In these statements \(R\) cannot contain both \(g\) and \(y\) because that would require four slots.

The third position of \(R\) therefore goes to an \(A\)-vertex \(k\) outside \(R\cup\{a\}\). Write \(z\) for the vertex of \(R\) at this edge. The piece \(R\cup\{a\}\) is balanced, with just the two positions at \(a,z\) free. Return temporarily to an ordinary assignment of \(C\) with split \(Y\). Apply Theorem 1 of Wire.md on \(R\cup\{a\}\), prescribing the saturated spin at \(a\) to equal the spin at \(b\), and the input at the mixed \(z\) to equal the unchanged spin at \(k\). Neither \(g\) nor \(y\) occurs in the replaced piece. The only edges leaving the piece are toward \(p\) and \(k\). The first choice in \(E\) now completes the construction. This proves the claim.

### Saturating the terminals

Use the second choice in \(E\), and discard the old input from \(b\) to \(h\). Use the orientation of \(D\) with \(B\) saturated and equal spins at the two neighbors of \(a\), complementing to make \(g\) saturated at \(S\). In particular \(y\) is saturated. Saturate \(x\) at \(-S\). The mixed edge \(ap\) has a constant pair at \(a\) and a split pair at \(p\). The other branch \(q\) is isolated mixed with contacts \(-S,S,S\). Make \(b\) mixed. The path \(h,b,u,v\) has off-lists
\[
                (-S,-S),\quad (S),\quad (S),\quad (S,S).
\]
Use successive edge spins \(S,-S,-S\). This gives alternating mixed majorities. The vertex \(w\) remains isolated mixed inside \(D\) and joins to its mark or to the tail as stated earlier. This settles the four-phase obstruction.
