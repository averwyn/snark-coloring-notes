# Two contacts in a tight piece

A tight piece \(Q=(A,B)\) is connected and simple, with all \(B\)-vertices cubic and all \(A\)-vertices cubic after attaching three boundary positions at \(d,e,z\in A\), counted with multiplicity. Thus \(|A|=|B|+1\). All internal vertices are unmarked. An ordinary assignment uses \(A\) saturated and \(B\) mixed. The reverse assignment interchanges the roles. At a reverse contact its off-pair consists of the two inputs other than the boundary position. The following arguments use Theorem 1 and the signed-incidence facts in [Wire.md](Wire.md).

**Corollary 2.** If \(Q\) has more than one vertex, every prescribed incoming boundary triple can be realized with all its contact vertices mixed and all mixed paths of order at most three.

Add \(m\in B\) joined to the three positions in \(A\). Use \(B\cup\{m\}\) as the variables and \(A\) as the rows. Give the edges of \(m\) the prescribed signs, with simultaneous inversion if needed so at most one sign is negative. An ordinary signed solution gives the desired assignment upon choosing the common phase and deleting \(m\). In its absence the signing is Pfaffian.

In the 3-edge-connected case the graph is simple, since it has more than two vertices. The single negative sign is impossible by Lemma 4.9 of Funk et al. Use the local change of Theorem 1 with the two sides interchanged, choosing the changed vertex of \(A\) away from \(m\). The vertices adjacent to \(m\) stay mixed. Complementation fits the requested common spin.

For a two-edge cut take the side avoiding \(m\). Its interior is simple, and the two cut ends have opposite classes. Theorem 1 supplies either prescribed spin at the saturated end in \(B\) and either incoming spin at the mixed end in \(A\). Work on the side of \(m\) as in the last paragraph of Theorem 1, with an artificial variable for the missing input. The forest rule applies, and the phase of \(m\) is adjustable. A contact of \(m\) in the removed side can only be its mixed cut end. This proves the corollary.

**Theorem 3.** At least one of the following alternatives holds.

* There is an assignment in \(Q\) with \(d,e,z\) saturated and \(d=e\) in spin, in which all mixed paths have order at most three.
* The three contacts occur at distinct vertices and there is an ordinary reverse assignment with the off-pairs at both \(d,e\) nonconstant.

In the first conclusion all boundary spins may be simultaneously complemented. In the second the input at \(z\) is initially free.

## Small cuts

If \(d=e\) as vertices the ordinary forest rule suffices. For any nonempty collection of ordinary triples, equality in the degree count would require a closed cubic component avoiding all boundary positions. If \(d=z\ne e\), the vertex \(d\) has just one internal neighbor \(g\). Removing \(d\) leaves a balanced connected piece with cut ends \(e,g\). Give \(d\) a saturated spin \(D\), and use Theorem 1 with \(e\) saturated at \(D\) and \(g\) mixed with input \(D\). This also permits either prescribed product of the spins at \(d,e\). The case \(e=z\ne d\) is symmetric. We henceforth suppose all three vertices distinct and proceed by induction on the number of vertices.

