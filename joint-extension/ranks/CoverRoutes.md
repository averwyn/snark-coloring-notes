# Repairing routes of type \(2\,3^*\,2\) in a branch forest

We use the setup of PathRanks.md and SwitchLeaves.md. Suppose all substitutions admit the split \(P\times P\), so every terminal gives the full set. Let \(H=D[F]\) be a forest. Choose its bipartition \(A,B\), putting isolated vertices and the centers of components \(K_{1,2}\) and \(K_{1,3}\) in \(A\). A subscript denotes degree in \(H\).

A **marked route** is a route between two incidences in \(A\) with length sequence \(2\,3^*\,2\). It contains at least one \(B_1\) vertex. These were the remaining excluded routes under the present split assumption. We give a sufficient condition that permits any number of them, including routes sharing endpoint vertices.

## A sufficient condition

Designate exactly one end incidence on each marked route. Let \(W\) be the set of vertices with designated incidences, and put \(W_i=W\cap A_i\). A vertex of \(W\) has degree at most two in \(H\). Call one of its outside incidences flexible if it belongs to a terminal or to a link of length three or at least five ending in \(A\setminus W\).

Require the following.

1. At every vertex of \(W_0\cup W_1\), at least two outside incidences are designated or flexible. No vertex of \(W_1\) has its \(H\)-neighbor among the internal vertices of the marked routes.
2. Each vertex \(w\in W_2\) has two neighbors in \(B_3\). These pairs are disjoint. The vertex and its two neighbors form a three-vertex path, called the block of \(w\).
3. Apply the procedure of SwitchLeaves.md to the length-three link graph induced by \(A\setminus W\). Thus \(Z\) is a maximal independent set among the vertices of link degree at least two, and \(Z'\) consists of one vertex from each remaining odd cycle. At each \(B_3\) vertex in a block, at most one of its two other neighbors belongs to \(W_1\cup(Z\cap A_1)\).
4. Count the remaining saturated variables as in SwitchLeaves.md. In detail, each component of the length-three link graph on \(A\setminus(W\cup Z\cup Z')\) uses one variable up to complements. Each member of \(W_1\cup(Z\cap A_1)\) has a separate variable for its bit on the edge in \(H\). A vertex of positive degree in \(H\) using a variable with no other such vertex is called unpaired. Of the four outer neighbors of each block at least two must be unpaired.

**Theorem.** If these choices can be made, the split instance has the five-vertex bound. When there are no length-three links, condition 4 is automatic. When \(W_2\) is empty, only condition 1 is needed.

## Local assignments

Make every member of \(W\cup Z\cup Z'\) mixed and leave the remaining vertices in \(A\) saturated. As in SwitchLeaves.md, the remaining length-three link graph is bipartite and each variable is used by at most two vertices of positive \(H\)-degree. Edges of \(H\) at a vertex in \(W_1\cup(Z\cap A_1)\) have their own prescribed bit. Each such vertex gets capacity four on its edge of \(H\), with the mixed sum opposite to that of its neighbor. Both mixed sums are possible for either bit on that edge.

Every flexible incidence at \(W\) accepts any mixed state. Indeed a link of the specified length to a saturated vertex admits all mixed states. If the other end was changed to mixed, it belongs to \(A_0\cap Z\), since it has two other length-three links to qualify for \(Z\). A member of \(Z'\) already uses all its incidences in the reduced link graph. The \(A_0\cap Z\) vertex can place state 9 on the flexible link, whose entire row is available, and use its two reserved positions as in SwitchLeaves.md. There cannot be two such flexible links at that vertex. A terminal accepts all states.

At a member of \(W_0\), reserve two designated or flexible positions. Allow an arbitrary mixed state on its remaining position. If both ends of a link require such a state, any available mixed pair suffices. If the remaining position is designated or flexible as well, it can be set in the same way as the reserved positions. At a member of \(W_1\), both outside positions are designated or flexible. The purpose of a designation is that the mixed state chosen there imposes no further condition on that vertex. We justify this in the route calculation below.

Consider a block with outer bits \(a,b\) at its first \(B_3\) vertex and \(c,d\) at its second. Write \(h=a+b+c+d\). It suffices to ensure \(h\ne2\). Put \(s=1\) for \(h\le1\) and \(s=2\) for \(h\ge3\). Give the two edges of the block bits
\[
                        s-a-b,\qquad s-c-d.
\]
Both \(B_3\) vertices now have sum \(s\). The bit at the designated incidence of \(w\) is \(h\) when \(s=1\) and \(h-3\) when \(s=2\). These are bits and give \(w\) sum \(3-s\). At \(w\) use capacities \(2,2,0\) with zero toward its designated link. At each \(B_3\) vertex use capacity three toward \(w\), one toward the other mixed neighbor if there is one, and zero at the remaining incidence. If both other neighbors are saturated, distribute one and zero between them in either order. This uses condition 3.

At other vertices of \(B\) use the same rules as in SwitchLeaves.md, counting the changed vertices of \(W_1\) along with changed leaves of \(Z\). A \(B_3\) outside the blocks has at most two changed neighbors. A \(B_2\) has at most one. These statements follow from the choices of star centers and the requirement that neighbors of \(W_2\) lie in blocks. The link endpoint offered by a changed \(A_0\) outside its reserved positions is the unrestricted mixed mask \(Q\). The only routes removed from the ordinary calculation are the marked routes and the links handled directly by the length-three and flexibility rules. No ordinary route acquires a forbidden type. Any newly unrestricted mixed endpoint is allowed by the finite tests in SwitchLeaves.py.

## Choosing the bits

Keep the ordinary nonconstant lists of PathRanks.md for the \(B_3\) vertices outside the blocks and the routes consisting entirely of twos between vertices of \(B_2\). In addition each block needs its four outer bits to have sum different from two.

For an ordinary list ask for one independent pair difference. For a block take two copies of the list of all pair differences on its four positions, and ask for one representative of each copy. Two independent rows must use two different pairs of positions. If the pairs share a position, prescribe equality on both pairs, giving three equal bits. If they are disjoint, prescribe equality on one pair and inequality on the other. Either prescription prevents sum two. The fixed complements of variables merely adjust the right sides of these linear equations.

Here is the rank count. Take any subfamily with \(c\) ordinary lists and \(p\) distinct blocks, counting both copies of every block represented. The choice of one or two copies does not affect the available span. Let \(N\) be the number of distinct vertices on the \(A\) side supplying the listed bits, excluding block centers. Include in a subgraph of \(H\) every edge supplying a bit, together with the two internal edges of each selected block. As in SwitchLeaves.md, the ordinary lists each contribute two to the number of edges minus the number of \(B\) vertices used. Each block contributes six edges, two \(B\) vertices and one internal \(A\) vertex. The forest inequality for a nonempty subfamily yields
\[
                         N\ \ge\ 2c+3p+1.
\]
When \(p>0\), select two unpaired outer neighbors of each block. Keep the path through the block between the selected neighbors. Suppressing its internal vertices, either one or three, for each block gives a forest with \(p\) edges. Indeed the paths have disjoint interiors and none of their internal vertices is a selected outer neighbor. Thus at least \(p+1\) of the \(N\) vertices are unpaired. All other variables account for at most two vertices each. The number of variables is therefore at least
\[
                \left\lceil(N+p+1)/2\right\rceil \ \ge\ c+2p+1.
\]
If \(p=0\), rounding \(N/2\) up already gives at least \(c+1\). Applying the count separately to the connected components of the variable-list incidence graph proves the independent representatives inequalities, as in PathRanks.md. Solve the resulting independent equations with the prescribed right sides.

## Expanding the marked routes

Complete the ordinary routes first. The sums of all \(B\) neighbors of \(W_1\) are now fixed by condition 1 or by the assignments in their blocks. This fixes the required opposite sums at \(W_1\). For \(W_1\) the two outside capacities are zero. At \(W_0\), if the third incidence already has a state, complete it by the two reserved mixed positions. There is a small ordering issue when that third incidence is the undesignated end of another marked route, possibly even the same route. In this case give the two reserved incidences opposite bits in advance. Either bit at the third incidence then gives a mixed word, with capacity four at the third position and zero on the other two. The sum at this vertex may depend on the third bit. This causes no dependency because the designated length-two links to mixed vertices use only the prescribed bit, and all flexible positions accept every mixed state. Thus all designated bits can be fixed before expanding any marked route.

Orient a marked route starting at its designation. Across the first link of length two, two mixed states are compatible exactly when their bits agree. Hence at the first \(B_1\) any mixed state with that specified bit is available, irrespective of capacity. This is exactly the offer from a saturated neighbor with the same bit. Together with the bit at its \(H\)-neighbor it turns this endpoint into a \(B_2\) endpoint for the remaining route. Should the \(H\)-neighbor be mixed, reserve positive capacity there just as in SwitchLeaves.md. The incidence toward the designated link may take capacity zero. The remaining route consists of zero or more threes followed by a two, ending at a saturated vertex or at a mixed endpoint from \(A_0\) offering both bits. In the latter case the last link sees a mixed partner at its other end, so offering both bits has exactly the same effect as the full mixed mask. The verified route table has no failing entry of either kind. Only one designation was made and an undesignated incidence of a two-link cannot be flexible. The marked routes can therefore be expanded independently. Any outstanding changed leaves of \(Z\) use their reserved positions to complete their mixed words as in SwitchLeaves.md. This proves the theorem.

## An example requiring a repair in either orientation

The standard-library script RoutesExample.py and its output routes-example.txt supply an example. It uses PathRanks.py and the project module check.py. Number the vertices of the tree \(H\) from 0 through 10. Its edges are

~~~text
0-1 0-2 1-3 1-4 2-5 2-6 4-7 4-8 6-9 6-10
~~~

Add length-two links on \(0,7\), \(7,3\), \(8,5\), \(5,9\) with respective middle vertices 11 through 14. Add one-edge terminals at vertices 3, 8 and 9 and two at vertex 10, ending at vertices 15 through 19 in that order. The seven split edges are

~~~text
11-13 12-14 15-18 16-18 16-19 17-19 15-17
~~~

With \(A=\{0,3,4,5,6\}\) the two links from 0 through 7 to 3 form a marked route. Reversing the bipartition gives a marked route from 8 through 5 to 9. These are the only two bipartitions of the connected tree, so the unmodified route exclusion cannot prove this example. In the displayed orientation designate the incidence at 0. Its two neighbors 1 and 2 are in \(B_3\), and its four other neighbors in the block calculation are 3, 4, 5 and 6. There are no length-three links, hence all are unpaired. The repair applies.

Use on each split edge the graph6 piece MSP@PGOC?Q?o?M?L? with terminals 0 and 1, the non-Tait example from the earlier mixed-edge note. The script checks all 256 ordered state pairs in \(P\times P\) from the piece itself. It exhausts proper three-edge-colorings of the piece and finds none. It then assembles and verifies an explicit labeling on the whole graph, including cubicity, triangle exclusion, connectivity after each edge deletion, adjacent sums and all mixed components. The resulting snark has 118 vertices and 177 edges. The witness uses maximum mixed path order four. The bit string is printed in lexicographic edge order with all core vertices numbered first, followed by consecutive blocks of fourteen vertices in the displayed split-edge order.
