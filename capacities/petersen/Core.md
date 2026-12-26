# A sufficient substitution rule on an arbitrary cubic graph

Use the incidence capacities for paths of order at most five. Let \(R\) be the usual direct-edge relation with one more restriction. On an edge with two mixed endpoints, the endpoint using its minority bit on this edge must allot it capacity at least three. This is the same 68-entry relation as in Petersen.md.

**Proposition.** Fix a locally irregular two-edge-coloring of a cubic graph \(G\) whose mixed graph is a union of paths of order at most five. Let \(F\subseteq E(G)\). For each mixed path, root it at the vertex where the unique exceptional link meets the path. For an edge of this path, its child side means the side away from the root. There is a legal choice of capacities satisfying \(R\) on every edge of \(F\) if and only if the child side of each mixed-mixed edge of \(F\) contains at most two vertices.

**Proof.** Each mixed vertex has one minority incidence. On an internal path edge the majority bits are opposite, so the edge uses exactly one minority incidence. A path of \(p\) vertices therefore has just one minority link to a saturated vertex. This is its exceptional link. For each path edge the minority incidence lies on the child side. Indeed that side has \(t\) vertices, \(t-1\) internal edges and no exceptional link. Its remaining minority incidence must point toward the root.

Each of the \(t\) vertices has four units of capacity. The internal edges use at least \(5(t-1)\) units, leaving at most \(5-t\) for the minority slot on the edge to the parent. Requiring at least three forces \(t\le 2\).

Conversely, write the path in order \(1,\ldots,p\). At vertex \(i\) put \(i-1\) on the preceding slot, \(5-i\) on the following slot and zero on the third. At an endpoint use an unused slot for the missing direction. All capacities at saturated vertices are zero. On each internal edge the capacities sum to five. The minority incidence at the child has value exactly \(5-t\), so all the extra requirements on \(F\) hold simultaneously. This proves the equivalence.

**Corollary.** Replace each edge in \(F\) independently by any disjoint oriented two-terminal piece whose exterior relation contains \(R\), leaving all other edges direct. Under the condition of the proposition the resulting graph has the five-vertex property. The exterior relations give the required simultaneous extensions, and the capacity criterion proves the bound. This corollary is sufficient for the substituted graph. A different coloring could work even when the condition fails for the fixed one.

In particular, all edges may be replaced if each path has at most two vertices on each side of its root. This holds for any coloring with mixed paths of order at most three. For four vertices the root must be one of the two interior vertices, and for five it must be the middle vertex.
