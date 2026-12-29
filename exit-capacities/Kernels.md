# Independent check through eight cubic vertices

This separate check proves the two-set assertion, including the unsaturable implication, up to eight cubic vertices. It uses path replacement at the exit. The stronger bound in the paper uses a different search that keeps the exit.

Use the notation of Sections 1 to 3. Cycles are covered separately by the path argument. In a noncycle block suppress the ports, including the exit. The result is a connected bridgeless cubic multigraph. A loop would give a cycle attached to the rest by a single bridge. Orient and distinguish the edge that contained the exit.

## Reduction

Repeatedly replace any four consecutive ordinary inputs by PP. An ordinary edge needs only the following eight lower bounds, in the fixed orientation of the edge.

~~~text
direct  P  N  PP  PN  NP  NN  PPP
~~~

All three-input strings contain the PPP relation. A longer string reduces by the four-to-two inclusion. Call an exit edge ordinary-input-free if it has only the exit on it. Otherwise keep at least one ordinary input. For each required test separately the four-port reductions in Section 3 allow shortening the exit string to at most three ports including the exit. The replacement keeps at least one ordinary input if one was present on that edge, and preserves the graph assumptions. For each of these two categories discard a test relation whenever a retained one is contained in it. This leaves 4 and 33 relations respectively.

## Exhaustion

Label the distinguished ends 0 and 1. Process vertices in increasing order. When completing a row choose the remaining higher neighbors in nondecreasing order. Allow a repeated label up to degree three and introduce an unseen neighbor only at the next fresh label. Every connected rooted multigraph has such a numbering by discovery from the two initial vertices. Reject disconnected graphs and check the deletion of each individual edge for connectivity, distinguishing parallel occurrences.

For all ordinary edges start with all eight choices allowed. A partial family is discarded only if at least one of the following conditions holds.

* No ordinary input is possible.
* Forced direct edges contain a parallel pair or a triangle.
* A forced direct edge is parallel to the exit without an additional input or to an edge whose remaining possibilities all have just one internal vertex.

Each condition excludes only graphs outside the question. On each ordinary edge intersect all remaining relations. A solution with these intersections works for every member of the family. At each cubic vertex the domain is the 74 words. Set the first bit at vertex zero to zero by complementation. For each oriented edge delete all receiving words unsupported at its other end, using the assigned incidence positions and the transpose in reverse. Repeat after each change. The program tabulates relational images in chunks of eight words for speed. Empty domains fail this search. Otherwise branch on all the words of a smallest nonsingleton domain. Singleton domains after propagation support every edge simultaneously.

For unresolved trials split one nonsingleton group of edge choices into two nonempty parts and recurse on both. Previously certified trials remain valid. The search reports failure if an unresolved trial reaches a valid singleton family. It reports none.

| Cubic vertices | Completed cores | Bridgeless cores | Searches |
|---|---:|---:|---:|
| 2 | 1 | 1 | 241 |
| 4 | 3 | 3 | 4,205 |
| 6 | 27 | 22 | 225,307 |
| 8 | 273 | 220 | 15,878,014 |

These are generator counts, with possible repetitions. The full trace by order is in kernels.txt. Kernels.cpp is standalone and requires GNU C++20 with 128-bit unsigned integers. Paths.py independently verifies the inclusions using sets of ordered pairs.
