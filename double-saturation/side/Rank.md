# A cut criterion for simultaneous saturation

This note uses the partition, arms, variables \(U\), ordinary triples \(X\), defects and signed quartets of *Choosing the saturated endpoints after solving the bit equations* (TwoSides.md). In particular the \(a\) edges in \(A\) and the \(b\) edges in \(B\) form a matching of cubic vertices. The \(4a\) arms in \(B\) are distinct cubic vertices off the defects. The graph is simple, connected and triangle-free with degrees two and three. The ordinary graph \(L\) consists of the variables \(U\), the vertices \(X\) and all edges between them. Write \(p_A,p_B\) for the numbers of ports. All equations are over the two-element field.

We allow a closed cubic graph as well as a block with inputs. Saturate every variable with a bit. Use one nonconstant list at each ordinary triple and one signed nonconstant list \((i,j,1-k,1-l)\) at each quartet, where the two pairs are the contacts of its arms. The mandatory rows impose odd parity at every defect, on eight contacts for an \(A\)-defect and four for a \(B\)-defect. Count repeated contacts with multiplicity. We may optionally prescribe the parity at one port \(r\in B\), adding its two-contact row. Put \(\tau=1\) if we do this, and \(\tau=0\) otherwise, even if the exit lies in \(B\). Write
\[
 f=a+b+\tau,\qquad D=(b-a+p_A+2p_B)/3.
\]
The degree sums give \(|U|-|X|-2a-f=D-\tau\).

The local lemma in TwoSides.md gives a valid assignment with all mixed paths of order at most three. All ports in \(A\) are saturated and all ports in \(B\) isolated mixed, so every prescribed \(P,N\) input is accepted. If the exit is in \(B\), deleting it leaves both neighbors saturated. If the exit is in \(A\), its neighbors are mixed with the same incident bit. Both alternatives give the deletion criterion. With \(\tau=1\) both types at the exit can be attained separately, each with capacity four.

## A polynomial cut test

For \(Z\subset U\) write \(x(Z),h(Z)\) for the numbers of ordinary triples and signed quartets wholly supported in \(Z\), and \(R(Z)\) for the total number of contacts of **all** defects in \(Z\). Write \(w(Z)\) for the number of contacts of the optional row in \(Z\), zero when \(\tau=0\). Put
\[
 \psi(Z)=4|Z|-4x(Z)-2h(Z)-R(Z)-w(Z).
\]

**Theorem 1.** Suppose \(D-\tau\ge1\). It suffices for the above conclusions that every nonempty proper \(Z\subset U\) satisfy
\[
 \psi(Z)\ge 3.                                      \tag{1}
\]
This test needs no spacing of contacts. It can be checked by polynomially many directed minimum cuts.

**Proof.** For a family \(I\) of selected lists, form its incidence components on all variables including isolated ones. In a component \(C\) write \(p,x,h\) for the numbers of variables, selected triples and selected quartets and put \(k=p-x-h\). There are \(3k-h\) unused positions, including missing slots at degree-two variables. Thus \(k\ge1\), since \(k=0\) forces a closed cubic component of ordinary variables and triples, contrary to connectedness and \(D-\tau\ge1\).

Let \(V_I\subseteq\mathbb F_2^f\) consist of coefficient vectors whose mandatory row combination has even coordinate sum in each component, and put \(d_I=\dim V_I\). The rank test is
\[
 d_I\le\sum_C(k_C-1).                                \tag{2}
\]
Indeed the empty family gives independence of the mandatory rows. The unsigned pair differences within lists of \(I\) span the even-sum subspace on each component by connectivity. Modulo the mandatory rows their rank becomes \(\sum_C(p_C-1)-d_I\), at least \(|I|\) by (2). This gives one independent difference per list modulo the mandatory rows. To see this by induction, choose representatives of a proper nonempty tight subfamily first and quotient by its span. Otherwise quotient by any nonzero choice for the first list, since all remaining nonempty subfamilies had slack. The single-list and empty cases are immediate. Impose the affine values that make the chosen signed entries differ. Independence allows every required right side.

