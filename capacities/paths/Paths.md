# Arbitrary cubic cores with 127 allowed profiles

**Theorem.** Let \(Q\) be any finite simple cubic graph. For each edge of \(Q\) take a disjoint two-terminal piece with an exterior relation containing at least one of the 131 certified relations other than rows 20, 72, 110 and 131. Delete the edge and join its original endpoints to the respective terminals. The resulting graph admits a locally irregular two-edge-coloring whose mixed components are paths on at most five vertices. Orientations are arbitrary. No matching, bipartition, connectivity, colorability or bound on the order of the core is needed.

All indices refer to one-based line numbers of profiles.txt. In contrast, the 22 incidence states are indexed from zero in lexicographic order of bit, sum and capacity. State 0 and state 21 denote saturation in color 0 and 1 respectively. Colorability flags are immaterial to this theorem. The count of 127 refers to rows, with repeats if differently flagged rows have the same relation. Every edge needs the stated exterior inclusion, so leaving an edge direct is not automatically allowed.

## Path calculation

Let \(X\) be the 127 allowed rows. Write \(L\) for all rows except 20, 72 and 131. Both lists are closed under transposition as sets of matrices. All matrices respect simultaneous complementation of both incidence bits and sums, keeping capacities unchanged.

For two sets \(U,V\) of states let \(O(U,V)\) be the possible states on the third incidence of a legal vertex word having its first two states in \(U,V\). For a relation \(M\), put \(M[S]=\{j:\exists i\in S,\ M_{ij}=1\}\). Incidences can be reordered since legal words are invariant as a family under permutation.

Consider a path of core vertices with half-edges on all free incidences. Suppose that at each free incidence the states offered by the exterior contain some \(M[\{0\}]\) for \(M\in X\). Assume that each internal path edge admits a relation from \(L\). The path can always be completed. Here and below, the offers on different incidences must be available independently.

To see this, retain the inclusion-minimal sets among the offers \(M[\{0\}]\). They form a family \(D\) of five sets. In interval notation the members are
\[
\{0,9,10,14,15,21\},\quad \{0,4,5,19,20,21\},\quad
\{0,9,10\}\cup[11,20],\quad \{0,10\}\cup[11,21],\quad [1,21].
\]
Here intervals include both endpoints. The inclusion-minimal sets among \(O(U,V)\) for \(U,V\in D\) form a family \(P\) with members
\[
\{0,21\},\quad \{0,16,17\},\quad \{0,1,2,6,7\},\quad
\{1,2,16,17,21\},\quad [1,10]\cup[16,20].
\]
The short certificate in check.py verifies three facts using the 74 legal vertex words.

1. For \(U,V,W\in D\), \(O(U,V)\cap W\ne\varnothing\). This handles isolated vertices.
2. For \(S\in P\), \(M\in L\), \(U\in D\), the set \(O(M[S],U)\) contains a member of \(P\).
3. For \(S,T\in P\) and \(M\in L\), \(M[S]\cap T\ne\varnothing\).

For a path of order at least two, the first endpoint offers all states of some \(S\in P\) on the continuing incidence. The second fact propagates this invariant through every interior vertex. The third joins the resulting prefix to the final endpoint. Every state used in propagation extends backward by the definition of \(O\), so the test is constructive. Monotonicity in all inputs permits use of minimal sets. This calculation checks 125 isolated triples, 3,200 transitions and 3,200 final joins.

## Proof for general cores

Choose a maximal independent set \(A\) of \(Q\) and put \(B=V(Q)\setminus A\). Give every vertex of \(A\) the saturated word 000 in color bits, with all capacities zero. Every vertex of \(B\) has a neighbor in \(A\), so the subgraph on \(B\) consists of paths and cycles. Each incidence in \(B\) directed toward \(A\) has one of the required offers. These offers are independent, since each vertex of \(A\) has its entire word fixed and the interiors of different pieces are disjoint. Path components are handled as above.

Each vertex of any cycle in \(B\) has exactly one edge to \(A\). Work with the selected lower relations, reversing their order where necessary. If a cycle vertex can take state 0 on that edge, give this vertex the color-0 saturated word. The remainder of the cycle is now a path with two further offers from \(X\), as required.

Otherwise every incident row at state 0 along the cut to the cycle omits state 0. The finite check gives the following two identities. Every such row in \(X\) offers all of \([1,21]\). For the relation \(M_{114}\in X\),
\[
 M_{114}[\{21\}]=[1,10]\cup\{14,15,21\}\subseteq[1,21].
\]
Choose one vertex of the cycle and give it the color-1 saturated word. Its incidence to \(A\) accepts state 21. On the resulting path the new end offers are rows at state 21 of relations of \(X\). Each old offer can be restricted to \(M_{114}[\{21\}]\). Complementing all states on this path for the purpose of the calculation reduces every offer to a row at state 0 of a relation in \(X\). The internal path relations are invariant under simultaneous complementation. Complement the resulting path solution back. This does not change the fixed vertices of \(A\).

Finally extend the chosen pairs of states through the pieces independently. The incidence capacity criterion yields the claimed bound.

## Additional path variants

If \(A\) is an independent set whose complement consists only of paths, the first calculation allows the larger class \(L\) on all internal edges of these paths, including row 110. The edges crossing from \(A\) must still meet the condition for \(X\).

A second calculation permits an arbitrary prescribed saturated bit at each vertex of \(A\). Require that the cut edges admit rows other than 20, 71, 72, 110, 114, 131 and that internal path edges admit rows other than 20, 131. Generate \(D\) using both input states 0 and 21, with the same definition of \(P\). There are six minimal offers and four minimal continuing sets. The three tests pass on 216 isolated triples, 3,096 transitions and 2,064 final joins. This variant applies in particular to any cubic bipartite core with the vertices on one side prescribed independently.

## Verification

Use Python 3.10 or newer and run `python -B check.py` in this directory. The script uses only the standard library. To use an independently recomputed copy of profiles.txt, pass its path as the only argument and preserve the listed row order. The file verified.txt records a full successful run. Justification that the pieces realize the listed lower relations is provided by the separate closure computation.
