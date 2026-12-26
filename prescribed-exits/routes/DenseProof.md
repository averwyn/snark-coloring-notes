# The minimum-degree-two case with arbitrary individual port masks

Use the 22 incidence states and the notation \(P=3995577\), \(N=4122429\), \(U=4194303\) of MixedN.md. This criterion allows a link with a single internal port of mask \(P\) without retaining that port, including when the link joins opposite sides of the bipartition. Every mask on a degree-two vertex is chosen independently.

## Statements

**Prescribed exit.** Let \(G\) be a finite connected simple triangle-free graph with degrees two and three. Distinguish a degree-two vertex \(r\). Give the free incidence at each other degree-two vertex mask \(P\) or \(N\). Retain the cubic vertices and \(r\), and optionally other degree-two vertices. Let \(H\) be the subgraph induced by the retained vertices. A link is a chain between retained vertices with at least one internal vertex, all internal vertices unretained and of degree two.

Assume that \(H\) has minimum degree at least two. Form \(H^+\) by adding an edge between the ends of every link of length three whose two internal masks are both \(P\). If \(H^+\) is bipartite, then the output at \(r\) offers every one of the 22 parent states. An added edge may be parallel to a previously present edge. In fact it suffices that there be a bipartition \(A,B\) of \(H\) with no such link having both ends in \(A\), separately for each of the choices \(r\in A\) and \(r\in B\).

**Unrooted version.** Start with a connected simple cubic core and a nonempty set of replacements whose exterior relations admit the chosen rectangles with factors \(P,N\). Suppose the remaining direct graph is triangle-free. Retain all vertices of direct degree three and optionally some of direct degree two. Define \(H\) and links as above in the direct graph. If \(H\) has minimum degree at least two and a bipartition \(A,B\) with no link of word \(PP\) having both ends in \(A\), then the five-vertex bound holds. The statement also holds when there are no retained vertices.

In both versions each link with just one internal vertex is unrestricted. Links of length at least four are unrestricted as well.

## Proof

Every retained vertex has at most one position outside \(H\). Saturate each vertex of \(A\) at its own bit, and make every vertex of \(B\) mixed. Let \(C_x=M[21x]\), the set of mixed states with bit \(x\), for \(x\in\{0,1\}\). A vertex of \(B\) with three neighbors in \(H\) needs their three bits to be nonconstant. A vertex of \(B\) with two neighbors in \(H\), of bits \(x,y\), offers
\[
                          E_{x+y}=O(C_x,C_y)
\]
at its remaining position. A retained degree-two vertex has its own free position there, and \(r\) has mask \(U\). Either saturated state and each of the three \(E_i\) masks meet each free mask. A chain ending in a leaf of direct degree one gives \(U\) at its other end since the leaf receives two masks from \(P,N\). Isolated vertices and paths without retained vertices work by the same single-vertex and terminal tests. Pure cycles with no retained vertex close at a saturated diagonal entry, since their lengths are at least four.

For each link use its exact relation from the recurrence in MixedN.md. There are five possible endpoint masks, the two saturated singletons and \(E_0,E_1,E_2\). The complete set of failures is as follows.

| Internal masks on link | Failing pairs of endpoint masks |
|---|---|
| A single \(P\) or a single \(N\) | \((E_0,E_2),(E_2,E_0)\) |
| Exactly \(PP\) | Two copies of the same saturated singleton |
| Every other nonempty word | None |

The program Dense.py checks this table by enumerating all 62 words of lengths one through five and all 25 endpoint pairs for each word. All length-five words yield the full relation, which stays full after appending either mask. It checks the free and terminal masks and the cycle closures separately.

The second failure is excluded by the choice of bipartition. A link in the first row between two vertices of \(B\) gives just the four-entry nonconstant list
\[
                          (x,y,1-u,1-v)
\]
where \(x,y\) and \(u,v\) are the neighboring bits at the two ends. All other constraints are the triples at degree-three vertices of \(B\). Every occurrence in these lists uses a distinct edge of \(H\) at a saturated variable. A variable therefore occurs at most three times. Every nonempty subfamily has at least as many variables as lists.

Equality would require all its lists to be triples and every variable to be used three times. The triples would then consume every incidence at both parts of an entire cubic component of \(H\). This is impossible in the rooted version by connectedness and the presence of \(r\). In the unrooted version it contradicts connectedness of the original core and the nonempty set of replacements. Hence the count is strict.

For completeness, within each connected component of the variable-list incidence graph of a subfamily, the coefficient rows of differences between positions of a common list span the even-sum space on the variables. A spanning tree on co-occurring variables proves this. Applying the strict count to each component gives rank at least the number of lists. Choose one independent row per list by the independent representatives argument of BipartiteN.md. Prescribe inequality of the signed entries for each chosen pair. Independence guarantees consistency, so all lists hold and all links can be completed independently.

For the prescribed exit, first use \(r\in A\) and then \(r\in B\). Simultaneous complementation preserves the input masks. The first assignment and its complement provide both saturated output states at \(r\), admitting all mixed parent states. The second pair of assignments provides mixed output states of either bit, admitting the two saturated parent states. This completes the proof.

## A family with many one-port links

Take a connected simple bipartite graph with degrees two and three and an odd number of degree-two vertices. Keep any one of the degree-two vertices as \(r\). Pair the others arbitrarily and add one new common neighbor to each pair. To keep triangle-freeness require the two members of each pair to be nonadjacent. Give its new degree-two vertex either port mask. The original graph is now precisely \(H\) with \(H^+=H\), and every pairing as specified works. If a pair lies in opposite parts of the original graph, the resulting graph is nonbipartite. If the original graph was bridgeless it stays bridgeless because each added two-edge path lies on a cycle.

For reproduction run python -B Dense.py alongside BipartiteN.py.
