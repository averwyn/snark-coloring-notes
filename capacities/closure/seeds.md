# Coverage of all eligible seeds through order 18

We use two distinct ordered terminals numbered 0 and 1. Their degrees are two, and all other degrees are three. The graph must be simple, connected, and triangle-free. Every bridge must separate the two terminals. The handshake lemma implies even order. Order two is impossible by simplicity, and the generator tries all even orders from four through eighteen.

## Generating adjacency rows

Consider a labeling of a given seed maximizing the upper triangular adjacency string, ordered by row and then column, subject to the two fixed terminal labels. A 1 is preferred. The generator includes such a labeling.

1. Rows are exposed in increasing order. The set of labels initially known is 0,1. When row v needs more neighbors than it takes from known future vertices, its new neighbors can be taken to be precisely the next consecutive labels. Otherwise exchanging an unused earlier label and a used later one would improve this row without changing earlier rows. No nonterminal processed by this connected search can have an empty earlier neighborhood. A closed frontier with remaining unseen vertices would disconnect the graph.
2. For two consecutive known future nonterminals having identical earlier neighborhoods, choosing the later one alone would be improved by interchanging them. This justifies the test during subset selection. Only earlier edges have been set in their rows at that point, apart from the current selections.
3. For two consecutive processed nonterminals with identical neighborhoods on the vertices preceding them both, those earlier neighborhoods are nonempty. The two vertices cannot be adjacent because the seed has no triangle. At the first differing future column, the earlier row must have a 1 by exchange. The comparison of the least differing bit checks exactly this.
4. The remaining tests concern degrees, repeated edges, and common neighbors that would create triangles. At a leaf, depth-first search rooted at 0 tests connectivity. Setting the low value at 1 to the discovery time of 0 simulates a virtual edge to the root for the bridge test, even when a real terminal edge already exists. The virtual edge is never used to discover vertices.

The row restrictions reduce duplicates but need not enforce a unique representative. Counts below are search counts, not numbers of isomorphism classes. The last column is cumulative after both orientations of every accepted graph of that order.

| Order | Leaves | Eligible | Noncolorable | Retained rows |
|---:|---:|---:|---:|---:|
| 4 | 0 | 0 | 0 | 0 |
| 6 | 1 | 1 | 0 | 1 |
| 8 | 5 | 5 | 0 | 4 |
| 10 | 38 | 38 | 1 | 23 |
| 12 | 383 | 382 | 2 | 49 |
| 14 | 4700 | 4685 | 17 | 67 |
| 16 | 65802 | 65637 | 163 | 84 |
| 18 | 1034896 | 1032945 | 1729 | 109 |

## The local labeling search

For the Tait flag, try the six permutations of colors at a vertex and require equality on a shared incidence pair. The first vertex is fixed by global color permutation. The free incidence is included in a terminal word.

For the path condition the words are binary triples. Bit complementation fixes the first terminal's external bit to 0, and both complements are restored in the relations. Propagation removes a word only if its neighbor cannot agree on the shared bit while having a different sum. Vertices without either saturated word must be mixed. The subgraph induced by such vertices must have maximum degree two, be acyclic and have component order at most five. After these tests the recursion branches on each remaining word at a vertex with minimum nonsingleton domain. At a leaf it computes the path orders, internal degrees and possible sharing of a path by the two terminals.

## Why early termination preserves coverage

Use a mixed record with length \(5-a\), where \(a\) is capacity, and use length zero for a saturated vertex. As explained in basic.md, the matrix \(R\) has an exterior state on the left and a right terminal state on the right. For a free end of an internal path of order \(t\), the incoming mixed length \(l\) must satisfy \(l+t\le 5\). A port in the interior is blocked and takes length five. On distinct paths the output minimum length is independent of the input. If the two live ends share the same path, the output minimum length is \(t+l\). We may allow all larger output lengths, because decreasing capacity cannot help an extension. The direct edge compatibility test after this step gives exactly the exterior relation after the coordinate change. Thus inclusion of these length matrices implies inclusion of exterior matrices.

As solutions are discovered the two oriented length matrices can only gain entries. The search may stop as soon as each orientation already contains an earlier stored matrix with the same Tait flag. Neither incomplete row is then inserted. Both are already covered, possibly by different rows. Later replacement of an earlier row by a smaller row preserves all such inclusions. Every retained row therefore comes from a completed search. The separate closure checker computes the actual seed relations afresh from the graph6 codes.

The full argument combines the preceding coverage with the operations in basic.md and the diamond operation and closure checks in diamond.md.