Form the cubic closure \(C\) by adjoining \(m\in B\) at \(d,e,z\). If a two-edge cut separates \(m\) from \(z\), the edge \(mz\) is one of the two edges. No two cut edges have a common endpoint here, since the two cut ends on each side have opposite classes. Thus both \(d,e\) stay with \(m\). Removing \(m\) from this side gives a smaller tight piece with positions \(d,e,z'\), where \(z'\in A\) is the other cut end on that side. Connectivity follows from the difference count. Each component contributes at least one to \(|A|-|B|\), since all its \(B\)-triples are complete and there is no closed cubic component of \(C\). The other side is a balanced piece with ends \(z,g\), with \(g\in B\) adjacent to \(z'\).

Both conclusions on the smaller piece lift. For the first, use Theorem 1 on the other side with incoming spin at \(g\) equal to the spin at \(z'\). For the second, use the other side in the ordinary reverse orientation, with \(g\) saturated and \(z\) mixed. Represent the incoming spin at \(z\) by an extra variable of degree one. The forest rule applies by degree count and connectivity. Complementing this side fits the saturated spin of \(g\) to the input used at \(z'\). Since in this alternative \(z'\) differs from \(d,e\), their split pairs persist.

Assume no cut of size two separates \(m,z\). If some other two-edge cut exists, take its side \(U\) avoiding both \(m,z\). It is a balanced piece with opposite-class cut ends \(a\in A,b\in B\). At most one of \(d,e\) can be in \(U\), and if present it must be \(a\). Use a degree-one variable to represent the spin of \(a\) in the system outside \(U\), removing the edge \(mz\) and treating \(m\) as a binary row with signs \(+,-\) so it requires equality.

This last system satisfies the forest rule. For \(s\) rows the degree count gives at least \(s\) variables, and equality is impossible without the binary row by connectivity to the leaf in the original system. With that row, equality leaves exactly one unused incidence at the \(s\) variables. The artificial variable cannot belong since it costs two. Nor can \(z\) belong, since its one missing incidence would then consume the last spare, giving a closed component of \(C\). Thus in \(C\) the chosen subgraph has exactly two edges leaving, one of them \(mz\), contrary to assumption. The resulting assignment prescribes both positions of \(U\). Theorem 1 gives the first conclusion, including when one contact is the saturated end \(a\).

## The two matching conditions

The remaining closure \(C\) is 3-edge-connected. Suppose that no ordinary assignment gives \(d,e\) equal spin. Then \(C-mz\), with the sign of \(me\) negative and all others positive, has no satisfying assignment in the forward orientation. There is a perfect matching since the omitted edge is avoided by a perfect matching of \(C\). Its directed graph from the signed-incidence construction is strongly connected. Indeed a nonempty proper sink of matched pairs uses all the incidences of its rows, so in \(C\) at most one edge can leave from the row side, namely \(mz\). Degree balance would give a cut of size at most two. This signing is therefore Pfaffian by the directed-cycle argument.

Now suppose that the second conclusion also fails. Consider the square reverse incidence system with rows \(A-\{z\}\) and variables \(B\), omitting \(m\) entirely. Its two rows \(d,e\) are binary, both all-positive. A solution would give the required split pairs, since an input at \(z\) can always be chosen last. A perfect matching exists by taking one of \(C\) containing \(mz\) and removing that edge.

Use the directed graph of this matching. Some sink strongly connected component must have an unsatisfiable subsystem. Otherwise choose solutions on all sinks and at each other variable use one arc toward the sinks in decreasing distance order. Let \(X\) consist of the matched pairs of such a sink. All its rows retain their neighbors in the system. The induced square system on \(X\) has all-positive Pfaffian signing by strong connectivity and unsatisfiability. Both \(d,e\) must be rows in \(X\), since if at most one were present, at most one edge could leave its row side in \(C\), contradicting 3-edge-connectivity. Thus \(X\) has exactly two edges from its \(A\)-side to \(m\), and exactly two more from its \(B\)-side to \(Q-X\).

The remainder \(Q-X\) has difference one, with all its \(B\)-triples complete. Take an ordinary assignment on this remainder, which exists by the forest rule. Let \(\eta_1,\eta_2\) be its spins entering \(X\) at the two remaining edges. The two positions may have the same exterior vertex.

## Closing the matching conditions

Contract \(Q-X\) in \(C\) to one vertex \(z^*\in A\), deleting the internal edges. The resulting cubic bipartite graph \(C^*\) is 3-edge-connected, since each of its cuts lifts to a cut of \(C\). It has at least six vertices and is therefore simple. Retain the negative sign on \(me\), and give the two edges from \(z^*\) into \(X\) signs \(\eta_1,\eta_2\).

The forward signed system on \(C^*-mz^*\) is unsatisfiable. A solution would extend over \(Q-X\) by multiplying its fixed assignment by the chosen spin at \(z^*\), giving equality at \(d,e\) in \(Q\). The same strong-connectivity argument as for \(C-mz\) applies unchanged. Consequently the perfect matchings of \(C^*\) avoiding \(mz^*\) all have equal values of \(s(M)\). The perfect matchings containing it also have equal values of \(s(M)\) within their class, since deleting that edge and its ends leaves exactly the all-positive square system on \(X\). Choose the sign of \(mz^*\) to align the two classes. This is a Pfaffian signing.

Switching all signs at a vertex preserves the Pfaffian property, as it multiplies every perfect matching sign by the same factor. First switch at \(z^*\) if necessary so at most one of its two edges to \(X\) is negative. Next switch at \(m\) if necessary so \(mz^*\) is positive. Exactly one of \(md,me\) is negative. There are now one or two negative edges in total, impossible by Lemma 4.9 of Funk et al. This proves Theorem 3.

## References

The statement and source of Lemma 4.9 are given in [Wire.md](Wire.md). The argument requires its conclusion for a signing with **two** negative edges in the last step. No claim is needed that every connected det-extremal graph is a vertex sum of Heawood graphs.
