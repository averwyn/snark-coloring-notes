# Coverage of all eligible seeds through order 20

We use two distinct ordered terminals numbered 0 and 1. Their degrees are two, and all other degrees are three. The graph must be simple, connected, and triangle-free. Every bridge must separate the two terminals. The handshake lemma implies even order. Order two is impossible by simplicity, and the generator tries all even orders from four through twenty.

## Generating adjacency rows

Consider a labeling of a given seed maximizing the upper triangular adjacency string, ordered by row and then column, subject to the two fixed terminal labels. A 1 is preferred. The generator includes such a labeling.

1. Rows are exposed in increasing order. The set of labels initially known is 0,1. When row v needs more neighbors than it takes from known future vertices, its new neighbors can be taken to be precisely the next consecutive labels. Otherwise exchanging an unused earlier label and a used later one would improve this row without changing earlier rows. No nonterminal processed by this connected search can have an empty earlier neighborhood. A closed frontier with remaining unseen vertices would disconnect the graph.
2. For two consecutive known future nonterminals having identical earlier neighborhoods, choosing the later one alone would be improved by interchanging them. This justifies the test during subset selection. Only earlier edges have been set in their rows at that point, apart from the current selections.
3. For two consecutive processed nonterminals with identical neighborhoods on the vertices preceding them both, those earlier neighborhoods are nonempty. The two vertices cannot be adjacent because the seed has no triangle. At the first differing future column, the earlier row must have a 1 by exchange. The comparison of the least differing bit checks exactly this.
4. The remaining tests concern degrees, repeated edges, and common neighbors that would create triangles. At a leaf, depth-first search rooted at 0 tests connectivity. Setting the low value at 1 to the discovery time of 0 simulates a virtual edge to the root for the bridge test, even when a real terminal edge already exists. The virtual edge is never used to discover vertices.

