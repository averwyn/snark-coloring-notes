# Prescribing the two ends of a balanced bipartite piece

A spin is \(+1\) or \(-1\). A saturated vertex has three equal incident spins. A mixed vertex has a nonconstant list. At the ends of a mixed edge the two majorities must be opposite. Saturated vertices must be independent. In this note all vertices are unmarked. The order of a path counts vertices. A boundary position at a vertex contributes one spin to its list.

**Theorem 1.** Let \(P\) be a connected simple bipartite graph with two vertices \(a\in A,b\in B\) of degree two and every other vertex of degree three. Give \(a,b\) one boundary position each. For any two prescribed boundary spins there is an assignment with \(a\) saturated and \(b\) mixed. Every mixed path has order at most three. In fact either all of \(A\) are saturated and all of \(B\) mixed, or there is a single \(B\)-vertex \(t\ne b\) that is saturated, its three neighbors are the only mixed vertices of \(A\), and they are centers of three disjoint mixed paths of order three.

The assertion concerns the mixed paths inside \(P\). In particular one can attach a saturated exterior vertex at \(b\) and a mixed exterior vertex at \(a\) without joining any of these paths.

## Two facts about signed incidences

We allow signs \(\sigma_{ij}\) on incidences, regarded as signed entries indexed by edges, so parallel edges remain separate. A row \(i\) is satisfied if the list \(\sigma_{ij}X_j\) of its neighboring variable spins is nonconstant. A degree-two row with one negative sign thus imposes equality.

The **forest rule** says that all rows can be satisfied if every nonempty set of \(s\) rows uses at least \(s+1\) distinct variables. This is the independent-representative criterion of the incidence argument. For completeness, allow for each row every edge joining two of its distinct neighbors. On any subfamily these allowed edges together have graphic rank equal to the number of variables used minus the number of components. Applying the count in each component gives rank at least the size of that subfamily. Rado's independent-transversal theorem therefore selects a forest with one edge for each row. On a selected edge choose the two signed spins opposite. A forest permits all these prescriptions.

For a square signed incidence graph and a perfect matching \(M\), put
\[
 s(M)=\operatorname{sgn}(\pi_M)\prod_{f\in M}\sigma_f ,
\]
where \(\pi_M\) is the bijection between the ordered parts given by \(M\). We call the signing Pfaffian if these quantities agree for all perfect matchings. All-positive Pfaffian graphs are det-extremal.

Fix a perfect matching. For every row \(i\) matched to \(j\), direct arcs from \(j\) to each other variable occurrence \(k\) of row \(i\), with gain \(-\sigma_{ij}\sigma_{ik}\). This includes loops arising from parallel incidences. If the directed graph is strongly connected and no assignment satisfies the rows, the signing is Pfaffian. Indeed a directed cycle with gain product \(+1\) allows a solution. Use the gains on the cycle to set its spins, then at every other vertex use one outgoing arc decreasing distance to that cycle. Hence each directed cycle has product \(-1\). Switching the matching on a cycle of length \(l\) changes \(s(M)\) by the ratio
\[
 (-1)^{l-1}\prod_{\text{cycle}}\sigma_{ij}\sigma_{ik}
 =-\prod_{\text{cycle}}(-\sigma_{ij}\sigma_{ik})=1 .
\]
An arbitrary second matching differs by disjoint such cycles.

For a connected cubic bipartite multigraph the directed graph is strongly connected. Each vertex has indegree and outdegree two and the underlying graph is connected. In this case the converse also holds. A satisfying assignment chooses at least one such outgoing arc per variable along which the indicated gains are respected. Following chosen arcs gives a directed cycle of product \(+1\), contradicting the Pfaffian property. These arguments work with the two parts interchanged as well.

## The structural input

