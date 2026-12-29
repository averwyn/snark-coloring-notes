# The two exterior pairs

Let \(T\) be the unique maximal tight part with two defect contacts. Let its third slot be an edge \(zh\) to an ordinary unmarked triple. Delete \(T\) and the triple \(h\) from the phase system. The region consists of \(T,u,v,h\) with the original edges. Its exterior has the following ten positions.

* The four \(W\) and two \(Y\) positions have their original meaning.
* The pair \(I\) consists of the two remaining contacts of the defect.
* The pair \(D\) consists of the other two contacts of \(h\).

Each of \(I,D,Y\) occupies two distinct parts, though positions in different lists can share a part. Indeed the original triple \(h\) met three different parts. All phase subgraphs below lie in the exterior unless specified. The difference \(k(C)\) of a subgraph counts its phases minus its ordinary triples. Disconnected subgraphs are allowed. The bounds on difference and the singleton property of tight components are inherited from the original phase system.

Use the following hypothesis on the region. For signs \(\alpha,\beta\), any four spins on the exterior **saturated** contacts can be accepted whenever
\[
             \prod I=\alpha\quad\hbox{or}\quad\prod D=\beta .
             \tag{E}
\]
One alternative suffices. For the first, \(\alpha\) is the negative of the product of the designated contacts of \(T\). Its phase completes \(h\). Condition (E) makes no assertion about unsaturated exterior contacts.

## Counting positions

The following exclusions apply throughout. In each count, expanding the maximal parts preserves difference and includes all their contact positions. Every set of difference \(k\) has \(3k\) spare positions.

1. A subgraph containing \(W,Y\) has difference at least three. Otherwise adding \(x,p,q,y\) closes a component missing \(u,v\). Similarly a subgraph containing \(I,D,Y\) has difference at least three, by adding the region and \(y\).
2. No subgraph of difference three captures nine of the ten positions. Indeed adding the region and \(x,p,q,y\) leaves exactly one edge to the missing position, a bridge. Capturing all ten already requires difference at least four.
3. We may exclude a subgraph of difference two carrying \(I,D\) and two positions of \(W\). It uses all six slots. Add the region. We obtain a larger region with just two edges out, necessarily one to each of \(p,q\), as otherwise adding the common neighbor leaves a bridge toward \(x\). Each component would need two outgoing edges, so the region is connected. It is unmarked and disjoint from the two contacts of \(Y\). The single-row test gives the desired product on \(I\), hence a solution with both boundary vertices saturated. The region theorem of the one-edge manuscript, including the equal-spin case, finishes the proof.

One further case is immediate. If a subgraph of difference two contains two positions of \(W\), all of \(Y\), and a pair \(L\) from \(I,D\), it has no unused slot. Suppose the two remaining positions of \(W\) occupy distinct parts. Solve the row on \(L\) inside. On the other side we can make the remaining pair of \(W\) constant at either sign, or split, by the single-row test and complementation. If the inside pair is split, a constant exterior pair of either sign allows either exposed spin at \(x\). If the inside pair is constant at \(s\), an exterior constant pair at \(s\) or a split pair gives the two exposed spins \(s,-s\). Choose one accepted at \(y\). The two systems are independent since no ordinary incidence leaves the first subgraph. We call this the six-position case.

## Four different parts at the branch

**Theorem.** Under (E), if the four \(W\) positions occupy distinct parts, the terminal alternative holds. There is no restriction on intersections between lists.

For \(L=I,D\) separately, ask for odd \(W\), a split \(Y\) and the specified product on \(L\). If a trial succeeds the assertion follows. Unless the conclusion already holds, a failed trial requires one of the following configurations.

* \(A_L\). A subgraph of difference two contains \(Y,L\).
* \(B_L\). A subgraph of difference three contains \(W,Y,L\).
* \(C_L\). Two subgraphs of difference two contain complementary pairs of \(W\), one together with \(Y\), the other together with \(L\).

To prove this, apply the row test in the exterior. Dependence of the three coefficient rows either identifies \(Y,L\), giving \(A_L\) by two singleton phases, or expresses \(W\) as the disjoint union of these two pairs, giving \(C_L\) by two pairs of singletons. Otherwise the rows are independent. Let \(d\) be the dimension of the combinations even on every component of a violating subfamily. Its total excess, the sum of the differences less one per component, is less than \(d\). A component of difference one is a singleton, so \(d=1\) is impossible.

For \(d=2\), there is just one nonsingleton component, of difference two. The nonzero columns on the other phases must all coincide, being orthogonal to two independent combinations. If only \(W\) remains outside, we have \(A_L\). In all other cases at most two used phases remain outside since either \(Y\) or \(L\) occurs there. A single one gives \(B_L\) by adjoining it. With two outside, both have the same membership in each list. If both carry \(Y,L\), we have \(A_L\). If both carry \(W\) and just one other list, we have \(C_L\). If both carry just one short list, the component has \(W\) and the other short list. For \(W,Y\) this was excluded. For \(W,L\), the six slots are exhausted. Make \(W\) odd inside. Impose the specified product on the **other** pair from \(I,D\) outside, then complement the outside to fit \(y\).

For \(d=3\) no used phase is a singleton component. A single nonsingleton component gives \(B_L\), since eight positions need at least three units of difference. With two such components each has difference two and each short list lies wholly in one of them. If the short lists are together we have \(A_L\). Otherwise the four \(W\) positions split evenly, giving \(C_L\), or the six-slot case \(W,Y\) or \(W,L\) just discussed occurs.

## Comparing the two trials

For unions below, subtract from the sum of the two differences the difference of their intersection. The latter is at least two if it contains two distinct phases, and at least three if it contains \(W,Y\).

* Two configurations of type A give difference at most two covering \(I,D,Y\). Types A and B, or B and B, give difference at most three covering all ten positions.
* For B and C, unite the B subgraph with the member of C carrying the other requested pair. The two common \(W\) phases give an intersection of difference at least two. Again ten positions would fit into nine slots.
* For A and C, unite the two subgraphs carrying \(Y\). This gives the six-position case.
* For C and C, first unite the two subgraphs carrying \(Y\). The union \(M\) has difference two and cannot contain all of \(W\). If the two designated pairs of \(W\) there coincide, the two complementary pairs coincide too. Uniting their subgraphs gives the region in exclusion 3. Otherwise the two pairs share just one phase. The two complementary pairs also share one phase, so their two subgraphs have union \(N\) of difference at most three. The two distinct \(W\) phases occurring in just one of the first pairs belong to both \(M,N\). Thus \(M\cup N\) has difference at most three and covers ten positions.

This exhausts the two trials.
