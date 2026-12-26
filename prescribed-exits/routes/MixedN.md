# Rooted tests and mixed port masks

This extension uses the state convention and the route lemma of BipartiteN.md. Write \(P=3995577\), \(N=4122429\) and \(U=4194303\). For a port at a vertex of degree two, its mask constrains the state at its free incidence, before any direct edge to a parent is attached.

## The rooted theorem

Let \(G\) be a connected simple triangle-free graph with degrees two and three, with a distinguished degree-two vertex \(r\). Each other degree-two vertex has a free incidence with mask \(P\) or \(N\), chosen independently. Start with the cubic vertices and \(r\) as **retained vertices**. One may additionally retain any other degree-two vertices, called virtual vertices. Form \(H\) on all retained vertices using just the direct edges between them. Between retained vertices each remaining chain of length at least two is a link. Its internal vertices are degree-two vertices that were not retained. Read their masks in order to obtain the word of the link.

**Theorem.** Suppose \(H\) is bipartite, and no remaining link has word \(P\) or \(PP\). Then at \(r\) one can realize both saturated states and at least one mixed state of each bit. Consequently **all 22 parent states** are available at the prescribed exit. In particular all three requests \(0,3,7\) in Joint.tex are feasible under these hypotheses.

Several ways of meeting the hypotheses are useful.

* When all other masks are \(N\), it suffices that the subgraph induced by the cubic vertices and \(r\) be bipartite.
* With mixed masks one may retain all degree-two vertices carrying \(P\). In fact it suffices to retain the internal vertices of just the links of words \(P\) and \(PP\) between the initial retained vertices. The subgraph required to be bipartite consists of the direct edges between those initial vertices and the full paths on those selected links.
* In particular the second version applies to the all-\(P\) question on any graph for which the union of the chains of lengths one, two and three between initial retained vertices is bipartite. Longer chains can close odd cycles.

There is no bound on graph order. The graph need not be bridgeless. This is a sufficient structural test. It does not assert that the all-\(P\) question holds on all blocks.

## An unrooted version

In a connected simple cubic core replace a nonempty set of edges, with disjoint interiors, leaving a triangle-free direct graph \(D\). Suppose each replacement permits a rectangle whose two masks are chosen from \(P,N\). Use the cubic vertices of \(D\) as initial retained vertices, with no specified root. As above, one may retain additional degree-two vertices with their prescribed masks. If \(H\) is bipartite and no remaining link has word \(P\) or \(PP\), the expanded graph has \(\mathcal P_5\). Chains leading to leaves of \(D\) do not enter the restriction on link words.

## Link reduction

Read a link from left to right, taking \(M\) for the first edge and, on meeting an internal vertex with mask \(X\), replacing each current row \(V\) by \(M[O(V,X)]\). Reversing a link transposes its relation. The finite program MixedN.py uses the following five available relations.

* Type 2 is the relation for the word \(N\).
* Type 3 is the relation for \(NN\).
* Type 4 is the full relation.
* Types 5 and 6 are the relations for \(PN\) and \(NP\), respectively.

Here type numbers designate relations, not necessarily lengths. Every two-edge or three-edge link outside the exclusions is one of types 2, 3, 5, 6. Among four-edge links, the words \(PPP,PPN,NPP\) contain type 2 and the other five are full. Among five-edge links the words \(PPPP,PPPN,NPPP,NPPN\) contain type 3 and the other twelve are full. Every six-edge link is full, and appending either mask keeps it full. We may work with the specified contained relations since different links have disjoint interiors.

The two split positions at a leaf of \(D\) give the full arrival mask one edge away, for all four ordered choices from \(P,N\). Further steps preserve this. Paths with no retained vertices are therefore feasible, and isolated vertices work directly. A component which is a cycle of unretained vertices can be handled by retaining one of its vertices. Its returning link has length at least four and allows a saturated diagonal entry. The same returning-link argument handles a pure cycle in the rooted theorem with \(r\) retained.

## Route calculation and closure of equality cases

As before, begin with \(A\) saturated and \(B\) mixed on a bipartition of \(H\), putting isolated vertices in \(A\). A virtual vertex has its prescribed exterior mask on one position, regarded as a terminal. For the rooted calculation the free position at \(r\) has mask \(U\). The three conditions of BipartiteN.md apply with the phrase “length two” in those conditions interpreted as “type 2.” In particular a type 2 obtained by reducing a longer link can impose extra conditions that suffice for the original link.

To check this assertion MixedN.py uses the two saturated singletons, three \(B_2\) masks \(E(x,y)\), and six terminal masks \(L_x[X]\), for \(x=0,1\) and \(X=U,P,N\). The same descriptor as in BipartiteN.py gives 31 closed prefix states, checking \(31\cdot5\cdot11^2=18,755\) endpoint pairs. Ten circuit steps close at 84 products with a diagonal entry. The code also checks intersections for routes with no link. Thus the only constraints are the triples at \(B_3\), the triples on routes of two links of type 2 from \(A\) through a \(B_1\) to \(A\), and the longer signed lists between two \(B_2\) endpoints on routes entirely of type 2.

We spell out the connectivity point in the equality argument. Use the graph \(\Gamma\) on retained vertices having all edges of \(H\) and one edge for each link. Within a direct component the retained vertices, if any, are connected in \(\Gamma\). Indeed a shortest path in the direct graph between retained vertices breaks at successive retained vertices into edges or links. A degree-one vertex cannot be an interior vertex of that path.

If a nonempty subfamily of the signed lists uses exactly as many distinct variables as lists, each list has size three and each of its variables occurs exactly three times. Every listed triple uses one vertex of \(B\) with all three incidences. It has either three direct neighbors in \(A\), or one direct neighbor in \(A\) and two type 2 links to \(A\). Each occurrence at a variable consumes a different incidence of the corresponding \(A\) vertex. Consequently all incidences at the participating vertices are used within the subfamily, and no edge of \(\Gamma\) leaves those vertices. They have no terminal positions. In particular no retained virtual vertex, whether saturated or mixed, can participate. The subfamily is a union of whole components of \(\Gamma\). This argument counts positions and therefore remains valid with repeated variables and parallel links.

In the unrooted version each equality component is now exactly of the kind handled in BipartiteN.md. It contains at least one link by connectedness of the original core and the nonempty replacement set. The changes there use only the type 2 relation, so apply unchanged even if its links arose by reduction. The strict subfamilies are handled by independent representatives as in that proof.

## Forcing the output type

In the rooted calculation there is just one connected component of \(\Gamma\), containing \(r\). First put \(r\) in \(A\), choosing the bipartition of its component of \(H\) accordingly. Equality is impossible since the position at \(r\) with mask \(U\) contributes no occurrence. Thus the strict inequalities give a solution with \(r\) saturated.

For a mixed output, put \(r\) in \(B\) if it has a neighbor in \(H\). The same terminal position rules out equality. If \(r\) is isolated in \(H\), treat it as a \(B_1\) vertex with a new single variable \(x\) acting on its free position. This means restricting the free state to \(C_x=M[21x]\), which is allowed by \(U\). Its two real incidences still follow the ordinary route calculation. The new variable occurs at most once. No equality subfamily can include it, and any triple at \(r\) would have to use it. All other equality candidates would have to be closed in \(\Gamma\) and would miss \(r\), contrary to connectivity. Hence the strict inequalities again give a solution.

Finally \(P,N,U\) and the direct relation are invariant under simultaneous bit complementation. The saturated solution and its complement admit every mixed parent state. The mixed solution and its complement admit both saturated parent states. This proves the theorem.

For reproduction run python -B MixedN.py alongside BipartiteN.py.