We use the following two results as stated in M. Funk, B. Jackson, D. Labbate and J. Sheehan, [*Det-extremal cubic bipartite graphs*](https://webspace.maths.qmul.ac.uk/b.jackson/detext.pdf), J. Graph Theory 44 (2003), 50–64, [DOI](https://doi.org/10.1002/jgt.10131).

* By Lemma 4.9, a Pfaffian signing of a 3-connected cubic bipartite graph with both signs present uses at least three edges of **each** sign.
* By McCuaig's theorem, quoted as Theorem 2.2 there, the 3-connected det-extremal cubic bipartite graphs are exactly the graphs obtained from copies of the Heawood graph by iterated vertex sums.

Here a vertex sum deletes a vertex of one part in one graph and a vertex of the other part in the second graph, then pairs their three neighbors by three edges. For a simple cubic graph 3-edge-connectivity implies 3-connectivity. Indeed a separating pair of adjacent vertices leaves at most four edges to the components, and a nonadjacent separating pair must send three edges to each of two components. In the latter case adding to one component the separating vertex sending at least two edges to it gives a cut of size at most two. A separating single vertex likewise gives a bridge.

## A local change in a vertex sum

Let \(C\) be a 3-connected det-extremal cubic bipartite graph. At any specified \(t\in B\) and either spin \(D\), there is an assignment of spins to the vertices of \(A\) with the following properties.

1. All three neighbors of \(t\) have spin \(D\).
2. Every other \(B\)-triple is nonconstant.
3. At either other triple through any neighbor of \(t\), the remaining pair has spins \(-D,-D\).

For the Heawood graph use the incidence description by points and lines of the Fano plane. Give the points on the specified line spin \(D\), and the other four spin \(-D\). Each other line meets the specified one once. The same construction is available with points and lines interchanged.

The intermediate vertex sums remain 3-connected. A cut splitting both sides of a sum uses at least two internal edges on each side, since deleting one vertex of a 3-connected graph leaves it 2-connected. A cut splitting just one side lifts to the corresponding parent by contracting the other side. The joining cut itself has size three.

Proceed by induction on a vertex sum of \(C_1,C_2\), deleting \(b_1\in B_1\) and \(a_2\in A_2\).

If \(t\in B_2\), take the indicated assignment in \(C_2\). In \(C_1\) use it at \(b_1\) with common spin that of \(a_2\). All three redirected spins reproduce the old spin at \(a_2\). If \(a_2\) was adjacent to \(t\), its replacement neighbor at \(t\) has the required two pairs by property 3 at \(b_1\).

If \(t\in B_1\), start with the assignment in \(C_1\). The three incoming spins replacing \(a_2\) form the nonconstant triple at \(b_1\). Every such triple extends in \(C_2-a_2\) with \(A_2-a_2\) saturated. In fact, if it did not, sign the three edges of \(a_2\) according to the prescribed triple and complement all those signs if needed so that exactly one edge is negative. A satisfying assignment on this signed cubic graph would give an extension by choosing its common phase. Its absence would give a Pfaffian signing with just one negative edge by the directed-cycle argument, impossible by Lemma 4.9. If the deleted \(b_1\) was incident with a neighbor of \(t\), the incoming list has \(D\) just at that position. Its other two internal inputs in \(C_2-a_2\) are forced to be \(-D,-D\). Otherwise changing the distinguished input to \(-D\) gives an all-positive ordinary solution on \(C_2\), impossible by det-extremality. This proves the induction.

Now choose \(t\in B\) away from a specified \(a\in A\), so \(a\) is not a neighbor of \(t\). Such a \(t\) exists since the starting graph has seven vertices in each part. Make \(t\) saturated at \(-D\). At every neighbor of \(t\) give the two other incident edges spin \(D\), leaving all other spins unchanged. The neighbors of \(t\) now have majority \(D\), and each of their other neighbors has majority \(-D\). Those six vertices are distinct by property 3. This gives precisely the three paths claimed. In particular, for any specified edge \(ab\), removing it and retaining its spin at both ends gives the same-spin conclusion of Theorem 1.

## Proof for a general piece

Given boundary spins \(\alpha,\beta\) at \(a,b\), add \(ab\) with sign \(\alpha\beta\), writing \(C\) for this closure. Use the \(A\)-vertices as variables and the \(B\)-vertices as rows. If the ordinary signed system is satisfiable, complementation sets \(a=\alpha\) and the boundary input at \(b\) is \(\beta\). Suppose otherwise. The directed-cycle argument makes the signing Pfaffian.

If \(C\) is 3-edge-connected, it is simple. Indeed parallel edges give a cut of size at most two around their ends, and \(P\) cannot consist of just two vertices. Lemma 4.9 forces the new sign to be positive. The preceding construction applies to \(ab\), and complementation sets \(\alpha=\beta\) as desired.

Otherwise \(C\) has a two-edge cut. There are no bridges by the degree balance of a cubic bipartite graph. Choose a nonempty two-edge cut side \(U\) not containing \(a\), minimal by inclusion. Each shore is connected, and degree balance gives one cut end in each class on each shore. Denote the two ends inside \(U\) by \(a'\in A,b'\in B\). Complete \(U\) by the edge \(a'b'\). Its closure has no two-edge cut. A cut avoiding \(a'b'\) gives a smaller side avoiding both ends, and a cut using \(a'b'\) gives a smaller side by replacing that edge with the one leaving \(U\) from the chosen side. The closure has no bridges and is simple since its interior in \(C\) was simple and two vertices cannot form \(U\). Thus it is 3-connected.

All its internal edges before closure have positive sign, since \(a\notin U\). Its added edge can be signed to yield a Pfaffian signing. To see this, perfect matchings in either closure are divided according to whether the new edge is used. Both classes are nonempty by the perfect matching decomposition of a regular bipartite multigraph. Matchings of either class can be paired with a fixed matching of the same class in the other closure, using both cut edges exactly when the new edges are used. Within a class the sign ratios agree with those in \(C\), since changes are on internal alternating cycles. Thus each class has constant \(s(M)\), and a choice on \(a'b'\) aligns the two classes. Lemma 4.9 again makes this choice positive.

Consequently \(U\) can be used with **either** relation on its boundary spins. Equal spins follow by the local change. Opposite spins follow by putting a negative sign on \(a'b'\). This signed graph must have an ordinary solution, since otherwise it would contradict Lemma 4.9. The common phase is free in both constructions.

Finally work on \(C-U\), representing the incoming position from \(a'\) by an extra degree-one variable. Keep all signs still present. The ordinary rows satisfy the forest rule. Indeed equality in the degree count for a nonempty row set would force a closed cubic component disjoint from the new leaf, contrary to connectivity. Complement to set the spin at \(a\). The exterior now specifies both boundary spins for \(U\), with a factor \(\alpha\beta\) if the edge \(ab\) itself crosses the cut. Use the available construction on \(U\). Its cut ends are respectively saturated and mixed, so no mixed path is joined across the cut. If \(b\in U\) then \(b=b'\), so the specified \(b\) stays mixed in all cases. Removing \(ab\) and keeping the two endpoint spins proves the theorem.