Suppose (2) fails. For \(c\) components and \(u\) omitted lists we have
\[
 f+D-\tau+u-c=\sum_C(k_C-1)<d_I\le f,
 \qquad c-1-u\ge D-\tau\ge1.                        \tag{3}
\]
Let \(V_0\) be the subspace of \(V_I\) with coefficient zero on the optional row, taking \(V_0=V_I\) if it is absent. Write \(d_0=\dim V_0\). Choose \(d_0\) defect coordinate projections forming a basis of the dual of \(V_0\) and mark their rows. Distribute four units per marked row, half a unit per \(A\)-defect contact and one per \(B\)-defect contact. The optional row receives no weight. Since \(d_I-d_0\le1\), we have \(d_0\ge\sum_C(k_C-1)\). If any component has weight strictly greater than \(4(k-1)\), choose such a component. Otherwise every component has weight exactly \(4(k-1)\), and \(d_I=d_0+1\). In this case the optional row is present and has nonzero coordinate on some member of \(V_I\). Choose a component meeting one of its contacts.

Write \(Z=U\cap C\), necessarily nonempty and proper. Let \(T\) count contacts there from omitted quartets, \(v\) all contacts from \(B\)-defects and \(w=w(Z)\). These counts include unmarked rows. Put \(z=3k-h-T-v-w\ge0\). The actual weight is at most
\[
 2h+T/2+v=4k-\delta-w-T/2,\qquad
 \delta=k-h+z.
\]
We claim \(\delta\le2\) in both cases.

* Under strict excess, \(\delta\ge3\) requires \(\delta=3,\ w=0,\ T\le1\). Every \(B\)-defect contact in \(Z\) is marked. If \(T=1\) its row must also be marked, since losing another half unit is impossible. Each selected quartet contributes even parity. Thus the defining parity condition on \(V_0\) shows \(T+v\) is even. Indeed no nonempty sum of distinct basis projections can vanish on \(V_0\), so every remaining row occurs evenly. But \(T+v=3k-h-z\equiv\delta\pmod2\), a contradiction.
* In the exact equality case \(w\ge1\). Thus \(\delta\ge3\) requires \(\delta=3,\ w=1,\ T=0\), with every \(B\)-defect contact marked. Again every defect has even contact count in \(Z\), by the parity condition on \(V_0\) and independence of the marked projections. In \(V_I\) the single optional contact then forces its coefficient to vanish everywhere, contrary to \(d_I=d_0+1\).

By including all contained lists in the computation,
\[
 \psi(Z)\le 4p-4x-2h-(4h+T+v)-w=\delta\le2.
\]
This contradicts (1).

To check (1), fix one variable required inside and another outside. Minimize the resulting expression as a minimum-weight closed set. Variables have weights \(4-R(\{u\})-w(\{u\})\). List nodes have weights \(-4\) and \(-2\) and imply inclusion of all their variables. Every available negative list node is taken at a minimum. For a directed cut put negative magnitudes from the source and positive weights to the sink, with larger-than-total capacities for implications and forced memberships. The source shore gives the required minimum up to an additive constant. Enumerating these cases covers all nontrivial subsets. \(\square\)

## Bounds using only the ordinary graph

Here and below cyclic edge-connectivity at least \(j\) means that every cut separating two cycles has size at least \(j\).

**Theorem 2.** Assume \(D-\tau\ge1\) and every variable has at least two neighbors in \(X\). Each of the following conditions suffices for the conclusions above.

1. The ordinary graph \(L\) has cyclic edge-connectivity at least \(a+2\).
2. In \(L\) there are mutually edge-disjoint paths from two contacts of each signed quartet to distinct \(B\)-defect contacts, and \(L\) has cyclic edge-connectivity at least three.
3. The original graph has cyclic edge-connectivity at least \(4a+7\).

In particular the first assertion with \(a=0\) only asks for cyclic edge-connectivity two, even with a prescribed exit parity. For a closed cubic graph the degree slack in this theorem means \(b-a\ge3\), and the conclusion gives the mixed path bound three.

**Proof.** Suppose (2) fails. Use the component chosen in the proof of Theorem 1. Each variable has at most one defect or optional contact. The graph of its \(p\) variables and \(x\) selected ordinary triples in \(L\) contains a cycle. Indeed, a forest would give \(p\ge2x+1\). The \(4h\) selected quartet contacts occupy distinct variables, so the weight is at most \(p-2h\). Combining this with weight at least \(4(k-1)\) and the forest inequality gives \(p\le2h+2\). Since \(p\ge4h\), we have \(h\le1\). With \(h=1\), \(p=4\) gives weight at most two while \(k\ge2\). With \(h=0\), connectedness leaves a lone variable. Its only possible contact forces the corresponding coordinate to vanish on \(V_I\), hence also on \(V_0\). This rules out both strict excess from a marked contact and the equality case with the optional contact.

