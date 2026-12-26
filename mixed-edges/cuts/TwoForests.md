# A two-forest theorem for ordinary edges

For a cubic graph write \(P_2\) if it has an edge labeling in bits with distinct incident sums on adjacent vertices, in which the mixed vertices (seeing both bits) induce only isolated vertices and edges.

**Theorem.** Let \(G\) be a connected simple triangle-free cubic graph with a partition \(A,B\). Suppose \(A\) is independent and \(G[B]\) consists of a nonempty matching \(M\) and isolated vertices. Call each link between \(A\) and an endpoint of \(M\) a contact. Suppose the following hold.

* Each vertex in \(A\) has at most two contacts.
* Remove the endpoints of \(M\), and then delete all vertices of \(A\) having two contacts. The remaining graph \(L\) is connected and bridgeless on at least two vertices.
* Form the multigraph \(K\) on vertex set \(M\), with an edge for each vertex of \(A\) having two contacts, joining the two matching edges it touches. Its edge set can be partitioned into two forests.

Then \(G\) has \(P_2\), with saturated vertices exactly \(A\). There is no assumption on cyclic connectivity or the size of the matching. The two matching edges at a vertex of \(A\) with two contacts are distinct by the triangle exclusion. Parallel edges of \(K\) are allowed, counting two parallel edges as a cycle.

## Proof

Give all three edges at \(a\in A\) a common bit \(x_a\). For each edge of \(M\) impose odd parity on the four contacts of its endpoints. Give the edge itself bit one for contact weight one, and bit zero for contact weight three. Then its endpoints have sums one and two. For each ordinary vertex of \(B\), meaning one not on a matching edge, require that its three neighbors' bits be nonconstant. This suffices.

For a subset \(I\) of the ordinary vertices consider the induced subgraph on \(A\cup I\), retaining all isolated vertices of \(A\). In a component \(C\) let \(p_C=|C\cap A|\), \(s_C=|C\cap I|\), \(r_C=p_C-s_C\). Its boundary is \(3r_C>0\) by the degree sum and connectivity. For each such component form a row over the two-element field indexed by \(M\), counting its contacts to each matching edge modulo two. Write \(D\) for the common null space of these rows. It suffices to prove
\[
               \dim D\le \sum_C (r_C-1) .                       \tag{1}
\]
Indeed, \(I=\varnothing\) gives independence of the parity constraints. In general all pair differences on the triples of \(I\) span the even-sum spaces on the variables of their components, by spanning trees. Thus their rank in the quotient by the mandatory parity rows equals \(\sum_C(p_C-1)-\dim D\), at least \(|I|\) by (1). The independent representative theorem provides one pair difference per ordinary vertex independent modulo the parity rows. To recall its proof, if a proper nonempty subfamily attains equality in the rank condition, choose its representatives by induction and quotient by its span. The remaining inequalities follow by adjoining the tight subfamily. Otherwise choose any nonzero vector for the first family and quotient by it. All other nonempty subfamilies had at least one dimension to spare. The one-family case is immediate. Requiring the chosen pair differences to be one together with the parity equations is now consistent.

Call coordinates nonzero somewhere on \(D\) active, writing \(J\subseteq M\) for their set. For a component \(C\), let \(t_C\) count its contacts to active edges. If \(C\) is a singleton it is one variable. A single active contact is impossible, as the corresponding coordinate would vanish on \(D\). If it has two active contacts it gives the equality of two distinct active coordinates.

If \(C\) is not a singleton, it contains at least one ordinary vertex. Let \(f_C\) count its exits to ordinary vertices omitted from \(I\). If \(C\) does not contain all of \(L\), bridgeless connectivity gives \(f_C\ge2\). Indeed \(C\) meets \(L\) in an ordinary vertex, and all crossing edges of \(L\) go to omitted ordinary vertices. Hence \(r_C=1\) permits at most one contact, none active by the same parity argument. For \(r_C\ge2\) we have
\[
                   t_C\le3r_C-2\le4(r_C-1).
\]
If \(C\) contains all of \(L\), then \(I\) contains every ordinary vertex and \(C\) contains every variable, since every two-contact variable has an ordinary neighbor. Thus the boundary is \(3r_C=4|M|\), a positive multiple of twelve. In particular \(r_C\ge4\), so the same bound follows from \(3r_C\le4(r_C-1)\).

Let \(e\) be the number of singleton components with two active contacts. Their corresponding edges of \(K\) belong to two forests, so at least \(e/2\) of them belong to a single forest. The equality rows of those edges are linearly independent on \(J\), as one sees by removing leaves. Therefore
\[
   4\dim D\le 4|J|-2e
      =\sum_{C\ \mathrm{not\ a\ singleton}}t_C
      \le 4\sum_C (r_C-1).
\]
This proves (1) and the theorem.

## An extension allowing all three contacts

Allow up to three contacts. Define \(L\) by removing \(V(M)\) and all vertices of \(A\) with two or three contacts. Require that \(L\) be connected and bridgeless on at least two vertices. In place of the two-forest hypothesis use the following sufficient condition.

For each subset \(J\subseteq M\), take the indicator rows on \(J\) of the matching edges touched by each vertex of \(A\), discarding all rows of weight at most one. For each retained row of weight \(i\), take \(i\) copies. Require that these copies can be placed in four groups, each group linearly independent over the two-element field. The grouping may depend on \(J\). Two forests give this condition in the two-contact case by using each forest twice in separate groups and deleting rows of weight less than two. The condition can also be checked separately on disjoint groups of columns, provided every input row is supported in just one group.

To verify this extension, choose \(J\) to be the active coordinates. The rows of the singleton components with active contacts all have weight at least two. Their rank on \(J\) is at least one fourth the total number of active contacts at those singleton components, by taking the largest group of their copies. Every nonsingleton component which misses part of \(L\) obeys the previous bound \(t_C\le4(r_C-1)\). Thus (1) follows just as before unless one component \(C\) contains all of \(L\).

In that case \(C\) contains every ordinary vertex and every variable of at most two contacts. All other components are singletons with three contacts. Writing \(t_C\le3r_C\) we then obtain
\[
                     4\dim D\le t_C\le 3r_C.
\]
For the positive integer \(r_C\), we have \(\lfloor 3r_C/4\rfloor\le r_C-1\). Thus (1) follows also in this last case.
