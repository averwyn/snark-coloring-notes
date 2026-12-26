# Removing length-three restrictions on paths and branching trees

Use the notation and routes of PathRanks.md. In particular \(H=D[F]\) is bipartite with parts \(A,B\), and all isolated vertices of \(H\) are placed in \(A\). In each component \(K_{1,2}\) or \(K_{1,3}\) of \(H\) put its center in \(A\). As in PathRanks.md, take as weak every terminal of one edge with split masks \(P,Q\) in either order. In a component \(K_2\) of \(H\), also count as weak the one-edge terminals at its \(B\) vertex with masks \(Q,Q\). The latter precaution can be confined to components whose \(A\) vertex is switched in the construction below.

**Theorem.** Exclude the three types of routes from PathRanks.md with the above convention for weak terminals. Each of the following is sufficient for the five-vertex bound, without any condition on the length-three link graph \(J\).

1. \(H\) is a forest.
2. Every connected component of \(H\) has at most one cycle. Whenever a component has a cycle and is larger than that cycle, choose the bipartition so some vertex on the cycle belongs to \(A_3\).
3. Every connected subgraph \(C\) of \(H\), except a whole component that is a cycle, satisfies
\[
                  |E(C)| < |V(C)| + |A_3\cap V(C)|.
\]
Here \(A_3\) uses the degrees in the original \(H\).
4. \(H\) has no cubic component and no edge joining \(A_2\) to \(B_3\).

The first two cases are instances of the third. For a unicyclic component larger than its cycle, one of its cycle vertices has degree three. Placing that vertex in \(A\) ensures the strict inequality for every subgraph containing the cycle. Check the route exclusions for the chosen bipartition. When all splits use \(P\times P\) and all links have length at least three, the route exclusions are automatic. Thus the result covers all forests and bipartite graphs with at most one cycle per component in this setting. There is no bound on the number of consecutive degree-three vertices.

For any collection of paths of even length at least four, even cycles and isolated vertices in \(H\), put all path leaves in \(A\). There are no \(B_1\) vertices, so all route exclusions hold for arbitrary link lengths and arbitrary terminal masks.

## Cutting the graph of length-three links