Outside the component, the number of outside variables exceeds the number of triples other than its \(x\) selected triples by at least \(c-1-u\ge1\). Each outside variable still has at least two such neighbors. The outside ordinary graph therefore has at least as many edges as vertices and contains a cycle. The cut in \(L\) separating these two shores has size at most \(z\). Now
\[
 T+v-2h+4z+w=3\delta\le 6.                            \tag{4}
\]
Since \(h\le2a\) this yields \(z\le a+1\). Under the path condition, the \(2h\) paths starting at selected quartets either end in \(Z\) or cross this cut, so \(2h\le v+z\). Substitution in (4) gives \(z\le 2\).

In the full graph add the two arms and the endpoint of every selected quartet in this component. Both ordinary cycles survive and the cut size is at most
\[
 3k-h+\min(h,2a-h)\le 4a+6,
\]
since \(k\le h+2\). This proves all three assertions. \(\square\)

**Spare-contact check.** With \(k=2,h=w=0\), five marked \(B\)-contacts and one unmarked \(B\)-contact could indeed yield excess. They give \(v=6,z=0,\delta=2\), which violates (1) and separates the ordinary graph. If the sixth position is an ordinary unused position instead, \(v=5,z=1,\delta=3\), and the parity argument excludes this case. Counting all contacts, independently of which are marked, is necessary.

## An infinite family with ordinary cyclic edge-connectivity exactly three

For \(m\ge1\) take the prism \(C_{4m}\square K_2\) and replace one vertex by a triangle, attaching each of its former neighbors to a different triangle vertex. Call the result \(H\). The prism remains connected on deletion of at most two edges. If both are on one ring, use the other ring and the rungs. Otherwise both rings remain connected and a rung survives. The replacement preserves this property. If the triangle stays connected contract it, and if two triangle edges are deleted all three vertices still meet the connected remainder. The usual Hamiltonian cycle going down one ring and returning along the other extends through all three new vertices. Thus \(H\) has a Hamiltonian cycle of length \(8m+2\).

Take \(L\) to be the graph obtained by subdividing every edge of \(H\) once. The old vertices form \(X\), and the new vertices form \(U\). Subdivision preserves the lower bound three on cuts separating cycles. Indeed deleting two edges interrupts at most two original edges, so all old vertices remain connected. The expanded triangle gives a cyclic cut of size three.

Index the cycle variables consecutively from 0 to \(8m+1\). Pair the first \(8m\) successively into source and target, the source first. In each group of four pairs attach the four targets to a \(B\)-defect, two at each endpoint. Create one \(A\)-defect with four arms, one source on each arm. Give each arm one further contact at a distinct off-cycle variable. There are \(4m+1\) such variables, hence just one, \(t\), is left as a port. Attach the two remaining cycle variables to a new port \(r\in B\).

The block is connected and triangle-free. Each added tree has distinct leaves in the connected ordinary graph, so each added edge lies on a cycle. Its order is \(28m+6\), with \(a=b=m,\ p_A=p_B=1,\ D=1\). Each source has a two-edge path to its target through their common old vertex, and these paths are edge-disjoint. Theorem 2 applies with \(\tau=0\) for every \(m\), giving an isolated mixed \(r\) and a saturated \(t\).

There is also a choice of off-cycle contacts giving **both** types at \(r\) by explicit labels. Set even cycle variables to zero, odd ones to one, except set the first target of each group to zero. The final odd variable may have either bit. Among the \(4m+1\) off-cycle variables, at most \(2m+2\) meet a vertex incident with a changed target or the optional last odd variable. Choose \(m\) of the others, possible since \(2m-1\ge m\), and assign one of these to the first arm in each group. Put zero on those chosen variables, one on all other off-cycle variables. Each ordinary triple is nonconstant. Each \(B\)-defect sees \(0111\), each \(A\)-defect sees pairs \(00,01,01,01\). Thus all signed lists and odd parities hold. The parity at \(r\) is freely chosen.

Finally attach \(t,r\) to the two ends of a copy of Petersen minus an edge. The join rules of Petersen.md allow any saturated state against any isolated mixed state with capacity two in the three-vertex convention. This gives connected simple bridgeless triangle-free snarks of order \(28m+16\) with mixed paths of order at most three. Noncolorability follows from the two-edge cut of the Petersen piece, as in Petersen.md.

Rank.py checks the contact arithmetic for bounded parameters and builds and checks both bit assignments of this family on the actual expanded graphs. The numerical tests illustrate the statements. Their proofs above hold for unrestricted \(m\).