Form the multigraph \(J\) on \(A\) using length-three links within \(A\). It has no loops, by the exclusion of direct triangles. Choose a maximal independent set \(Z\) in the graph induced by its vertices of \(J\)-degree at least two. Its members lie in \(A_0\cup A_1\). In \(J-Z\) every vertex has degree at most two, because each unchosen vertex originally of degree at least two loses a neighbor. Any remaining vertex of degree two belongs to \(A_0\) and originally had degree three. From every odd cycle of \(J-Z\) choose one additional vertex. Denote this set by \(Z'\).

Change the vertices of \(Z\cup Z'\) from saturated to mixed. Every chosen vertex of \(Z'\) has two length-three links to vertices that remain saturated and its third to a vertex of \(Z\). It can offer state 9 toward the latter vertex, since \(T_3[\{9\}]\) is the full set and any mixed state at one incidence can be completed by two mixed states. Links of length three toward a saturated vertex allow every mixed state at the opposite end. Thus each vertex of \(Z\) has at least two positions allowing every mixed state independently. This uses independence of \(Z\) in \(J\).

For a vertex of \(Z\cap A_0\) with a third incidence not in \(J\), allow all mixed states there. If all three incidences belong to \(J\), just choose any mixed word. For a vertex \(z\in Z\cap A_1\), give its edge of \(H\) an independent bit \(x_z\). Its neighbor \(b\in B\) will remain mixed and must reserve positive capacity on this edge. Give \(z\) the mixed sum opposite to that of \(b\) and capacity four toward \(b\). Either mixed sum is possible with a prescribed bit on that edge. Its two other positions, of capacity zero, admit the needed bits by the preceding length-three argument.

Every vertex in \(A\setminus(Z\cup Z')\) remains saturated. The graph \(J'=J-(Z\cup Z')\) is bipartite and each component has at most two vertices of positive \(H\)-degree unless it is an isolated vertex, which has only one. Indeed interior vertices of paths and all vertices of surviving cycles have \(J'\)-degree two and therefore belong to \(A_0\). As before, the opposite-bit equations of \(J'\) use one signed variable per component.

## Changes at the mixed vertices

A vertex in \(B_3\) has at most two switched neighbors, since three would give a star centered in \(B\). Its incidence bits must still be nonconstant. Assign at least one unit of capacity to each switched neighbor, keep one zero at a saturated neighbor and distribute the four units accordingly. A vertex of \(B_2\) has at most one switched neighbor for the same reason. Require its outside incidence to have capacity at most three. If it has a switched neighbor, give the remaining capacity to that incidence of \(H\), and keep zero toward the saturated neighbor. Without a switched neighbor the two saturated neighbors accept an arbitrary valid distribution.

A vertex of \(B_1\) can have a switched neighbor only in a \(K_2\) component of \(H\). In this case restrict the transition \(L_x\) of PathRanks.md by requiring positive capacity at the \(H\) incidence. The other endpoint is then feasible by the choice of state at \(z\) above.

The further finite tests in SwitchLeaves.py verify that these changes introduce no other constraints. For clarity, the path computation now uses both versions of the transition at a \(B_1\) vertex, independently at each step. It limits the three \(B_2\) endpoint masks to capacity at most three. The additional endpoint for a switched \(A_0\) has mask \(Q\), containing every mixed state. With a restricted \(B_1\) transition both one-edge terminal types \(P,Q\) and \(Q,Q\) have the same weak behavior. With an unrestricted transition only \(P,Q\) is weak. The enlarged prefix computation has 37 states and checks 59,940 endpoint pairs. Twenty possible circuit steps close at 44 products, each with a diagonal entry. The terminal with no link is checked separately. These computations use the same descriptor and failure conditions as PathRanks.py.

Links of \(J\) incident with switched vertices were already handled and use no route through \(B_1\). The only outside incidence left at a switched \(A_0\), if present, behaves as an unrestricted mixed endpoint. Replacing a saturated endpoint by this endpoint introduces no excluded route. Therefore the remaining constraints are exactly the opposite-bit equations within \(J'\), the triples at \(B_3\) and the signed lists for all-two routes from \(B_2\) to \(B_2\) described in PathRanks.md. Extra caution in designating weak terminals merely strengthens the hypothesis.

## The rank argument

At this point the general rank test of PathRanks.md applies. We give two criteria that imply its strict inequality except for whole even cycles that can be handled directly.

**Forests and the subgraph inequality.** Choose any nonempty subfamily of \(t\) triples and \(r\) signed lists from all-two routes. Let \(G\) consist of the edges in \(H\) supplying these occurrences, with their endpoints. At each vertex of \(B\) used we include every incident edge of \(H\). No such vertex contributes to two lists. Each triple contributes three edges and one \(B\) vertex. A route with \(m\) internal \(B_1\) vertices contributes \(4+m\) edges and \(2+m\) vertices of \(B\). Hence
\[
             |E(G)|-|V(G)\cap B|=2(t+r).
\]
If \(H\) is a forest, this immediately gives \(|V(G)\cap A|\ge2(t+r)+1\). Each variable accounts for at most two of these vertices, so at least \(t+r+1\) variables occur. This is precisely the strict inequality of the rank test.

More generally every \(A_3\) vertex has its own variable, since it has no outside link. Thus for the number \(n\) of distinct variables in this subfamily,
\[
          2n \ \ge\ |V(G)\cap A|+|V(G)\cap A_3|.
\]
Apply condition 3 to each connected component of \(G\). A whole cycle component of \(H\) contributes equality in the subgraph bound. Summing gives \(2n\ge2(t+r)\), strictly unless every component of \(G\) is a whole cycle component of \(H\). Equality in the variable count also forces every contributing vertex of \(A\) to be paired with a second such vertex in one component of \(J'\). Thus the only possible tight subfamilies consist of four-entry lists from entire cycles, with their \(A_2\) vertices paired. We give the interchange that treats them below.

**A restriction on neighboring degrees.** To prove condition 4 instead, give each occurrence in a list of length \(m\) weight \(1/m\).

A variable at a switched \(A_1\) appears at most once. An isolated vertex of \(J'\) has at most three occurrences, and each nontrivial component of \(J'\) accounts for at most two vertices of positive \(H\)-degree, both in \(A_1\cup A_2\). If they are both in \(A_2\), there are at most four occurrences, all in lists of length at least four. Otherwise there are at most three occurrences. At total weight one there are only two possibilities.

* A single \(A_3\) supplies three occurrences in triples. In particular an \(A_2,A_1\) pair cannot reach weight one, since the \(A_2\) occurrences cannot be in triples.
* A pair of \(A_2\) vertices supplies four occurrences in four-entry lists.

In a tight subfamily all occurrences of each of its variables must be included, by the weight argument in PathRanks.md. Its triples would thus give a cubic component of \(H\), which is impossible. In its four-entry lists all \(B_2\) endpoints are paired by length-two links, and all their neighbors in \(H\) are \(A_2\) vertices from the second possibility. These vertices of \(H\) form whole even cycles. Each involved \(A_2\) has its outside link of length three to another involved \(A_2\) or to a saturated \(A_0\) on the connecting path in \(J'\).

Interchange the saturated and mixed roles on those cycles only. The former \(B_2\) vertices are now saturated and their length-two links admit all saturated pairs. The former \(A_2\) vertices are now mixed, with length-three links either between two such mixed vertices or to a saturated \(A_0\). Both cases admit arbitrary neighboring bits in \(H\) by the route calculation. The intervening \(A_0\) vertices keep consistent saturated bits from their original \(J'\) assignment, with no other constraint on that variable. This removes the tight components without changing the satisfiability of other lists. All remaining subfamilies satisfy the strict rank inequality, proving the assertion.

Run python -B SwitchLeaves.py in the same directory as PathRanks.py and the project check.py, or with check.py one directory above. The program also runs the earlier checks.
